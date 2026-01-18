import os

from dotenv import load_dotenv


def load_api_key(api_key_name: str) -> str:
    """Load an API key from environment variables."""
    load_dotenv(override=True)
    api_key = os.getenv(api_key_name)

    if api_key:
        print("Provided API key loaded successfully.")
        return api_key
    else:
        print("Failed to load provided API key.")
