"""Google Gemini AI client wrapper and connectivity validation."""

from typing import Any

from google import genai
from google.genai import errors as genai_errors

from src.config.settings import Settings, get_settings


class GeminiService:
    """Service wrapper around the Google GenAI SDK."""

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()
        api_key = self.settings.require_gemini_api_key()
        self.model = self.settings.gemini_model
        self.client = genai.Client(api_key=api_key)

    def generate_text(self, prompt: str, model: str | None = None) -> str:
        """Send a text-generation prompt to Gemini and return the response text."""
        if not prompt or not prompt.strip():
            raise ValueError("Prompt must not be empty.")

        target_model = model or self.model
        response = self.client.models.generate_content(
            model=target_model,
            contents=prompt,
        )
        text = (response.text or "").strip()
        if not text:
            raise RuntimeError("Gemini returned an empty response.")
        return text

    def validate_connectivity(self) -> dict[str, Any]:
        """Verify API key permissions, model access, and sample text generation."""
        result: dict[str, Any] = {
            "model": self.model,
            "model_accessible": False,
            "generation_ok": False,
            "sample_response": "",
            "available_models_count": 0,
            "error": None,
        }
        try:
            models = list(self.client.models.list())
            result["available_models_count"] = len(models)
            model_names = {
                getattr(m, "name", "").removeprefix("models/")
                for m in models
                if getattr(m, "name", None)
            }
            result["model_accessible"] = self.model in model_names or len(models) > 0

            sample = self.generate_text(
                "Reply with exactly: Gemini connectivity verified."
            )
            result["generation_ok"] = bool(sample)
            result["sample_response"] = sample
        except genai_errors.APIError as exc:
            result["error"] = f"Gemini API error ({exc.code}): {exc.message}"
        except Exception as exc:
            result["error"] = str(exc)

        return result
