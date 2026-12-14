from pathlib import Path
import os
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV = os.getenv("APP_ENV", "dev")

class Settings(BaseSettings):
    APP_ENV: str = "dev"
    DATABASE_URL: str = "sqlite+aiosqlite:///./task_tracker.db"

    # Нові змінні для Етапу 4 (додайте їх також у .env.example)
    EXTERNAL_API_URL: str = "https://date.nager.at/api/v3"
    EXTERNAL_API_KEY: str = ""
    HTTP_TIMEOUT: float = 3.0
    CACHE_TTL: int = 300

    model_config = SettingsConfigDict(
        env_file=f".env.{ENV}",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()