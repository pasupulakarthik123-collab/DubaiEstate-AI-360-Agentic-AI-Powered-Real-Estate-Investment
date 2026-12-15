"""Re-export route handlers for backward compatibility."""

from app.api.routes.health import router, get_health

__all__ = ["router", "get_health"]
