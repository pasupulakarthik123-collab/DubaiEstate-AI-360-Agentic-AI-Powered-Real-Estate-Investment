# DubaiEstate AI 360 — API Documentation (Week 2)

**Base URL:** `http://127.0.0.1:8000`  
**Interactive Swagger UI:** `http://127.0.0.1:8000/docs`  
**ReDoc UI:** `http://127.0.0.1:8000/redoc`

---

## 1. Health Endpoints

### `GET /health` (and `GET /api/v1/health`, `GET /api/health`)
Returns operational availability, environment metadata, and dataset cache diagnostics.

- **Status Code:** `200 OK`
- **Response Model:** `HealthResponse`

#### Example Response:
```json
{
  "status": "healthy",
  "app": "DubaiEstate AI 360 API",
  "version": "0.1.0",
  "environment": "development",
  "dataset_loaded": true,
  "total_records": 134185
}
```

---

## 2. Transactions Listing API (Week 2 Day 2)

### `GET /api/transactions` (and `GET /api/v1/transactions`)
Query real estate transactions with deterministic pagination and multi-field filtering.

#### Query Parameters:
| Parameter | Type | Required | Default | Description | Validation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `page` | `int` | No | `1` | Page number (1-based index) | Must be `>= 1` (returns HTTP 422 if `< 1`) |
| `page_size` | `int` | No | `20` | Records per page | `1 <= page_size <= 100` (returns HTTP 422 if out of bounds) |
| `area` | `string` | No | `null` | Filter by area / community name | Case-insensitive substring match |
| `property_type` | `string` | No | `null` | Property classification or subtype | Matches `PROP_TYPE_EN` or `PROP_SB_TYPE_EN` |
| `start_date` | `string` | No | `null` | Chronological start date | Format: `YYYY-MM-DD` (returns HTTP 422 if malformed) |
| `end_date` | `string` | No | `null` | Chronological end date | Format: `YYYY-MM-DD` (returns HTTP 422 if malformed) |
| `min_value` | `float` | No | `null` | Minimum transaction value in AED | Must be `>= 0` |
| `max_value` | `float` | No | `null` | Maximum transaction value in AED | Must be `>= 0` |

#### Example Request:
```http
GET /api/transactions?area=Dubai%20Marina&property_type=Unit&start_date=2026-01-01&end_date=2026-06-30&page=1&page_size=2
```

#### Example Response (`200 OK`):
```json
{
  "success": true,
  "total": 1284,
  "page": 1,
  "page_size": 2,
  "total_pages": 642,
  "items": [
    {
      "transaction_number": "102-1200-2026",
      "instance_date": "2026-01-05 11:22:45",
      "group_en": "Sales",
      "procedure_en": "Sell - Pre registration",
      "is_offplan_en": "Off-Plan",
      "is_free_hold_en": "Free Hold",
      "usage_en": "Residential",
      "area_en": "Dubai Marina",
      "prop_type_en": "Unit",
      "prop_sb_type_en": "Flat",
      "trans_value": 2450000.0,
      "procedure_area": 98.5,
      "actual_area": 98.5,
      "rooms_en": "2 B/R",
      "parking": 1.0,
      "nearest_metro_en": "DMCC Metro Station",
      "nearest_mall_en": "Dubai Marina Mall",
      "nearest_landmark_en": "Marina Walk",
      "total_buyer": 1.0,
      "total_seller": 1.0,
      "master_project_en": "Dubai Marina",
      "project_en": "Marina Gate II"
    }
  ]
}
```

#### Error Validation Responses (`422 Unprocessable Entity`):
- **Malformed date:**
  ```json
  {
    "detail": "Invalid date format for 'start_date': 'invalid-date'. Expected format is YYYY-MM-DD."
  }
  ```
- **Inverted date range (`start_date > end_date`):**
  ```json
  {
    "detail": "start_date cannot be chronologically after end_date."
  }
  ```

---

## 3. Summary & KPI Analytics API (Week 2 Day 3)

### `GET /api/summary` (and `GET /api/v1/summary`)
Calculates platform-wide aggregate KPIs across all records matching the filter criteria.

#### Query Parameters:
| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `area` | `string` | No | Community name filter |
| `property_type` | `string` | No | Property type classification |
| `start_date` | `string` | No | Chronological start date (YYYY-MM-DD) |
| `end_date` | `string` | No | Chronological end date (YYYY-MM-DD) |

#### Example Request:
```http
GET /api/summary?area=Dubai%20Marina
```

#### Example Response (`200 OK`):
```json
{
  "success": true,
  "filters": {
    "area": "Dubai Marina",
    "property_type": null,
    "start_date": null,
    "end_date": null
  },
  "kpis": {
    "transaction_count": 1783,
    "total_transaction_value": 5166084643.08,
    "median_transaction_value": 1950000.0,
    "distinct_areas": 1,
    "currency": "AED"
  },
  "total_transactions": 1783,
  "total_value_aed": 5166084643.08,
  "median_value_aed": 1950000.0,
  "average_value_aed": 2897411.47,
  "distinct_areas": 1,
  "distinct_property_types": 3,
  "monthly_activity": [...],
  "property_type_breakdown": [...],
  "top_areas": [...]
}
```

---

## 4. Metadata API

### `GET /api/metadata` (and `GET /api/v1/metadata`)
Extracts available distinct area names and property classifications for search autocompletion.
