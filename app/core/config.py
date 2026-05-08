from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    api_key: str = Field(default="", min_length=1)
    document_title: str = "Signavio Test Document"
    link_secret: str = Field(default="", min_length=1)
    download_link_ttl_seconds: int = Field(default=86_400, gt=0)

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
