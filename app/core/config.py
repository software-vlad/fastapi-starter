from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings loaded from environment variables / .env (pydantic-settings v2)."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "FastAPI Starter"
    app_version: str = "0.1.0"
    debug: bool = False

    # Security
    secret_key: str = "change-me-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24 * 7  # 7 days

    # Database
    database_url: str = "sqlite:///./fastapi.db"

    # CORS: comma separated list
    cors_origins: str = "http://localhost:3000,http://localhost:8000"

    # Rate limiting (in-memory fixed window)
    rate_limit_requests: int = 100
    rate_limit_window_seconds: int = 60

    # Create tables on startup when Alembic is not managing the schema
    auto_create_tables: bool = True

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()