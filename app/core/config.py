"""Centralized application configuration using Pydantic Settings."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Database
    database_url: str = "sqlite:///./data/tasks.db"

    # Application
    environment: str = "development"
    log_level: str = "INFO"

    @property
    def is_test(self) -> bool:
        """Return True if running in test environment."""
        return self.environment == "test"


settings = Settings()


def get_database_url() -> str:
    """Get the database URL, allowing test override via environment variable."""
    return settings.database_url