from llm_providers.base import BaseLLMProvider
from ollama import Client
from monitoring.logging_config import get_logger
from typing import Optional

logger = get_logger(__name__)


class OllamaProvider(BaseLLMProvider):
    """
    Ollama LLM provider implementation for self-hosted models.
    """

    def __init__(
        self,
        base_url: str = "http://localhost:11434",
        model: str = "llama3.2",
        timeout: int = 120
    ):
        """
        Initialize Ollama provider.

        Args:
            base_url: Ollama server base URL
            model: Model name to use (e.g., llama3.2, mistral, phi3)
            timeout: Request timeout in seconds
        """
        super().__init__(provider_name="ollama")
        self.base_url = base_url
        self.model = model
        self.timeout = timeout
        self.client: Optional[Client] = None

        try:
            self.client = Client(host=self.base_url, timeout=self.timeout)
            logger.info(
                "Ollama provider initialized",
                base_url=self.base_url,
                model=self.model
            )
        except Exception as e:
            logger.error("Failed to initialize Ollama client", error=str(e))

    def generate_summary(self, notes: list[dict], count: int) -> str:
        """
        Generate a summary using Ollama.

        Args:
            notes: List of note dictionaries
            count: Number of notes

        Returns:
            str: Generated summary

        Raises:
            Exception: If the API call fails
        """
        if not self.client:
            error_msg = "Ollama client not initialized. Please check OLLAMA_BASE_URL."
            logger.error(error_msg)
            raise Exception(error_msg)

        if not notes:
            return "No notes available to summarize."

        # Format notes and create prompt
        notes_text = self.format_notes_for_prompt(notes)
        prompt = self.create_summary_prompt(notes_text, count)

        try:
            logger.info(
                "Generating summary with Ollama",
                model=self.model,
                note_count=count
            )

            # Call Ollama API
            response = self.client.chat(
                model=self.model,
                messages=[
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ],
                options={
                    'temperature': 0.7,
                    'top_p': 0.9,
                }
            )

            summary = response['message']['content']
            logger.info("Ollama summary generated successfully")
            return summary

        except Exception as e:
            error_msg = f"Ollama API Error: {str(e)}"
            logger.error("Ollama API call failed", error=str(e))
            raise Exception(error_msg)

    def health_check(self) -> bool:
        """
        Check if Ollama server is accessible and model is available.

        Returns:
            bool: True if healthy, False otherwise
        """
        if not self.client:
            logger.warning("Ollama health check failed: client not initialized")
            return False

        try:
            # Check if server is reachable and model is available
            models_response = self.client.list()
            available_models = [m['name'] for m in models_response.get('models', [])]

            # Check if our model is in the list
            model_available = any(
                self.model in model_name for model_name in available_models
            )

            if not model_available:
                logger.warning(
                    "Ollama model not found",
                    model=self.model,
                    available_models=available_models
                )
                return False

            # Try a simple generation to verify it works
            test_response = self.client.chat(
                model=self.model,
                messages=[{'role': 'user', 'content': 'Say OK'}],
                options={'temperature': 0}
            )

            is_healthy = 'message' in test_response
            logger.info(
                "Ollama health check completed",
                healthy=is_healthy,
                model=self.model
            )
            return is_healthy

        except Exception as e:
            logger.error("Ollama health check failed", error=str(e))
            return False
