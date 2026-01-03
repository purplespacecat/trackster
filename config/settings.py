from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    # API Keys
    gemini_api_key: str

    # Database Configuration
    database_url: str = "sqlite:///./data/notes.db"

    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_base_url: str = "http://localhost:8000"

    # Reflex Configuration
    reflex_app_name: str = "app_reflex"

    # Environment
    environment: str = "development"
    debug: bool = True


settings = Settings()
