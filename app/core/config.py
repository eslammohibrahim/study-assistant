from functools import lru_cache
from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    openai_api_key: SecretStr
    openai_base_url: str | None = None
    model: str = "gemini-3.5-flash-lite"
    llm_timeout_s: float = Field(30, gt=0)
    docs_dir: Path = Path("data/lectures")
    uploads_dir: Path = Path("data/uploads")
    max_upload_mb: int = 10
    chunk_size: int = 800
    chunk_overlap: int = 120
    log_level: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    return Settings()
