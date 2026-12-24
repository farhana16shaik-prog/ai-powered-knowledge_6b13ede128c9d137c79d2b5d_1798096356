"""Application configuration loaded from environment variables."""

from functools import lru_cache
import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel, Field, field_validator

BASE_DIR = Path(__file__).resolve().parents[2]
ENV_PATH = BASE_DIR / ".env"
load_dotenv(dotenv_path=ENV_PATH)


class Settings(BaseModel):
    """Validated runtime settings for the Knowledge Retention System."""

    gemini_api_key: str = Field(default_factory=lambda: os.getenv("GEMINI_API_KEY", "").strip())
    gemini_model: str = Field(default_factory=lambda: os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip())
    database_url: str = Field(
        default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///./knowledge_retention.db").strip()
    )
    api_host: str = Field(default_factory=lambda: os.getenv("API_HOST", "127.0.0.1").strip())
    api_port: int = Field(default_factory=lambda: int(os.getenv("API_PORT", "8000")))

    @field_validator("gemini_model")
    @classmethod
    def validate_model_name(cls, value: str) -> str:
        """Ensure a non-empty Gemini model name is configured."""
        if not value:
            raise ValueError("GEMINI_MODEL must not be empty.")
        return value

    def require_gemini_api_key(self) -> str:
        """Return a configured Gemini API key or raise a clear configuration error."""
        if not self.gemini_api_key or self.gemini_api_key == "your_gemini_api_key_here":
            raise ValueError(
                "GEMINI_API_KEY is not configured. Add your key to .env (see .env.example)."
            )
        return self.gemini_api_key


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()
