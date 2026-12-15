"""DubaiEstate AI 360 - Backend Application Entry Point.

FastAPI application providing health checks, transaction analytics,
and real estate data intelligence for Dubai real estate transactions.
"""

from contextlib import asynccontextmanager
from typing import Optional
from fastapi import FastAPI, Query, status
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.api.router import api_router
from app.api.routes.health import get_health
from app.api.routes.summary import get_summary
from app.api.routes.transactions import get_transactions, get_metadata
from app.schemas.common import RootResponse, HealthResponse
from app.schemas.summary import SummaryResponse
from app.schemas.transaction import (
    TransactionListResponse,
    TransactionMetadataResponse,
)
from app.utils.logger import logger
from app.utils.data_loader import data_loader


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager: initializes dataset cache on startup."""
    logger.info(
        "Starting %s in %s mode (Host: %s, Port: %s)",
        settings.app_name,
        settings.app_env,
        settings.backend_host,
        settings.backend_port,
    )
    try:
        df = data_loader.load_data()
        logger.info("Dataset cache warmed with %d transaction records", len(df))
    except Exception as exc:
        logger.error("Error during startup dataset loading: %s", exc)
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Agentic AI-Powered Real Estate Investment, Brokerage & Property Management Intelligence Platform API",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# Configure CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. Mount API Router at /api/v1
app.include_router(api_router, prefix=settings.api_v1_prefix)

# 2. Mount API Router at /api (supporting /api/transactions, /api/summary, /api/metadata, /api/health)
app.include_router(api_router, prefix="/api")


@app.get(
    "/",
    response_model=RootResponse,
    summary="Root Service Status",
    tags=["Root"],
)
async def root() -> RootResponse:
    """Return backend service metadata and documentation links."""
    return RootResponse(
        message="DubaiEstate AI 360 Backend API is running.",
        app=settings.app_name,
        version=settings.app_version,
        docs_url="/docs",
    )


# Health check direct endpoint
@app.get(
    "/health",
    response_model=HealthResponse,
    summary="Health Check",
    tags=["Health"],
)
async def health_check() -> HealthResponse:
    """Return operational health status for monitoring."""
    return await get_health()


# Direct summary shortcut
@app.get(
    "/summary",
    response_model=SummaryResponse,
    summary="Platform Summary KPIs",
    tags=["Summary"],
    include_in_schema=False,
)
async def direct_summary(
    area: Optional[str] = Query(None),
    property_type: Optional[str] = Query(None),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
) -> SummaryResponse:
    """Retrieve summary KPIs directly."""
    return await get_summary(
        area=area,
        property_type=property_type,
        start_date=start_date,
        end_date=end_date,
    )
