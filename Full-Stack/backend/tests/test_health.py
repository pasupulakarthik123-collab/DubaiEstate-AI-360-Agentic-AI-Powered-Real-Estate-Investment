"""DubaiEstate AI 360 - Health Endpoint Tests (Day 2).

Validates service availability, environment metadata, and dataset cache diagnostics.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_root_endpoint(client):
    """Verify that root endpoint / returns 200 and valid metadata."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "app" in data
    assert "version" in data
    assert "docs_url" in data


def test_health_endpoint(client):
    """Verify that /health returns 200 with required health indicators."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] in ("healthy", "degraded", "initializing")
    assert data["app"] == "DubaiEstate AI 360 API"
    assert "version" in data
    assert "environment" in data
    assert isinstance(data["dataset_loaded"], bool)
    assert isinstance(data["total_records"], int)
    assert data["dataset_loaded"] is True
    assert data["total_records"] > 0


def test_api_v1_health_endpoint(client):
    """Verify that /api/v1/health returns 200 and matches /health."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["dataset_loaded"] is True


def test_api_health_endpoint(client):
    """Verify that /api/health also resolves cleanly."""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
