"""DubaiEstate AI 360 - Health Route (Week 2 Day 1).

Provides backend service status, environment details, and dataset cache diagnostics.
"""

from fastapi import APIRouter, status
from app.config import settings
from app.schemas.common import HealthResponse
from app.utils.data_loader import data_loader

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="Backend Health Check",
    description="Returns operational status, environment, and dataset cache diagnostics.",
)
async def get_health() -> HealthResponse:
    """Return application operational health and dataset availability status."""
    is_loaded = data_loader.is_loaded
    total_records = data_loader.total_records
    has_error = data_loader.load_error is not None

    status_str = "healthy"
    if has_error:
        status_str = "degraded"
    elif not is_loaded:
        status_str = "initializing"

    return HealthResponse(
        status=status_str,
        app=settings.app_name,
        version=settings.app_version,
        environment=settings.app_env,
        dataset_loaded=is_loaded and total_records > 0,
        total_records=total_records,
    )
