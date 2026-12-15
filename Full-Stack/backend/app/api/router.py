"""Main API Router aggregating modular route handlers (Week 2 Architecture)."""

from fastapi import APIRouter
from app.api.routes import health, transactions, summary

api_router = APIRouter()

# Mount health routes (/health)
api_router.include_router(health.router)

# Mount transactions routes (/transactions, /transactions/metadata)
api_router.include_router(transactions.router, prefix="/transactions", tags=["Transactions"])

# Mount summary routes (/summary)
api_router.include_router(summary.router, prefix="/summary", tags=["Summary"])

# Mount direct /metadata shortcut
api_router.add_api_route(
    "/metadata",
    transactions.get_metadata,
    methods=["GET"],
    tags=["Metadata"],
    summary="Transaction Filter Metadata",
)
