"""Unit tests for Milestone 1 configuration, project structure, and API health."""

from pathlib import Path
from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from src.ai.gemini_client import GeminiService
from src.api.main import app
from src.config.settings import Settings


def test_settings_require_valid_api_key() -> None:
    """Missing or placeholder API keys must raise a clear ValueError."""
    settings = Settings(gemini_api_key="your_gemini_api_key_here", gemini_model="gemini-3.5-flash-lite")
    try:
        settings.require_gemini_api_key()
        assert False, "Expected ValueError for placeholder API key"
    except ValueError as exc:
        assert "GEMINI_API_KEY" in str(exc)


def test_health_endpoint() -> None:
    """FastAPI /health endpoint returns status ok and configured model."""
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert "gemini_model" in payload


def test_gemini_service_connectivity_mocked() -> None:
    """GeminiService.validate_connectivity reports model access and generation."""
    settings = Settings(gemini_api_key="test-key", gemini_model="gemini-2.5-flash")
    with patch("src.ai.gemini_client.genai.Client") as mock_client_cls:
        mock_client = MagicMock()
        mock_model = MagicMock()
        mock_model.name = "models/gemini-2.5-flash"
        mock_client.models.list.return_value = [mock_model]
        mock_client.models.generate_content.return_value = MagicMock(
            text="Gemini connectivity verified."
        )
        mock_client_cls.return_value = mock_client

        service = GeminiService(settings=settings)
        result = service.validate_connectivity()

    assert result["model"] == "gemini-2.5-flash"
    assert result["model_accessible"] is True
    assert result["generation_ok"] is True
    assert result["sample_response"] == "Gemini connectivity verified."
    assert result["error"] is None


def test_project_structure_exists() -> None:
    """Required Milestone 1 modules and template files exist."""
    root = Path(__file__).resolve().parents[1]
    expected_paths = [
        root / ".env.example",
        root / "requirements.txt",
        root / "src" / "config" / "settings.py",
        root / "src" / "ai" / "gemini_client.py",
        root / "src" / "api" / "main.py",
        root / "src" / "frontend" / "app.py",
        root / "src" / "prompts" / "templates.py",
        root / "scripts" / "validate_gemini.py",
    ]
    for path in expected_paths:
        assert path.exists(), f"Missing expected file: {path}"
