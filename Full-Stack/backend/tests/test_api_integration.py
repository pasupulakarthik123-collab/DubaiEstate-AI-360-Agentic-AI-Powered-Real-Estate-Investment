"""DubaiEstate AI 360 - Integration and API Tests (Week 2 Day 13 / Day 6).

Executes comprehensive end-to-end API tests against a controlled, synthetic
fixture dataset (isolated from the 134,000+ production dataset) using FastAPI TestClient.

Covers:
1. Health endpoint checks (GET /health, GET /api/health)
2. All 12 required Transaction Listing API scenarios:
   - 1. Successful transaction listing
   - 2. Default pagination
   - 3. Custom page number
   - 4. Custom page size
   - 5. Area filtering
   - 6. Property type filtering
   - 7. Combined filters
   - 8. Empty filtered results
   - 9. Invalid page number (HTTP 422)
   - 10. Invalid page size (HTTP 422)
   - 11. Page size exceeding configured maximum (HTTP 422)
   - 12. Invalid filter values and parameter validation (HTTP 422)
3. Summary API Tests with independent calculations derived directly from the fixture:
   - Successful summary response & correct KPI calculations
   - Summary with area filter
   - Summary with property type filter
   - Summary with combined filters
   - Summary with empty filtered results
   - Missing and invalid values treatment
4. Filter metadata verification (GET /api/metadata)
"""

import pytest
import pandas as pd
from fastapi.testclient import TestClient

from app.main import app
from app.utils.data_loader import data_loader


# ==============================================================================
# SYNTHETIC FIXTURE DATASET DEFINITION
# ==============================================================================
# Contains 12 curated records with known characteristics:
# - Areas: "Dubai Marina", "Business Bay", "Downtown Dubai", "Palm Jumeirah", and one null
# - Types: "Unit", "Building", "Land"
# - Subtypes: "Flat", "Villa", "Office"
# - Dates: Span Jan to Mar 2026
# - Values: Positive values, plus 1 null value and 1 zero value to test robust aggregation
# ==============================================================================
RAW_FIXTURE_RECORDS = [
    {
        "TRANSACTION_NUMBER": "FIX-001",
        "INSTANCE_DATE": "2026-01-10 10:00:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell - Pre registration",
        "IS_OFFPLAN_EN": "Off-Plan",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": "Dubai Marina",
        "PROP_TYPE_EN": "Unit",
        "PROP_SB_TYPE_EN": "Flat",
        "TRANS_VALUE": 1200000.0,
        "PROCEDURE_AREA": 85.5,
        "ACTUAL_AREA": 85.5,
        "ROOMS_EN": "1 B/R",
    },
    {
        "TRANSACTION_NUMBER": "FIX-002",
        "INSTANCE_DATE": "2026-01-15 11:30:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Ready",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": "Dubai Marina",
        "PROP_TYPE_EN": "Unit",
        "PROP_SB_TYPE_EN": "Flat",
        "TRANS_VALUE": 2400000.0,
        "PROCEDURE_AREA": 130.0,
        "ACTUAL_AREA": 130.0,
        "ROOMS_EN": "2 B/R",
    },
    {
        "TRANSACTION_NUMBER": "FIX-003",
        "INSTANCE_DATE": "2026-01-20 14:00:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Ready",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Commercial",
        "AREA_EN": "Business Bay",
        "PROP_TYPE_EN": "Unit",
        "PROP_SB_TYPE_EN": "Office",
        "TRANS_VALUE": 1800000.0,
        "PROCEDURE_AREA": 110.0,
        "ACTUAL_AREA": 110.0,
        "ROOMS_EN": None,
    },
    {
        "TRANSACTION_NUMBER": "FIX-004",
        "INSTANCE_DATE": "2026-02-05 09:15:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Ready",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": "Business Bay",
        "PROP_TYPE_EN": "Unit",
        "PROP_SB_TYPE_EN": "Flat",
        "TRANS_VALUE": 1500000.0,
        "PROCEDURE_AREA": 95.0,
        "ACTUAL_AREA": 95.0,
        "ROOMS_EN": "1 B/R",
    },
    {
        "TRANSACTION_NUMBER": "FIX-005",
        "INSTANCE_DATE": "2026-02-12 16:45:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Off-Plan",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": "Downtown Dubai",
        "PROP_TYPE_EN": "Unit",
        "PROP_SB_TYPE_EN": "Flat",
        "TRANS_VALUE": 3500000.0,
        "PROCEDURE_AREA": 150.0,
        "ACTUAL_AREA": 150.0,
        "ROOMS_EN": "2 B/R",
    },
    {
        "TRANSACTION_NUMBER": "FIX-006",
        "INSTANCE_DATE": "2026-02-20 12:00:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Ready",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": "Palm Jumeirah",
        "PROP_TYPE_EN": "Building",
        "PROP_SB_TYPE_EN": "Villa",
        "TRANS_VALUE": 15000000.0,
        "PROCEDURE_AREA": 650.0,
        "ACTUAL_AREA": 650.0,
        "ROOMS_EN": "5 B/R",
    },
    {
        "TRANSACTION_NUMBER": "FIX-007",
        "INSTANCE_DATE": "2026-03-01 13:20:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Ready",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Commercial",
        "AREA_EN": "Downtown Dubai",
        "PROP_TYPE_EN": "Building",
        "PROP_SB_TYPE_EN": "Building",
        "TRANS_VALUE": 50000000.0,
        "PROCEDURE_AREA": 2500.0,
        "ACTUAL_AREA": 2500.0,
        "ROOMS_EN": None,
    },
    {
        "TRANSACTION_NUMBER": "FIX-008",
        "INSTANCE_DATE": "2026-03-05 15:10:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Ready",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": "Palm Jumeirah",
        "PROP_TYPE_EN": "Land",
        "PROP_SB_TYPE_EN": "Commercial",
        "TRANS_VALUE": 25000000.0,
        "PROCEDURE_AREA": 1200.0,
        "ACTUAL_AREA": 1200.0,
        "ROOMS_EN": None,
    },
    {
        "TRANSACTION_NUMBER": "FIX-009",
        "INSTANCE_DATE": "2026-03-10 11:00:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Off-Plan",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": "Dubai Marina",
        "PROP_TYPE_EN": "Unit",
        "PROP_SB_TYPE_EN": "Flat",
        "TRANS_VALUE": 950000.0,
        "PROCEDURE_AREA": 65.0,
        "ACTUAL_AREA": 65.0,
        "ROOMS_EN": "Studio",
    },
    {
        "TRANSACTION_NUMBER": "FIX-010",
        "INSTANCE_DATE": "2026-03-15 10:30:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Ready",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": "Business Bay",
        "PROP_TYPE_EN": "Unit",
        "PROP_SB_TYPE_EN": "Flat",
        "TRANS_VALUE": 2100000.0,
        "PROCEDURE_AREA": 120.0,
        "ACTUAL_AREA": 120.0,
        "ROOMS_EN": "2 B/R",
    },
    {
        # Edge record: null transaction value
        "TRANSACTION_NUMBER": "FIX-011",
        "INSTANCE_DATE": "2026-03-18 16:00:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Ready",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": "Business Bay",
        "PROP_TYPE_EN": "Unit",
        "PROP_SB_TYPE_EN": "Flat",
        "TRANS_VALUE": float("nan"),
        "PROCEDURE_AREA": 80.0,
        "ACTUAL_AREA": 80.0,
        "ROOMS_EN": "1 B/R",
    },
    {
        # Edge record: zero transaction value & null area
        "TRANSACTION_NUMBER": "FIX-012",
        "INSTANCE_DATE": "2026-03-20 17:00:00",
        "GROUP_EN": "Sales",
        "PROCEDURE_EN": "Sell",
        "IS_OFFPLAN_EN": "Ready",
        "IS_FREE_HOLD_EN": "Free Hold",
        "USAGE_EN": "Residential",
        "AREA_EN": None,
        "PROP_TYPE_EN": "Unit",
        "PROP_SB_TYPE_EN": "Flat",
        "TRANS_VALUE": 0.0,
        "PROCEDURE_AREA": 70.0,
        "ACTUAL_AREA": 70.0,
        "ROOMS_EN": "1 B/R",
    },
]


@pytest.fixture(scope="module")
def fixture_dataframe():
    """Create a pandas DataFrame from raw fixture records."""
    df = pd.DataFrame(RAW_FIXTURE_RECORDS)
    df["DATE_ONLY"] = df["INSTANCE_DATE"].str.slice(0, 10)
    return df


@pytest.fixture(scope="module")
def client(fixture_dataframe):
    """TestClient configured with the small synthetic fixture dataset."""
    orig_df = data_loader.get_dataframe()
    try:
        data_loader.set_dataframe(fixture_dataframe)
        with TestClient(app) as test_client:
            yield test_client
    finally:
        data_loader.set_dataframe(orig_df)


# ==============================================================================
# SECTION 1: HEALTH ENDPOINT TESTS
# ==============================================================================

def test_health_endpoints(client):
    """Verify health endpoints return HTTP 200 with healthy status."""
    res_root = client.get("/health")
    assert res_root.status_code == 200
    assert res_root.json()["status"] in ("healthy", "ok")

    res_api = client.get("/api/health")
    assert res_api.status_code == 200
    assert res_api.json()["status"] in ("healthy", "ok")


# ==============================================================================
# SECTION 2: TRANSACTION LISTING API TESTS (ALL 12 SCENARIOS)
# ==============================================================================

def test_tx_scenario_1_successful_listing(client, fixture_dataframe):
    """Scenario 1: Successful transaction listing with expected response structure."""
    response = client.get("/api/transactions")
    assert response.status_code == 200
    data = response.json()

    # Verify expected schema structure
    assert "success" in data and data["success"] is True
    assert "total" in data
    assert "page" in data
    assert "page_size" in data
    assert "total_pages" in data
    assert "items" in data
    assert isinstance(data["items"], list)
    assert data["total"] == len(fixture_dataframe)


def test_tx_scenario_2_default_pagination(client, fixture_dataframe):
    """Scenario 2: Default pagination parameters (page=1, page_size=20)."""
    response = client.get("/api/transactions")
    assert response.status_code == 200
    data = response.json()

    assert data["page"] == 1
    assert data["page_size"] == 20
    # Since fixture has 12 items, page 1 returns all 12 items
    assert len(data["items"]) == len(fixture_dataframe)


def test_tx_scenario_3_custom_page_number(client):
    """Scenario 3: Custom page number with pagination slicing."""
    # With page_size=4, page 2 should return items 4 to 7 (zero-indexed)
    response = client.get("/api/transactions?page=2&page_size=4")
    assert response.status_code == 200
    data = response.json()

    assert data["page"] == 2
    assert data["page_size"] == 4
    assert len(data["items"]) == 4
    # First item of page 2 should be FIX-005
    assert data["items"][0]["transaction_number"] == "FIX-005"


def test_tx_scenario_4_custom_page_size(client):
    """Scenario 4: Custom page size limiting item count."""
    response = client.get("/api/transactions?page=1&page_size=5")
    assert response.status_code == 200
    data = response.json()

    assert data["page_size"] == 5
    assert len(data["items"]) == 5
    assert data["items"][0]["transaction_number"] == "FIX-001"
    assert data["items"][4]["transaction_number"] == "FIX-005"


def test_tx_scenario_5_area_filtering(client, fixture_dataframe):
    """Scenario 5: Area filtering against AREA_EN."""
    area_target = "Dubai Marina"
    response = client.get(f"/api/transactions?area={area_target}")
    assert response.status_code == 200
    data = response.json()

    expected_count = len(
        fixture_dataframe[
            fixture_dataframe["AREA_EN"].astype(str).str.contains(area_target, case=False, na=False)
        ]
    )
    assert data["total"] == expected_count
    for item in data["items"]:
        assert area_target.lower() in (item["area_en"] or "").lower()


def test_tx_scenario_6_property_type_filtering(client, fixture_dataframe):
    """Scenario 6: Property type filtering against PROP_TYPE_EN."""
    prop_type = "Building"
    response = client.get(f"/api/transactions?property_type={prop_type}")
    assert response.status_code == 200
    data = response.json()

    expected_count = len(
        fixture_dataframe[
            fixture_dataframe["PROP_TYPE_EN"].astype(str).str.lower() == prop_type.lower()
        ]
    )
    assert data["total"] == expected_count
    for item in data["items"]:
        assert (item["prop_type_en"] or "").lower() == prop_type.lower()


def test_tx_scenario_7_combined_filters(client, fixture_dataframe):
    """Scenario 7: Combined multi-parameter filters working concurrently."""
    area = "Business Bay"
    prop_type = "Unit"
    start_date = "2026-01-01"
    end_date = "2026-02-28"

    response = client.get(
        f"/api/transactions?area={area}&property_type={prop_type}&start_date={start_date}&end_date={end_date}"
    )
    assert response.status_code == 200
    data = response.json()

    # Calculate expected count from fixture directly
    mask = (
        fixture_dataframe["AREA_EN"].astype(str).str.contains(area, case=False, na=False)
        & (fixture_dataframe["PROP_TYPE_EN"].astype(str).str.lower() == prop_type.lower())
        & (fixture_dataframe["DATE_ONLY"] >= start_date)
        & (fixture_dataframe["DATE_ONLY"] <= end_date)
    )
    expected_count = len(fixture_dataframe[mask])

    assert data["total"] == expected_count
    for item in data["items"]:
        assert area.lower() in (item["area_en"] or "").lower()
        assert (item["prop_type_en"] or "").lower() == prop_type.lower()
        item_date = (item["instance_date"] or "")[:10]
        assert start_date <= item_date <= end_date


def test_tx_scenario_8_empty_filtered_results(client):
    """Scenario 8: Non-matching filter returns HTTP 200 with total=0 and items=[]."""
    response = client.get("/api/transactions?area=ImaginaryCommunityXYZ999")
    assert response.status_code == 200
    data = response.json()

    assert data["success"] is True
    assert data["total"] == 0
    assert data["total_pages"] == 0
    assert data["items"] == []


def test_tx_scenario_9_invalid_page_number(client):
    """Scenario 9: Rejection of non-positive page number returning HTTP 422."""
    res_zero = client.get("/api/transactions?page=0")
    assert res_zero.status_code == 422

    res_negative = client.get("/api/transactions?page=-5")
    assert res_negative.status_code == 422


def test_tx_scenario_10_invalid_page_size(client):
    """Scenario 10: Rejection of zero or negative page size returning HTTP 422."""
    res_zero = client.get("/api/transactions?page_size=0")
    assert res_zero.status_code == 422

    res_negative = client.get("/api/transactions?page_size=-10")
    assert res_negative.status_code == 422


def test_tx_scenario_11_page_size_exceeding_maximum(client):
    """Scenario 11: Rejection of page size exceeding maximum (100) returning HTTP 422."""
    res_excessive = client.get("/api/transactions?page_size=101")
    assert res_excessive.status_code == 422

    res_huge = client.get("/api/transactions?page_size=500")
    assert res_huge.status_code == 422


def test_tx_scenario_12_invalid_filter_values(client):
    """Scenario 12: Invalid date formats and inverted chronological ranges returning HTTP 422."""
    # Reversed chronological date range
    res_inverted = client.get("/api/transactions?start_date=2026-12-31&end_date=2026-01-01")
    assert res_inverted.status_code == 422
    assert "start_date cannot be chronologically after end_date" in res_inverted.json()["detail"]

    # Malformed date string
    res_bad_date = client.get("/api/transactions?start_date=not-a-valid-date")
    assert res_bad_date.status_code == 422
    assert "Expected format is YYYY-MM-DD" in res_bad_date.json()["detail"]

    # Negative min_value
    res_neg_val = client.get("/api/transactions?min_value=-1000")
    assert res_neg_val.status_code == 422

    # Malformed non-integer page
    res_str_page = client.get("/api/transactions?page=first")
    assert res_str_page.status_code == 422


# ==============================================================================
# SECTION 3: SUMMARY API TESTS (AGAINST FIXTURE DATASET)
# ==============================================================================

def test_summary_scenario_1_kpi_calculations(client, fixture_dataframe):
    """Summary 1: Verify correct KPI calculations computed directly from fixture."""
    response = client.get("/api/summary")
    assert response.status_code == 200
    data = response.json()

    assert data["success"] is True
    assert "kpis" in data
    kpis = data["kpis"]

    # Independently compute expected metrics from fixture dataframe
    expected_count = len(fixture_dataframe)
    valid_vals = fixture_dataframe["TRANS_VALUE"].dropna()
    positive_vals = valid_vals[valid_vals > 0]
    expected_total_value = round(float(positive_vals.sum()), 2)
    expected_median_value = round(float(positive_vals.median()), 2)
    expected_distinct_areas = int(fixture_dataframe["AREA_EN"].dropna().nunique())

    assert kpis["transaction_count"] == expected_count
    assert kpis["total_transaction_value"] == expected_total_value
    assert kpis["median_transaction_value"] == expected_median_value
    assert kpis["distinct_areas"] == expected_distinct_areas
    assert kpis["currency"] == "AED"


def test_summary_scenario_2_area_filter(client, fixture_dataframe):
    """Summary 2: Summary computed exclusively on matching community."""
    area_target = "Dubai Marina"
    response = client.get(f"/api/summary?area={area_target}")
    assert response.status_code == 200
    data = response.json()

    kpis = data["kpis"]
    # Independently compute expected metrics for Dubai Marina
    subset = fixture_dataframe[
        fixture_dataframe["AREA_EN"].astype(str).str.contains(area_target, case=False, na=False)
    ]
    expected_count = len(subset)
    pos_vals = subset["TRANS_VALUE"].dropna()
    pos_vals = pos_vals[pos_vals > 0]

    assert kpis["transaction_count"] == expected_count
    assert kpis["total_transaction_value"] == round(float(pos_vals.sum()), 2)
    assert kpis["median_transaction_value"] == round(float(pos_vals.median()), 2)
    assert kpis["distinct_areas"] == 1


def test_summary_scenario_3_property_type_filter(client, fixture_dataframe):
    """Summary 3: Summary computed exclusively on matching property classification."""
    prop_type = "Building"
    response = client.get(f"/api/summary?property_type={prop_type}")
    assert response.status_code == 200
    data = response.json()

    kpis = data["kpis"]
    subset = fixture_dataframe[
        fixture_dataframe["PROP_TYPE_EN"].astype(str).str.lower() == prop_type.lower()
    ]
    pos_vals = subset["TRANS_VALUE"].dropna()
    pos_vals = pos_vals[pos_vals > 0]

    assert kpis["transaction_count"] == len(subset)
    assert kpis["total_transaction_value"] == round(float(pos_vals.sum()), 2)
    assert kpis["median_transaction_value"] == round(float(pos_vals.median()), 2)


def test_summary_scenario_4_combined_filters(client, fixture_dataframe):
    """Summary 4: Summary computed with combined area, property type, and dates."""
    area = "Business Bay"
    prop_type = "Unit"
    start_date = "2026-01-01"
    end_date = "2026-02-28"

    response = client.get(
        f"/api/summary?area={area}&property_type={prop_type}&start_date={start_date}&end_date={end_date}"
    )
    assert response.status_code == 200
    data = response.json()

    mask = (
        fixture_dataframe["AREA_EN"].astype(str).str.contains(area, case=False, na=False)
        & (fixture_dataframe["PROP_TYPE_EN"].astype(str).str.lower() == prop_type.lower())
        & (fixture_dataframe["DATE_ONLY"] >= start_date)
        & (fixture_dataframe["DATE_ONLY"] <= end_date)
    )
    subset = fixture_dataframe[mask]
    pos_vals = subset["TRANS_VALUE"].dropna()
    pos_vals = pos_vals[pos_vals > 0]

    kpis = data["kpis"]
    assert kpis["transaction_count"] == len(subset)
    assert kpis["total_transaction_value"] == round(float(pos_vals.sum()), 2)
    assert kpis["median_transaction_value"] == round(float(pos_vals.median()), 2)


def test_summary_scenario_5_empty_filtered_results(client):
    """Summary 5: Non-existent filter criteria returns zeroed KPIs with HTTP 200."""
    response = client.get("/api/summary?area=NonExistentCommunityName999")
    assert response.status_code == 200
    data = response.json()

    assert data["success"] is True
    kpis = data["kpis"]
    assert kpis["transaction_count"] == 0
    assert kpis["total_transaction_value"] == 0.0
    assert kpis["median_transaction_value"] == 0.0
    assert kpis["distinct_areas"] == 0


def test_summary_scenario_6_missing_values_treatment(client, fixture_dataframe):
    """Summary 6: NaN and zero consideration values do not corrupt totals or medians."""
    response = client.get("/api/summary")
    assert response.status_code == 200
    data = response.json()
    kpis = data["kpis"]

    # Verify count includes all 12 rows
    assert kpis["transaction_count"] == 12
    # Verify NaN and 0.0 do not distort positive sum
    pos_subset = fixture_dataframe[fixture_dataframe["TRANS_VALUE"] > 0]["TRANS_VALUE"]
    assert kpis["total_transaction_value"] == round(float(pos_subset.sum()), 2)
    assert kpis["median_transaction_value"] == round(float(pos_subset.median()), 2)


def test_summary_validation_errors(client):
    """Verify summary endpoint input validations return HTTP 422."""
    # Reversed chronological date range
    res_inverted = client.get("/api/summary?start_date=2026-12-31&end_date=2026-01-01")
    assert res_inverted.status_code == 422

    # Malformed date string
    res_malformed = client.get("/api/summary?start_date=2026-99-99")
    assert res_malformed.status_code == 422


# ==============================================================================
# SECTION 4: METADATA ENDPOINT VERIFICATION
# ==============================================================================

def test_metadata_endpoint(client, fixture_dataframe):
    """Verify /api/metadata returns distinct areas and property types from fixture."""
    response = client.get("/api/metadata")
    assert response.status_code == 200
    data = response.json()

    assert data["success"] is True
    assert "areas" in data
    assert "property_types" in data

    # Verify communities from fixture are present in metadata areas list
    for area in ["Business Bay", "Downtown Dubai", "Dubai Marina", "Palm Jumeirah"]:
        assert area in data["areas"]

    # Verify classifications from fixture
    for prop_type in ["Building", "Land", "Unit"]:
        assert prop_type in data["property_types"]
