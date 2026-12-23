from pydantic import BaseSettings


class Settings(BaseSettings):
    # App
    APP_NAME: str = "FastAPI Starter"
    APP_VERSION: str = "0.1.0"

    # Security
    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./fastapi.db"

    # CORS
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:8000"

    # Rate limiting
    RATE_LIMIT_DEFAULT: str = "60/minute"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()

# Parsed helpers
cors_origins = [o.strip() for o in settings.CORS_ORIGINS.split(",") if o.strip()]
auto_create_tables = True