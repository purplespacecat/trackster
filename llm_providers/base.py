from abc import ABC, abstractmethod
from typing import Optional


class BaseLLMProvider(ABC):
    """
    Abstract base class for LLM providers.
    All LLM providers must implement this interface.
    """

    def __init__(self, provider_name: str):
        """
        Initialize the provider.

        Args:
            provider_name: Name of the provider (e.g., 'gemini', 'ollama')
        """
        self.provider_name = provider_name

    @abstractmethod
    def generate_summary(self, notes: list[dict], count: int) -> str:
        """
        Generate a summary of notes using the LLM.

        Args:
            notes: List of note dictionaries with 'text' and 'timestamp' fields
            count: Number of notes being summarized

        Returns:
            str: AI-generated summary text

        Raises:
            Exception: If the LLM request fails
        """
        pass

    @abstractmethod
    def health_check(self) -> bool:
        """
        Check if the provider is healthy and accessible.

        Returns:
            bool: True if provider is healthy, False otherwise
        """
        pass

    def format_notes_for_prompt(self, notes: list[dict]) -> str:
        """
        Format notes into a text prompt.
        This is a shared method that can be used by all providers.

        Args:
            notes: List of note dictionaries

        Returns:
            str: Formatted notes text
        """
        notes_text = ""
        for i, note in enumerate(notes, 1):
            timestamp = note.get("timestamp", "")
            text = note.get("text", "")
            notes_text += f"{i}. [{timestamp}] {text}\n"
        return notes_text

    def create_summary_prompt(self, notes_text: str, count: int) -> str:
        """
        Create a summary prompt for the LLM.
        This is a shared method that can be customized by providers.

        Args:
            notes_text: Formatted notes text
            count: Number of notes

        Returns:
            str: Complete prompt for the LLM
        """
        return f"""You are analyzing a personal journal. Here are the last {count} entries:

{notes_text}

Please provide a thoughtful summary that includes:
- A brief overview (2-3 sentences)
- Main themes or recurring topics
- Overall mood or sentiment
- Any notable patterns or insights

Keep the summary concise but insightful."""
