"""Application settings for the Financial Analysis Platform backend."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Financial Analysis Platform API"
    app_env: str = Field(default="development", alias="APP_ENV")
    api_prefix: str = "/api/v1"
    database_url: str = Field(default="sqlite:///./data/platform.db", alias="DATABASE_URL")
    report_storage_path: Path = Field(default=Path("storage/reports"), alias="REPORT_STORAGE_PATH")
    upload_storage_path: Path = Field(default=Path("storage/uploads"), alias="UPLOAD_STORAGE_PATH")
    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
