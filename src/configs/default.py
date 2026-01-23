import os

from dotenv import load_dotenv

load_dotenv()


def get_env(name: str, default: str = "", required: bool = False) -> str:
    value = os.getenv(name, None)
    if required and not value:
        raise ValueError(f"{name} environment variable is required")
    return value if value is not None else default


SERPAPI_API_KEY = get_env("SERPAPI_API_KEY", required=True)
ALLOWED_PRODUCTS_SOURCES = get_env("ALLOWED_PRODUCTS_SOURCES", required=True)
OPENAI_API_KEY = get_env("OPENAI_API_KEY", required=True)
