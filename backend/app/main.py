"""Main FastAPI application entry point for Secret Santa, Sorted."""

from fastapi import FastAPI

from app.config import get_settings
from app.routes.health import router as health_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description=(
            "Backend API for managing Secret Santa events, participants, "
            "wishlists and secret assignments."
        ),
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )

    application.include_router(health_router)
    return application


app = create_app()
