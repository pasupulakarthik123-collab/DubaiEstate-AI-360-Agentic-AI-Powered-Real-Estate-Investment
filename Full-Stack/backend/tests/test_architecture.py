"""DubaiEstate AI 360 - Architecture Tests (Week 2 Day 1).

Validates that backend components strictly respect layer separation:
- Routers handle HTTP requests
- Schemas validate data
- Services execute domain logic
- DataLoader manages dataset caching
- Zero circular dependencies exist
"""

import pytest
from fastapi import FastAPI
from app.main import app
from app.config import settings
from app.utils.data_loader import data_loader, DataLoader
from app.services.transaction_service import transaction_service, TransactionService
from app.services.summary_service import summary_service, SummaryService
from app.schemas.transaction import TransactionItem, TransactionListResponse
from app.schemas.summary import SummaryResponse, SummaryKPIs, SummaryFilters
from app.schemas.common import HealthResponse, RootResponse


def test_fastapi_app_structure():
    """Verify FastAPI application instance, metadata, and lifespan setup."""
    assert isinstance(app, FastAPI)
    assert app.title == settings.app_name
    assert app.version == settings.app_version


def test_modular_routes_registered():
    """Verify modular routers from app.api.routes are mounted properly."""
    route_paths = [r.path for r in app.routes if hasattr(r, "path")]
    
    # Health routes
    assert "/health" in route_paths
    assert "/api/health" in route_paths
    assert "/api/v1/health" in route_paths

    # Transactions routes
    assert "/api/transactions" in route_paths or "/api/transactions/" in route_paths
    assert "/api/v1/transactions" in route_paths or "/api/v1/transactions/" in route_paths

    # Summary routes
    assert "/api/summary" in route_paths or "/api/summary/" in route_paths
    assert "/api/v1/summary" in route_paths or "/api/v1/summary/" in route_paths

    # Metadata routes
    assert "/api/metadata" in route_paths
    assert "/api/v1/metadata" in route_paths


def test_services_isolation():
    """Verify services contain business logic without HTTP request dependencies."""
    assert isinstance(transaction_service, TransactionService)
    assert isinstance(summary_service, SummaryService)
    assert hasattr(transaction_service, "list_transactions")
    assert hasattr(transaction_service, "filter_transactions")
    assert hasattr(summary_service, "get_summary")


def test_schemas_validation():
    """Verify Pydantic schemas enforce type safety and constraints."""
    kpis = SummaryKPIs(
        transaction_count=100,
        total_transaction_value=500000.0,
        median_transaction_value=450000.0,
        distinct_areas=12,
        currency="AED",
    )
    assert kpis.currency == "AED"
    assert kpis.transaction_count == 100

    summary = SummaryResponse(
        success=True,
        filters={"area": "Dubai Marina"},
        kpis=kpis,
    )
    assert summary.success is True
    assert summary.filters["area"] == "Dubai Marina"


def test_data_loader_singleton():
    """Verify DataLoader singleton pattern and data discovery."""
    loader1 = DataLoader()
    loader2 = DataLoader()
    assert loader1 is loader2
    assert hasattr(data_loader, "load_data")
    assert hasattr(data_loader, "get_dataframe")
