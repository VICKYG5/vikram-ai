from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Vikram AI"
    version: str = "0.2.0"

    debug: bool = False

    active_provider: str = "dummy"

    # Gemini
    gemini_api_key: str = ""
    gemini_model: str = "models/gemini-3.5-flash"

    # OpenAI
    openai_api_key: str = ""
    openai_model: str = "gpt-5.5"

    # Search
    serper_api_key: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()
