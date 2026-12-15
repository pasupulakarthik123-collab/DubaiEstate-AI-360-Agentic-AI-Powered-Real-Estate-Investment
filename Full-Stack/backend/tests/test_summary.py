"""DubaiEstate AI 360 - Summary API Tests (Week 2 Day 3).

Validates all 8 required Day 3 testing criteria:
1. Default summary
2. Area-filtered summary
3. Property-type summary
4. Date-filtered summary
5. Combined filters
6. Empty dataset handling
7. Missing-value treatment
8. Independent KPI calculation verification against Pandas
"""

import pytest
import pandas as pd
from fastapi.testclient import TestClient

from app.main import app
from app.utils.data_loader import data_loader
from app.services.summary_service import summary_service


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


# 1. Default summary
def test_1_default_summary(client):
    """Verify default summary structure and core KPIs."""
    response = client.get("/api/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "kpis" in data

    kpis = data["kpis"]
    assert kpis["transaction_count"] > 100000
    assert kpis["total_transaction_value"] > 0
    assert kpis["median_transaction_value"] > 0
    assert kpis["distinct_areas"] > 200
    assert kpis["currency"] == "AED"


# 2. Area-filtered summary
def test_2_area_filtered_summary(client):
    """Verify summary calculated exclusively on matching community."""
    response = client.get("/api/summary?area=Dubai%20Marina")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["filters"]["area"] == "Dubai Marina"

    kpis = data["kpis"]
    assert kpis["transaction_count"] > 0
    assert kpis["distinct_areas"] == 1
    assert kpis["total_transaction_value"] > 0


# 3. Property-type summary
def test_3_property_type_summary(client):
    """Verify summary calculated exclusively on matching property classification."""
    response = client.get("/api/summary?property_type=Unit")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["filters"]["property_type"] == "Unit"
    assert data["kpis"]["transaction_count"] > 0


# 4. Date-filtered summary
def test_4_date_filtered_summary(client):
    """Verify summary bounded by start_date and end_date."""
    response = client.get("/api/summary?start_date=2026-01-01&end_date=2026-01-31")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["filters"]["start_date"] == "2026-01-01"
    assert data["filters"]["end_date"] == "2026-01-31"
    assert data["kpis"]["transaction_count"] > 0


# 5. Combined filters
def test_5_combined_filters(client):
    """Verify summary calculated with combined multi-parameter filters."""
    response = client.get(
        "/api/summary?area=Business%20Bay&property_type=Unit&start_date=2026-01-01&end_date=2026-06-30"
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["filters"]["area"] == "Business Bay"
    assert data["filters"]["property_type"] == "Unit"
    assert data["kpis"]["transaction_count"] > 0


# 6. Empty dataset
def test_6_empty_dataset(client):
    """Verify summary behaves gracefully when dataset or filter yields 0 records."""
    response = client.get("/api/summary?area=NonExistentCommunityName999")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["kpis"]["transaction_count"] == 0
    assert data["kpis"]["total_transaction_value"] == 0.0
    assert data["kpis"]["median_transaction_value"] == 0.0
    assert data["kpis"]["distinct_areas"] == 0


# 7. Missing values treatment
def test_7_missing_values_treatment(client):
    """Verify null/NaN TRANS_VALUE and AREA_EN rows do not distort arithmetic."""
    synthetic = pd.DataFrame([
        {
            "TRANSACTION_NUMBER": "T-NULL-1",
            "INSTANCE_DATE": "2026-03-01 10:00:00",
            "AREA_EN": "Test Community A",
            "PROP_TYPE_EN": "Unit",
            "TRANS_VALUE": 1000000.0,
        },
        {
            "TRANSACTION_NUMBER": "T-NULL-2",
            "INSTANCE_DATE": "2026-03-02 11:00:00",
            "AREA_EN": None,  # Missing area
            "PROP_TYPE_EN": "Unit",
            "TRANS_VALUE": float("nan"),  # Missing value
        },
        {
            "TRANSACTION_NUMBER": "T-NULL-3",
            "INSTANCE_DATE": "2026-03-03 12:00:00",
            "AREA_EN": "Test Community A",
            "PROP_TYPE_EN": "Unit",
            "TRANS_VALUE": 2000000.0,
        },
    ])

    orig = data_loader.get_dataframe()
    try:
        data_loader.set_dataframe(synthetic)
        summary = summary_service.get_summary()
        kpis = summary.kpis

        assert kpis.transaction_count == 3
        # Sum ignores NaN: 1M + 2M = 3M
        assert kpis.total_transaction_value == 3000000.0
        # Median of [1M, 2M] = 1.5M
        assert kpis.median_transaction_value == 1500000.0
        # Distinct non-null areas = 1 ("Test Community A")
        assert kpis.distinct_areas == 1
    finally:
        data_loader.set_dataframe(orig)


# 8. Independent KPI calculation verification
def test_8_independent_kpi_calculation_verification(client):
    """Verify that every KPI produced by /api/summary matches an independent Pandas baseline."""
    df = data_loader.get_dataframe()
    response = client.get("/api/summary")
    assert response.status_code == 200
    kpis = response.json()["kpis"]

    # Independent calculations directly on raw DataFrame:
    expected_count = len(df)
    valid_values = df["TRANS_VALUE"].dropna()
    valid_positive = valid_values[valid_values > 0]
    expected_total = round(float(valid_positive.sum()), 2)
    expected_median = round(float(valid_positive.median()), 2)
    expected_areas = int(df["AREA_EN"].dropna().nunique())

    assert kpis["transaction_count"] == expected_count
    assert kpis["total_transaction_value"] == expected_total
    assert kpis["median_transaction_value"] == expected_median
    assert kpis["distinct_areas"] == expected_areas
