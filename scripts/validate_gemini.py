"""CLI script to validate Google Gemini API connectivity and permissions (Task 1.3)."""

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.ai.gemini_client import GeminiService


def main() -> int:
    """Run Gemini connectivity and permission checks without exposing secrets."""
    try:
        service = GeminiService()
    except Exception as exc:
        print(f"[FAIL] Configuration error: {exc}")
        return 1

    result = service.validate_connectivity()
    print(f"Configured model: {result['model']}")
    print(f"Available models count: {result['available_models_count']}")
    print(f"Model accessible: {result['model_accessible']}")
    print(f"Generation succeeded: {result['generation_ok']}")
    if result["sample_response"]:
        print(f"Sample response: {result['sample_response']}")
    if result["error"]:
        print(f"[FAIL] {result['error']}")
        return 1

    if result["model_accessible"] and result["generation_ok"]:
        print("[PASS] Gemini API access, permissions, and text generation validated.")
        return 0

    print("[FAIL] Gemini connectivity check did not pass all criteria.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
