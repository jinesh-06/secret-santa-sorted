"""Health check API endpoints."""

from fastapi import APIRouter, status
from pydantic import BaseModel

from app.config import get_settings

router = APIRouter(tags=["Health"])


class HealthResponse(BaseModel):
    """Schema for the service health check response."""

    status: str
    project: str
    version: str


@router.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="Health Check",
    description="Returns service health status, project name, and API version.",
)
def health_check() -> HealthResponse:
    """Return current application health metadata."""
    settings = get_settings()
    return HealthResponse(
        status="healthy",
        project="Secret Santa, Sorted",
        version=settings.app_version,
    )
