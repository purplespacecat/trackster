from llm_providers.base import BaseLLMProvider
from google import genai
from google.genai import types
from monitoring.logging_config import get_logger
from typing import Optional

logger = get_logger(__name__)


class GeminiProvider(BaseLLMProvider):
    """
    Google Gemini LLM provider implementation.
    """

    def __init__(self, api_key: str, model: str = "gemini-2.5-flash-lite"):
        """
        Initialize Gemini provider.

        Args:
            api_key: Google Gemini API key
            model: Model name to use (default: gemini-2.5-flash-lite)
        """
        super().__init__(provider_name="gemini")
        self.api_key = api_key
        self.model = model
        self.client: Optional[genai.Client] = None

        if self.api_key:
            try:
                self.client = genai.Client(api_key=self.api_key)
                logger.info("Gemini provider initialized", model=self.model)
            except Exception as e:
                logger.error("Failed to initialize Gemini client", error=str(e))
        else:
            logger.warning("Gemini API key not provided")

    def generate_summary(self, notes: list[dict], count: int) -> str:
        """
        Generate a summary using Google Gemini.

        Args:
            notes: List of note dictionaries
            count: Number of notes

        Returns:
            str: Generated summary

        Raises:
            Exception: If the API call fails
        """
        if not self.client:
            error_msg = "Gemini client not initialized. Please check GEMINI_API_KEY."
            logger.error(error_msg)
            raise Exception(error_msg)

        if not notes:
            return "No notes available to summarize."

        # Format notes and create prompt
        notes_text = self.format_notes_for_prompt(notes)
        prompt = self.create_summary_prompt(notes_text, count)

        try:
            logger.info(
                "Generating summary with Gemini",
                model=self.model,
                note_count=count
            )

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )

            logger.info("Gemini summary generated successfully")
            return response.text

        except Exception as e:
            error_msg = f"Gemini API Error: {str(e)}"
            logger.error("Gemini API call failed", error=str(e))
            raise Exception(error_msg)

    def health_check(self) -> bool:
        """
        Check if Gemini API is accessible.

        Returns:
            bool: True if healthy, False otherwise
        """
        if not self.client:
            logger.warning("Gemini health check failed: client not initialized")
            return False

        try:
            # Simple test prompt to verify API access
            response = self.client.models.generate_content(
                model=self.model,
                contents="Say 'OK' if you can read this."
            )

            is_healthy = response.text is not None
            logger.info(
                "Gemini health check completed",
                healthy=is_healthy
            )
            return is_healthy

        except Exception as e:
            logger.error("Gemini health check failed", error=str(e))
            return False
