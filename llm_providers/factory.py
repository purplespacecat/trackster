from llm_providers.base import BaseLLMProvider
from llm_providers.gemini_provider import GeminiProvider
from llm_providers.ollama_provider import OllamaProvider
from config import Settings
from monitoring.logging_config import get_logger
from monitoring.metrics import MetricsCollector
from monitoring.tracing import add_span_attributes, add_span_event
from pybreaker import CircuitBreaker, CircuitBreakerError
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import time
from typing import Optional

logger = get_logger(__name__)


class ProviderFactory:
    """
    Factory for creating and managing LLM providers with circuit breaker pattern.
    """

    def __init__(self, settings: Settings):
        """
        Initialize the provider factory.

        Args:
            settings: Application settings
        """
        self.settings = settings
        self._providers: dict[str, BaseLLMProvider] = {}
        self._circuit_breakers: dict[str, CircuitBreaker] = {}
        self._initialize_providers()

    def _initialize_providers(self) -> None:
        """Initialize all configured providers and their circuit breakers."""

        # Initialize Gemini provider
        if self.settings.gemini_api_key:
            try:
                self._providers["gemini"] = GeminiProvider(
                    api_key=self.settings.gemini_api_key
                )
                self._circuit_breakers["gemini"] = self._create_circuit_breaker("gemini")
                logger.info("Gemini provider registered")
            except Exception as e:
                logger.error("Failed to register Gemini provider", error=str(e))

        # Initialize Ollama provider
        try:
            self._providers["ollama"] = OllamaProvider(
                base_url=self.settings.ollama_base_url,
                model=self.settings.ollama_model,
                timeout=self.settings.ollama_timeout
            )
            self._circuit_breakers["ollama"] = self._create_circuit_breaker("ollama")
            logger.info("Ollama provider registered")
        except Exception as e:
            logger.error("Failed to register Ollama provider", error=str(e))

    def _create_circuit_breaker(self, provider_name: str) -> CircuitBreaker:
        """
        Create a circuit breaker for a provider.

        Args:
            provider_name: Name of the provider

        Returns:
            CircuitBreaker instance
        """
        def on_open(breaker, *args, **kwargs):
            """Called when circuit breaker opens"""
            logger.warning(f"Circuit breaker OPENED for {provider_name}")
            MetricsCollector.set_circuit_breaker_state(provider_name, "open")
            MetricsCollector.record_circuit_breaker_state_change(
                provider_name, "closed", "open"
            )

        def on_close(breaker, *args, **kwargs):
            """Called when circuit breaker closes"""
            logger.info(f"Circuit breaker CLOSED for {provider_name}")
            MetricsCollector.set_circuit_breaker_state(provider_name, "closed")
            MetricsCollector.record_circuit_breaker_state_change(
                provider_name, "open", "closed"
            )

        def on_half_open(breaker, *args, **kwargs):
            """Called when circuit breaker enters half-open state"""
            logger.info(f"Circuit breaker HALF-OPEN for {provider_name}")
            MetricsCollector.set_circuit_breaker_state(provider_name, "half_open")

        breaker = CircuitBreaker(
            fail_max=self.settings.circuit_breaker_failure_threshold,
            timeout_duration=self.settings.circuit_breaker_recovery_timeout,
            name=f"{provider_name}_breaker",
            listeners=[on_open, on_close, on_half_open]
        )

        # Initialize circuit breaker state metric
        MetricsCollector.set_circuit_breaker_state(provider_name, "closed")

        return breaker

    def get_provider(self, provider_name: Optional[str] = None) -> BaseLLMProvider:
        """
        Get a provider by name, or the configured default provider.

        Args:
            provider_name: Name of the provider (gemini/ollama).
                         If None, uses the configured LLM_PROVIDER setting.

        Returns:
            BaseLLMProvider instance

        Raises:
            ValueError: If provider not found or not available
        """
        if provider_name is None:
            provider_name = self.settings.llm_provider

        if provider_name not in self._providers:
            error_msg = f"Provider '{provider_name}' not found or not initialized"
            logger.error(error_msg, available_providers=list(self._providers.keys()))
            raise ValueError(error_msg)

        return self._providers[provider_name]

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type(Exception)
    )
    def generate_summary_with_resilience(
        self,
        notes: list[dict],
        count: int,
        provider_name: Optional[str] = None
    ) -> str:
        """
        Generate a summary with circuit breaker and retry logic.

        Args:
            notes: List of note dictionaries
            count: Number of notes
            provider_name: Provider to use (defaults to configured provider)

        Returns:
            str: Generated summary

        Raises:
            Exception: If all retries fail or circuit is open
        """
        if provider_name is None:
            provider_name = self.settings.llm_provider

        provider = self.get_provider(provider_name)
        circuit_breaker = self._circuit_breakers.get(provider_name)

        if not circuit_breaker:
            raise ValueError(f"No circuit breaker found for provider '{provider_name}'")

        # Add tracing attributes
        add_span_attributes(
            llm_provider=provider_name,
            note_count=count
        )

        start_time = time.time()
        status = "success"
        error_message = None

        try:
            # Execute with circuit breaker protection
            add_span_event("circuit_breaker_check", provider=provider_name)

            @circuit_breaker
            def protected_call():
                return provider.generate_summary(notes, count)

            summary = protected_call()

            logger.info(
                "Summary generated successfully",
                provider=provider_name,
                duration=time.time() - start_time
            )

            return summary

        except CircuitBreakerError as e:
            status = "circuit_open"
            error_message = f"Circuit breaker is open for {provider_name}"
            logger.error(error_message)
            add_span_event("circuit_breaker_open", provider=provider_name)

            # Try fallback provider if available
            fallback_summary = self._try_fallback(notes, count, provider_name)
            if fallback_summary:
                return fallback_summary

            raise Exception(error_message)

        except Exception as e:
            status = "error"
            error_message = str(e)
            logger.error(
                "Summary generation failed",
                provider=provider_name,
                error=error_message
            )
            add_span_event("generation_error", provider=provider_name, error=error_message)
            raise

        finally:
            # Record metrics
            duration = time.time() - start_time
            MetricsCollector.record_llm_request(provider_name, status, duration)

    def _try_fallback(
        self,
        notes: list[dict],
        count: int,
        failed_provider: str
    ) -> Optional[str]:
        """
        Try to use a fallback provider when primary fails.

        Args:
            notes: List of note dictionaries
            count: Number of notes
            failed_provider: Name of the provider that failed

        Returns:
            str: Summary from fallback provider, or None if fallback fails
        """
        # Determine fallback provider
        fallback_map = {
            "gemini": "ollama",
            "ollama": "gemini"
        }

        fallback_provider = fallback_map.get(failed_provider)

        if not fallback_provider or fallback_provider not in self._providers:
            logger.warning("No fallback provider available", failed_provider=failed_provider)
            return None

        logger.info(
            "Attempting fallback provider",
            failed_provider=failed_provider,
            fallback_provider=fallback_provider
        )

        try:
            add_span_event("fallback_attempt", fallback_provider=fallback_provider)
            return self.generate_summary_with_resilience(notes, count, fallback_provider)
        except Exception as e:
            logger.error(
                "Fallback provider also failed",
                fallback_provider=fallback_provider,
                error=str(e)
            )
            return None

    def health_check_all(self) -> dict[str, bool]:
        """
        Check health of all providers.

        Returns:
            dict: Provider name -> health status mapping
        """
        health_status = {}

        for provider_name, provider in self._providers.items():
            try:
                is_healthy = provider.health_check()
                health_status[provider_name] = is_healthy
                MetricsCollector.set_provider_health(provider_name, is_healthy)

                logger.info(
                    "Provider health check",
                    provider=provider_name,
                    healthy=is_healthy
                )
            except Exception as e:
                health_status[provider_name] = False
                MetricsCollector.set_provider_health(provider_name, False)

                logger.error(
                    "Provider health check failed",
                    provider=provider_name,
                    error=str(e)
                )

        return health_status
