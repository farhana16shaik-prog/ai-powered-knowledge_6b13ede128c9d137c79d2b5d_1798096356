# AI-Powered Knowledge Retention System

An intelligent learning platform powered by Google Gemini, FastAPI, and Streamlit to analyze knowledge retention, recommend revision schedules, and generate topic-wise quizzes.

## Project Structure

```text
ai-powered-knowledge/
├── scripts/
│   └── validate_gemini.py      # Gemini API connectivity & permissions check
├── src/
│   ├── ai/
│   │   └── gemini_client.py    # Google GenAI SDK wrapper
│   ├── api/
│   │   └── main.py             # FastAPI backend entrypoint (/health)
│   ├── config/
│   │   └── settings.py         # Environment configuration (.env)
│   ├── frontend/
│   │   └── app.py              # Streamlit dashboard entrypoint
│   └── prompts/
│       └── templates.py        # Retention & quiz prompt templates
├── tests/
│   └── test_milestone1_setup.py
├── .env.example
└── requirements.txt
```

## Milestone 1 Setup

1. Create and activate the virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Configure credentials by copying `.env.example` to `.env` and setting `GEMINI_API_KEY`:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   GEMINI_MODEL=gemini-3.5-flash-lite
   ```
4. Validate Gemini API connectivity:
   ```powershell
   python scripts/validate_gemini.py
   ```
5. Run unit tests:
   ```powershell
   pytest
   ```
