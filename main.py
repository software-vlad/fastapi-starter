"""FastAPI application factory.

Run with:  uvicorn main:app
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.rate_limit import RateLimitMiddleware
from app.db.session import Base, engine
from app.routers import auth, crud, health


def create_app() -> FastAPI:
    """Build and configure the ASGI application."""
    settings = get_settings()
    app = FastAPI(
        title="FastAPI Starter",
        description="Starter template: JWT auth, CRUD, Alembic migrations, CORS and rate limiting.",
        version=settings.app_version,
    )

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Rate limiting (fixed-window, per client IP)
    app.add_middleware(
        RateLimitMiddleware,
        requests=settings.rate_limit_requests,
        window_seconds=settings.rate_limit_window_seconds,
    )

    # Routers
    app.include_router(health.router)
    app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
    app.include_router(crud.router, prefix="/api", tags=["crud"])

    # Create tables on startup when Alembic is not managing the schema
    if settings.auto_create_tables:
        @app.on_event("startup")
        def on_startup() -> None:
            Base.metadata.create_all(bind=engine)

    return app


app = create_app()
