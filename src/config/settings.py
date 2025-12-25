from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """
    Centralized application configuration.
    Values can be overridden via environment variables.
    """

    # -----------------------------
    # App
    # -----------------------------
    APP_NAME: str = "calculator-agent"
    ENV: str = "development"

    # -----------------------------
    # Ollama / LLM
    # -----------------------------
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "qwen2.5:7b-instruct"
    OLLAMA_TIMEOUT: int = 120

    # -----------------------------
    # CORS
    # -----------------------------
    CORS_ALLOW_ORIGINS: List[str] = [
        "http://localhost:4200",
        "http://127.0.0.1:4200",
    ]

    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: List[str] = ["*"]
    CORS_ALLOW_HEADERS: List[str] = ["*"]

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
