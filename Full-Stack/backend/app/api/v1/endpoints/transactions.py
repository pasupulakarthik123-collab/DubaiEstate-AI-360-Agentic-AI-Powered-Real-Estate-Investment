"""Re-export route handlers for backward compatibility."""

from app.api.routes.transactions import router, get_transactions, get_metadata

__all__ = ["router", "get_transactions", "get_metadata"]
