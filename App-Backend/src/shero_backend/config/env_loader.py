import os
from pathlib import Path

from dotenv import load_dotenv


BACKEND_DIR = Path(__file__).resolve().parents[3]

ENV_PATH = BACKEND_DIR / ".env"


def load_environment():
    """
    Load environment variables from the backend .env file.
    """
    load_dotenv(dotenv_path=ENV_PATH)


def get_google_api_key():
    """
    Retrieve the Google API key.
    """
    load_environment()

    api_key = (
        os.getenv("GOOGLE_API_KEY")
        or os.getenv("GEMINI_API_KEY")
    )

    if not api_key:
        raise ValueError("Missing Google/Gemini API key.")

    return api_key