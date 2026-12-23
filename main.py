import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.session import Base, engine
from app.routers import auth, crud, health
from app.schemas.health import HealthResponse


def create_app() -> FastAPI:
    """Application factory."""
    app = FastAPI(
        title="FastAPI Starter",
        description="Production-ready starter template with JWT auth, CRUD, migrations and rate limiting.",
        version="0.1.0",
    )

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Routes
    app.include_router(health.router)
    app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
    app.include_router(crud.router, prefix="/api", tags=["crud"])

    @app.on_event("startup")
    def on_startup() -> None:
        """Create tables when running without Alembic."""
        if settings.auto_create_tables:
            Base.metadata.create_all(bind=engine)

    @app.get("/health", response_model=HealthResponse, tags=["health"])
    def health_check() -> HealthResponse:
        return HealthResponse(status="ok", version=app.version)

    return app


app = create_app()