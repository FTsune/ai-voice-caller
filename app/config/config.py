from functools import lru_cache

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class Settings(BaseSettings):
    """
    Configuration settings for the AI Voice Caller application.
    """

    OPENAI_API_KEY: str = Field(default=...)
    OPENAI_MODEL: str = Field(default="gpt-4o-mini")
    OPENAI_STT_MODEL: str = Field(default="whisper-1")
    OPENAI_TTS_MODEL: str = Field(default="gpt-4o-mini-tts")
    OPENAI_VOICE_MODEL: str = Field(default="marin")
    TWILIO_ACCOUNT_SID: str = Field(default=...)
    TWILIO_AUTH_TOKEN: str = Field(default=...)
    TWILIO_PHONE_NUMBER: str = Field(default=...)
    PANCAKE_BASE_URL: str = Field(default="https://pos.pages.fm/api/v1")
    PANCAKE_SHOP_ID: str = Field(default=...)
    PANCAKE_API_KEY: str = Field(default=...)
    BASE_URL: str = Field(default=...)
    LOG_LEVEL: str = Field(default="INFO")

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", env_ignore_empty=True
    )


@lru_cache()
def get_settings() -> Settings:
    """
    Get the application settings, cached for performance.
    """
    return Settings()


env = get_settings()
