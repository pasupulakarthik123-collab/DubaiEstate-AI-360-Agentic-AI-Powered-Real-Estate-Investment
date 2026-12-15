"""DubaiEstate AI 360 - Transaction Listing API Tests (Week 2 Day 2).

Validates all 11 required Day 2 testing criteria:
1. Default listing
2. Pagination
3. Area filtering
4. Property type filtering
5. Date filtering
6. Combined filters
7. Empty results
8. Invalid page (HTTP 422)
9. Invalid page size (HTTP 422)
10. Invalid date range (HTTP 422)
11. Missing dataset handling
"""

import pytest
import pandas as pd
from fastapi.testclient import TestClient

from app.main import app
from app.utils.data_loader import data_loader


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


# 1. Default listing
def test_1_default_listing(client):
    """Verify default transaction listing (page=1, page_size=20)."""
    response = client.get("/api/transactions")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["page"] == 1
    assert data["page_size"] == 20
    assert data["total"] > 100000
    assert data["total_pages"] > 0
    assert len(data["items"]) == 20

    first_item = data["items"][0]
    assert "transaction_number" in first_item
    assert "instance_date" in first_item
    assert "area_en" in first_item
    assert "prop_type_en" in first_item
    assert "trans_value" in first_item


# 2. Pagination
def test_2_pagination(client):
    """Verify deterministic custom pagination (page=3, page_size=15)."""
    response = client.get("/api/transactions?page=3&page_size=15")
    assert response.status_code == 200
    data = response.json()
    assert data["page"] == 3
    assert data["page_size"] == 15
    assert len(data["items"]) == 15


# 3. Area filtering
def test_3_area_filtering(client):
    """Verify community filtering on actual AREA_EN field."""
    response = client.get("/api/transactions?area=Dubai%20Marina")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["total"] > 0
    for item in data["items"]:
        assert "dubai marina" in item["area_en"].lower()


# 4. Property type filtering
def test_4_property_type_filtering(client):
    """Verify property classification filtering on PROP_TYPE_EN."""
    response = client.get("/api/transactions?property_type=Unit")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["total"] > 0
    for item in data["items"]:
        matches = (item.get("prop_type_en") or "").lower() == "unit" or (item.get("prop_sb_type_en") or "").lower() == "unit"
        assert matches


# 5. Date filtering
def test_5_date_filtering(client):
    """Verify chronological date filtering on INSTANCE_DATE."""
    response = client.get("/api/transactions?start_date=2026-01-01&end_date=2026-01-31")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["total"] > 0
    for item in data["items"]:
        item_date = item["instance_date"][:10]
        assert "2026-01-01" <= item_date <= "2026-01-31"


# 6. Combined filters
def test_6_combined_filters(client):
    """Verify combined multi-field query parameters working in unison."""
    response = client.get(
        "/api/transactions?area=Business%20Bay&property_type=Unit&start_date=2026-01-01&end_date=2026-06-30"
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    if data["items"]:
        for item in data["items"]:
            assert "business bay" in (item["area_en"] or "").lower()
            assert (item["prop_type_en"] or "").lower() == "unit"
            assert "2026-01-01" <= item["instance_date"][:10] <= "2026-06-30"


# 7. Empty results
def test_7_empty_results(client):
    """Verify non-existent search criteria returns empty items with HTTP 200."""
    response = client.get("/api/transactions?area=NonExistentCommunityName999")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["total"] == 0
    assert data["total_pages"] == 0
    assert len(data["items"]) == 0


# 8. Invalid page
def test_8_invalid_page(client):
    """Verify rejection of non-positive page number (returns HTTP 422)."""
    response = client.get("/api/transactions?page=0")
    assert response.status_code == 422


# 9. Invalid page size
def test_9_invalid_page_size(client):
    """Verify rejection of out-of-bounds page size > 100 (returns HTTP 422)."""
    response = client.get("/api/transactions?page_size=500")
    assert response.status_code == 422


# 10. Invalid date range
def test_10_invalid_date_range(client):
    """Verify rejection when start_date is after end_date or malformed (returns HTTP 422)."""
    # Reversed chronological order
    res_reversed = client.get("/api/transactions?start_date=2026-12-31&end_date=2026-01-01")
    assert res_reversed.status_code == 422
    assert "start_date cannot be chronologically after end_date" in res_reversed.json()["detail"]

    # Malformed date string
    res_malformed = client.get("/api/transactions?start_date=not-a-valid-date")
    assert res_malformed.status_code == 422
    assert "Expected format is YYYY-MM-DD" in res_malformed.json()["detail"]


# 11. Missing dataset
def test_11_missing_dataset(client):
    """Verify graceful empty response when dataset is missing/empty."""
    original_df = data_loader.get_dataframe()
    try:
        data_loader.set_dataframe(pd.DataFrame())
        response = client.get("/api/transactions")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["total"] == 0
        assert data["items"] == []
    finally:
        data_loader.set_dataframe(original_df)
