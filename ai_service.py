"""
AI Service module - integrates LLM providers with circuit breaker and observability.
This module now uses the provider factory pattern for flexible LLM provider selection.
"""

from llm_providers.factory import ProviderFactory
from config import settings
from monitoring.logging_config import get_logger
from opentelemetry import trace

logger = get_logger(__name__)
tracer = trace.get_tracer(__name__)

# Initialize provider factory with settings
provider_factory = ProviderFactory(settings)

logger.info(
    "AI service initialized",
    provider=settings.llm_provider,
    providers_available=list(provider_factory._providers.keys())
)


def generate_notes_summary(notes: list[dict], count: int = 6) -> str:
    """
    Generate an AI summary of the last N notes using the configured LLM provider.

    This function now uses the provider factory with:
    - Automatic provider selection based on configuration
    - Circuit breaker pattern for resilience
    - Automatic retry with exponential backoff
    - Fallback to alternative provider if primary fails
    - Full observability (metrics, tracing, logging)

    Args:
        notes: List of note dictionaries with 'text' and 'timestamp' fields
        count: Number of notes that were summarized

    Returns:
        str: AI-generated summary text
    """
    with tracer.start_as_current_span("generate_notes_summary") as span:
        span.set_attribute("note_count", count)
        span.set_attribute("llm_provider", settings.llm_provider)

        try:
            logger.info(
                "Generating summary",
                provider=settings.llm_provider,
                note_count=count
            )

            # Use provider factory with resilience features
            summary = provider_factory.generate_summary_with_resilience(
                notes=notes,
                count=count
            )

            span.set_attribute("summary_length", len(summary))
            logger.info(
                "Summary generated successfully",
                provider=settings.llm_provider,
                summary_length=len(summary)
            )

            return summary

        except Exception as e:
            error_msg = f"Failed to generate summary: {str(e)}"
            logger.error(
                "Summary generation failed",
                error=str(e),
                provider=settings.llm_provider
            )
            span.set_attribute("error", True)
            span.set_attribute("error_message", str(e))

            return error_msg
