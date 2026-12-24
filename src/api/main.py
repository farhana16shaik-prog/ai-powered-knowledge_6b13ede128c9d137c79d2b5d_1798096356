"""FastAPI application entrypoint."""

from fastapi import FastAPI

from src.config.settings import get_settings

app = FastAPI(
    title="AI-Powered Knowledge Retention System",
    version="0.1.0",
    description="Backend API for retention analysis, quiz generation, and progress tracking.",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return service health and configured Gemini model name."""
    settings = get_settings()
    return {
        "status": "ok",
        "gemini_model": settings.gemini_model,
    }
