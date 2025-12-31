from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal


class Settings(BaseSettings):
    """
    Application configuration using Pydantic Settings.
    Loads from environment variables and .env file.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    # LLM Provider Configuration
    llm_provider: Literal["gemini", "ollama"] = "gemini"

    # Gemini Configuration
    gemini_api_key: str = ""

    # Ollama Configuration
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2"
    ollama_timeout: int = 120  # seconds

    # OpenTelemetry Configuration
    otel_exporter_jaeger_endpoint: str = "http://localhost:14268/api/traces"
    otel_service_name: str = "trackster-api"

    # Monitoring Configuration
    prometheus_enabled: bool = True

    # Circuit Breaker Configuration
    circuit_breaker_failure_threshold: int = 5
    circuit_breaker_recovery_timeout: int = 60  # seconds
    circuit_breaker_expected_exception: str = "Exception"

    # Application Settings
    app_name: str = "Trackster"
    debug: bool = False

    def validate_provider_config(self) -> bool:
        """Validate that the selected provider has necessary configuration"""
        if self.llm_provider == "gemini" and not self.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is required when using Gemini provider")
        elif self.llm_provider == "ollama" and not self.ollama_base_url:
            raise ValueError("OLLAMA_BASE_URL is required when using Ollama provider")
        return True


# Global settings instance
settings = Settings()
