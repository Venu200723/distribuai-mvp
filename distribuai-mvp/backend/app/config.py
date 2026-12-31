from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "DistribuAI MVP"
    debug: bool = True

    # Database
    database_url: str = "postgresql://distribuai:distribuai_secret@localhost:5432/distribuai"

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Security (placeholder for MVP)
    secret_key: str = "change-this-in-production-very-secret-key"
    access_token_expire_minutes: int = 60 * 24  # 1 day

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
