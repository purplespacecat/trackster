from prometheus_client import Counter, Histogram, Gauge, Info
from typing import Optional


# LLM Request Metrics
llm_requests_total = Counter(
    'llm_requests_total',
    'Total number of LLM requests',
    ['provider', 'status']  # labels: gemini/ollama, success/error
)

llm_inference_duration_seconds = Histogram(
    'llm_inference_duration_seconds',
    'LLM inference duration in seconds',
    ['provider'],
    buckets=[0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0, 60.0, 120.0]
)

# Provider Health Metrics
llm_provider_health = Gauge(
    'llm_provider_health',
    'Health status of LLM provider (1=healthy, 0=unhealthy)',
    ['provider']
)

# Circuit Breaker Metrics
llm_circuit_breaker_state = Gauge(
    'llm_circuit_breaker_state',
    'Circuit breaker state (0=closed, 1=open, 2=half-open)',
    ['provider']
)

llm_circuit_breaker_state_changes_total = Counter(
    'llm_circuit_breaker_state_changes_total',
    'Total number of circuit breaker state changes',
    ['provider', 'from_state', 'to_state']
)

# Token Usage Metrics (optional, for future use)
llm_tokens_used_total = Counter(
    'llm_tokens_used_total',
    'Total tokens used for LLM requests',
    ['provider', 'token_type']  # input/output tokens
)

# Application Info
app_info = Info(
    'trackster_app',
    'Trackster application information'
)


class MetricsCollector:
    """Helper class for collecting metrics"""

    @staticmethod
    def record_llm_request(provider: str, status: str, duration: float) -> None:
        """
        Record an LLM request with its status and duration.

        Args:
            provider: Name of the LLM provider (gemini/ollama)
            status: Request status (success/error)
            duration: Request duration in seconds
        """
        llm_requests_total.labels(provider=provider, status=status).inc()
        llm_inference_duration_seconds.labels(provider=provider).observe(duration)

    @staticmethod
    def set_provider_health(provider: str, is_healthy: bool) -> None:
        """
        Set the health status of an LLM provider.

        Args:
            provider: Name of the LLM provider
            is_healthy: Whether the provider is healthy
        """
        llm_provider_health.labels(provider=provider).set(1 if is_healthy else 0)

    @staticmethod
    def set_circuit_breaker_state(provider: str, state: str) -> None:
        """
        Set the circuit breaker state for a provider.

        Args:
            provider: Name of the LLM provider
            state: Circuit breaker state (closed/open/half_open)
        """
        state_map = {"closed": 0, "open": 1, "half_open": 2}
        llm_circuit_breaker_state.labels(provider=provider).set(
            state_map.get(state, 0)
        )

    @staticmethod
    def record_circuit_breaker_state_change(
        provider: str, from_state: str, to_state: str
    ) -> None:
        """
        Record a circuit breaker state change.

        Args:
            provider: Name of the LLM provider
            from_state: Previous state
            to_state: New state
        """
        llm_circuit_breaker_state_changes_total.labels(
            provider=provider, from_state=from_state, to_state=to_state
        ).inc()

    @staticmethod
    def set_app_info(version: str, llm_provider: str) -> None:
        """
        Set application information.

        Args:
            version: Application version
            llm_provider: Current LLM provider
        """
        app_info.info({
            'version': version,
            'llm_provider': llm_provider
        })
