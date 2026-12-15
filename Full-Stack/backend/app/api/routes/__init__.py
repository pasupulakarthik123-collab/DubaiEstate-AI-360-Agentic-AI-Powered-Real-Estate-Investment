"""Export modular API route modules (Week 2 Architecture)."""

from app.api.routes import health, transactions, summary

__all__ = ["health", "transactions", "summary"]
