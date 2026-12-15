# DubaiEstate AI 360 — Week 3 Integration Plan (Day 15)

**Domain:** Full Stack  
**Author:** Aditya Arora  
**Branch:** `feature/week3-fullstack-task-adityaarora`  
**Milestone:** Week 3, Day 1 (Day 15) — Review Week 2 App & Agree API Contracts  
**Base Reference:** Week 2 (`feature/week2-fullstack-task-aditya-arora`)

---

## 1. Executive Summary

This document fulfills the **Week 3 Day 15** Full Stack deliverable (`integration_plan.md`). It records the verification of the Week 2 Full Stack application (FastAPI backend + React 18 Vite frontend), establishes shared data-integrity and unit conventions across domains, and defines the exact API contracts required for **Days 16–20** (Market Explorer, Area Comparison, Price Estimate, Grounded AI Assistant Panel, and End-to-End Integration Testing).

---

## 2. Week 2 Application Review & Verification Results

### 2.1 Automated Backend & Build Verification
Executed against the local codebase on `feature/week3-fullstack-task-adityaarora`:

| Check | Command | Observed Result |
|---|---|---|
| Backend Test Suite | `python -m pytest Full-Stack/backend/tests -v` | **49 / 49 PASSED** in 10.27s |
| Frontend Production Build | `Set-Location Full-Stack/frontend; npm run build` | **PASSED** (`dist/` built in 1.17s) |
| Dataset & Endpoint Smoke Check | FastAPI `TestClient` against `DataSets/` | **134,185** records loaded (`Sales`: 134,185; coverage `2026-01-01` to `2026-10-29`) |

### 2.2 Functional Review of Week 2 Features
- **Filters (`GET /api/transactions` & `GET /api/summary`):** Verified identical query semantics (`area`, `property_type`, `start_date`, `end_date`) across both endpoints. Filtering for `Dubai Marina` consistently returns `1,783` transactions, cumulative value `AED 5,166,084,643.08`, and median `AED 1,950,000.00`.
- **Pagination:** Verified 1-based deterministic pagination (`page >= 1`, `1 <= page_size <= 100`), boundary disabling in `PaginationControls.jsx`, automatic reset to `page=1` on filter updates, and HTTP `422` enforcement for invalid bounds or malformed dates.
- **KPI Cards & UI States:** Verified concurrent fetching with `requestIdRef` race-condition protection and all 4 UI states (Loading, Live Data, Empty State, Error with Retry).
- **UI/UX Enhancements Initiated on Day 15:**
  - Elevated the visual design system (luxury-fintech Light/Dark theme support, `Plus Jakarta Sans` + `JetBrains Mono` typography, tabular figures, crisp SVG iconography, interactive monthly count/value chart toggle, SVG donut chart, clickable Top Communities rows, and a 22-field Transaction Inspection Drawer).
  - Updated footer/header branch & milestone metadata to reflect Week 3 Day 15 (`feature/week3-fullstack-task-adityaarora`).

### 2.3 Identified Week 2 → Week 3 Alignment Gaps
1. **Explicit Sale Filter Guard:** While all `134,185` rows in the current 2026 CSVs have `GROUP_EN == "Sales"`, Week 3 endpoints should explicitly filter `GROUP_EN == "Sales"` by default (matching Data Science, Python, and GenAI) so synthetic or future datasets with `Mortgages` or `Gifts` never leak into sales KPIs.
2. **Verified Area Unit Standardization:** Week 2 displays `procedure_area` with `actual_area` fallback in the table. Per `Data-Analytics/kpi_dictionary.md` and `Genai/retrieval.py`, `ACTUAL_AREA` is non-null across all 134,185 records (whereas 2 records lack `PROCEDURE_AREA`). Week 3 price-per-m² calculations (`TRANS_VALUE / ACTUAL_AREA`) will standardize on `ACTUAL_AREA` in square meters (`m²`) where `ACTUAL_AREA > 0`.
3. **Sparse Segment & Partial Month Labelling:** Monthly trends must note that `2026-10` is a partial month (`2026-10-01` to `2026-10-29`), and area comparisons with `count < 30` must be flagged as sparse/low-sample (`is_sparse: true`).
4. **Non-Advisory Disclaimer:** Every market explorer, price estimate, and AI assistant view must display the non-advisory notice: *"Historical Dubai Land Department transactions only — not live listings or guaranteed investment returns."*

---

## 3. Shared Data & Integrity Contract

- **Source Files (Read-Only):** `DataSets/dubai_transactions_2026_part_1.csv` (127,000 rows) + `DataSets/dubai_transactions_2026_part_2.csv` (7,185 rows) = **134,185 records**.
- **Date Coverage:** `2026-01-01` through `2026-10-29`.
- **Currency:** UAE Dirhams (`AED`).
- **Area Unit:** Square meters (`m²`), using `ACTUAL_AREA` as the primary verified denominator.
- **Eligibility Rule:** `GROUP_EN == "Sales"`, valid `INSTANCE_DATE`, `TRANS_VALUE > 0` for monetary aggregations, and `ACTUAL_AREA > 0` for price-per-m² calculations.
- **Mock Labelling Policy:** Whenever an upstream domain module (`AI-ML`, `Genai`, or `Agent AI`) is not yet wired in the backend runtime, Full Stack endpoints/services must return a clearly labelled mock payload with `"is_mock": true` and deterministic schema parity.

---

## 4. Agreed Week 3 API Contracts (Days 16–20)

### 4.1 Day 16 — Market Explorer (`GET /api/transactions`, `GET /api/summary`, `GET /api/metadata`)
Builds directly on the Week 2 endpoints while adding Week 3 explorer parameters.

**Query Parameters (`GET /api/transactions`):**
| Parameter | Type | Default | Validation / Behaviour |
|---|---|---|---|
| `page` | `int` | `1` | `>= 1` (HTTP 422 otherwise) |
| `page_size` | `int` | `20` | `1 <= page_size <= 100` (HTTP 422 otherwise) |
| `area` | `string \| null` | `null` | Case-insensitive match against `AREA_EN` |
| `property_type` | `string \| null` | `null` | Matches `PROP_TYPE_EN` or `PROP_SB_TYPE_EN` |
| `is_offplan` | `string \| null` | `null` | Optional Week 3 filter (`Off-Plan` \| `Ready`) |
| `start_date` | `string \| null` | `null` | `YYYY-MM-DD` (HTTP 422 if malformed or `> end_date`) |
| `end_date` | `string \| null` | `null` | `YYYY-MM-DD` |
| `min_value` / `max_value` | `float \| null` | `null` | `>= 0` in AED |
| `sales_only` | `bool` | `true` | Enforces `GROUP_EN == "Sales"` |

---

### 4.2 Day 17 — Area Comparison Contract (`GET /api/areas/compare`)
Coordinates with **Python (`aggregate_service.py`)** and **Data Science (`area_summary.csv`)**.

**Request:**
```http
GET /api/areas/compare?areas=DUBAI%20MARINA,BUSINESS%20BAY&property_type=Unit&start_date=2026-01-01&end_date=2026-10-29
```

**Response (`200 OK`):**
```json
{
  "success": true,
  "filters": {
    "areas": ["DUBAI MARINA", "BUSINESS BAY"],
    "property_type": "Unit",
    "start_date": "2026-01-01",
    "end_date": "2026-10-29",
    "sales_only": true
  },
  "unit": "AED",
  "area_unit": "m²",
  "min_sample_threshold": 30,
  "items": [
    {
      "area": "DUBAI MARINA",
      "transaction_count": 1783,
      "total_value_aed": 5166084643.08,
      "median_value_aed": 1950000.0,
      "median_price_per_sqm": 22450.75,
      "is_sparse": false,
      "date_coverage": "2026-01-01 to 2026-10-29"
    }
  ],
  "missing_areas": []
}
```
- **Validation:** Returns HTTP `422` if `areas` is empty or exceeds max comparison limit (e.g. `> 5` areas).

---

### 4.3 Day 18 — Price Estimate Contract (`POST /api/estimate`)
Coordinates with **AI/ML (`prediction_service.py`, `contract.md`)**. Supports clearly labelled mock/baseline estimation if the fitted model artifact is not mounted.

**Request (`POST /api/estimate`):**
```json
{
  "area": "DUBAI MARINA",
  "property_type": "Unit",
  "property_subtype": "Flat",
  "actual_area_sqm": 110.5,
  "rooms": "2 B/R",
  "is_offplan": "Ready"
}
```

**Response (`200 OK`):**
```json
{
  "success": true,
  "estimated_value_aed": 2480000.0,
  "estimated_price_per_sqm": 22443.44,
  "currency": "AED",
  "area_unit": "m²",
  "model_version": "week3-baseline-mock-v0.1",
  "is_mock": true,
  "comparable_sample_count": 124,
  "warnings": [
    "Historical transaction estimate only; not a certified valuation or guaranteed return."
  ],
  "limitation": "Derived from historical 2026 DLD sales records; excludes live listing premiums and future market conditions."
}
```
- **Error Handling:**
  - `422 Unprocessable Entity`: Invalid `actual_area_sqm <= 0`, out-of-range dimensions, or unsupported `property_type` / unknown `area`.
  - `503 Service Unavailable`: Returned when AI/ML inference is explicitly required (`allow_mock=false`) and the model artifact is unavailable.

---

### 4.4 Day 19 — Assistant Panel Contract (`POST /api/assistant/query`)
Coordinates with **GenAI (`response_schema.md`)** and **Agentic AI (`demo.py` JSON contract)**.

**Request (`POST /api/assistant/query`):**
```json
{
  "question": "What is the median sale value of flats in Dubai Marina?",
  "context_filters": {
    "area": null,
    "property_type": null,
    "start_date": null,
    "end_date": null
  }
}
```

**Response (`200 OK`):**
```json
{
  "success": true,
  "status": "answered",
  "route": "median_value",
  "answer": "Based on 2026 verified DLD sales records, the median transaction value for Flats in DUBAI MARINA is AED 1,950,000.00 across 1,540 transactions (2026-01-01 to 2026-10-29).",
  "filters_applied": {
    "area": "DUBAI MARINA",
    "property_type": "Unit",
    "property_subtype": "Flat",
    "sales_only": true
  },
  "evidence": {
    "sample_size": 1540,
    "date_coverage": "2026-01-01 to 2026-10-29",
    "unit": "AED",
    "area_unit": "m²",
    "is_sparse": false,
    "metrics": {
      "median_value_aed": 1950000.0
    }
  },
  "limitations": [
    "October 2026 is a partial month (through 2026-10-29).",
    "Historical transactions only; not investment advice or future price forecasts."
  ],
  "is_mock": false
}
```
- **Allowed `status` Values:**
  - `"answered"` — Grounded numerical response backed by `evidence`.
  - `"refused"` — Unsupported request (e.g., rental yield, future price prediction, buy/sell advice, prompt injection).
  - `"clarification_needed"` — Ambiguous area or period requiring user selection.
  - `"unavailable"` — Downstream GenAI/Agent service unreachable; UI displays graceful fallback notice.

---

## 5. Week 3 Execution Roadmap (Days 15–21)

| Day | Milestone | Target Deliverables |
|---|---|---|
| **Day 15 (Completed)** | Review Week 2 app, verify tests/build, agree contracts & upgrade UI foundation | `Full-Stack/week03/integration_plan.md`, elevated React UI |
| **Day 16** | Market Explorer enhancements (`is_offplan` filter, `sales_only` enforcement, loading/empty states) | Explorer UI + API updates |
| **Day 17** | Area Comparison view (`/api/areas/compare` + multi-area comparison UI with verified m² units) | Comparison UI + API |
| **Day 18** | Price Estimate integration (`/api/estimate` + validated form + model version & limitation display) | Estimate UI + API |
| **Day 19** | Grounded AI Assistant Panel (`/api/assistant/query` + evidence/filters/refusal UI) | Assistant UI + API |
| **Day 20** | End-to-end integration tests & error/unavailable state verification | Automated API tests + screenshots |
| **Day 21** | Final documentation, clean-checkout run verification, and PR preparation | `Full-Stack/README.md`, PR |
