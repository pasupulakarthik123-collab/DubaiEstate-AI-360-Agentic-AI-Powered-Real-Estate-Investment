# DubaiEstate AI 360 — Full Stack Domain

## 1. Project Overview
**DubaiEstate AI 360** is an Agentic AI-powered real estate investment, brokerage, property management, and market intelligence platform. Designed for the dynamic Dubai real estate ecosystem, the platform ingests, processes, and analyzes verified Dubai Land Department transaction records (134,185 verified transactions from 2026) to deliver real-time market KPIs, predictive valuation comparables, investment opportunity scoring, and executive reporting.

## 2. Full Stack Domain Overview
The **Full Stack** domain provides the operational client-server foundation for DubaiEstate AI 360:
- **Backend (FastAPI):** High-throughput, asynchronous RESTful API implementing clean architectural layer separation (`api`, `schemas`, `services`, `utils`), deterministic pagination, strict HTTP 422 input validation, real-time KPI aggregations, and CORS security.
- **Frontend (React 18 + Vite):** Modern responsive web application featuring an Executive Dashboard and a Transaction Explorer with synchronized Summary KPI cards, area and property-type dropdown filters, deterministic pagination, race-condition safety, and four distinct UI states (loading, live data, empty state, and error handling).

## 3. Technology Stack
- **Backend:**
  - Python 3.12+ / 3.10+
  - FastAPI 0.115+ (ASGI Web Framework)
  - Pydantic v2 (Schema validation & serialization)
  - Uvicorn 0.35+ (High-performance ASGI server)
  - Pandas 2.2+ & NumPy 2.2+ (Vectorized dataset processing)
  - Pytest 9.1+ & FastAPI TestClient (Automated test suites)
  - python-dotenv (Environment configuration)
- **Frontend:**
  - React 18.3.1 (Component architecture)
  - Vite 5.4.2 (Next-generation frontend tooling and bundler)
  - Pure CSS3 (Custom design system, CSS grid, flexbox, zero bloated CSS dependencies)
- **Dataset Storage:**
  - Shared read-only CSV datasets in `DataSets/`

## 4. Repository Structure
```text
DubaiEstate-AI-360-Agentic-AI-Powered-Real-Estate-Investment/
├── DataSets/
│   ├── README.md                              # Dataset schema & integrity instructions
│   ├── dubai_transactions_2026_part_1.csv     # 127,000 transaction records
│   └── dubai_transactions_2026_part_2.csv     # 7,185 transaction records
├── Full-Stack/
│   ├── README.md                              # This Full Stack documentation
│   ├── progress/
│   │   └── fullstack-aditya-arora.md          # Week 2 implementation progress report
│   ├── evidence/
│   │   └── screenshots/                       # Week 2 genuine execution screenshots
│   ├── backend/
│   │   ├── .env.example                       # Backend environment template
│   │   ├── requirements.txt                   # Backend Python dependencies
│   │   ├── app/
│   │   │   ├── main.py                        # FastAPI entry point & lifespan cache warming
│   │   │   ├── config.py                      # Centralized environment settings
│   │   │   ├── api/
│   │   │   │   ├── router.py                  # API route aggregator (/api, /api/v1)
│   │   │   │   └── routes/
│   │   │   │       ├── health.py              # Health check endpoint controller
│   │   │   │       ├── transactions.py        # Transaction listing & metadata controller
│   │   │   │       └── summary.py             # Summary KPI analytics controller
│   │   │   ├── schemas/
│   │   │   │   ├── common.py                  # Root & Health schemas
│   │   │   │   ├── transaction.py             # Transaction & Pagination schemas
│   │   │   │   └── summary.py                 # Summary & KPI schemas
│   │   │   ├── services/
│   │   │   │   ├── transaction_service.py     # Pagination & filtering business logic
│   │   │   │   └── summary_service.py         # KPI calculation & aggregation logic
│   │   │   └── utils/
│   │   │       ├── data_loader.py             # Singleton in-memory dataset loader
│   │   │       └── logger.py                  # Centralized structured logger
│   │   └── tests/
│   │       ├── test_api_integration.py        # Fixture-based integration test suite (21 tests)
│   │       ├── test_architecture.py           # Layer separation & router tests (5 tests)
│   │       ├── test_health.py                 # Health endpoint tests (4 tests)
│   │       ├── test_transactions.py           # Production transaction listing tests (11 tests)
│   │       └── test_summary.py                # Production KPI calculation tests (8 tests)
│   └── frontend/
│       ├── .env.example                       # Frontend environment template
│       ├── package.json                       # Node dependencies & npm scripts
│       ├── vite.config.js                     # Vite build configuration
│       ├── index.html                         # SPA entry HTML
│       └── src/
│           ├── App.jsx                        # Root component with tab navigation & health ping
│           ├── main.jsx                       # React DOM root mount
│           ├── services/
│           │   └── api.js                     # Centralized API HTTP client
│           └── components/
│               ├── common/                    # StatusBadge, Card reusable components
│               ├── layout/                    # Header, Footer, MainLayout
│               ├── Dashboard/                 # Executive Dashboard & analytics charts
│               └── Transactions/              # Transaction Table, KPI Cards, Filters, Pagination
└── docs/
    └── screenshots/                           # 8 genuine verified screenshots
```

## 5. Prerequisites
- **Python:** 3.10+ (Developed and validated on Python 3.12.4)
- **Node.js:** 18+ (Validated on Node.js 24.13.1 / npm 11.8.0)
- **PowerShell:** Windows PowerShell 5.1+ or PowerShell Core 7+
- **Browser:** Google Chrome or Microsoft Edge (modern Chromium-based browser)

## 6. Backend Installation Instructions
```powershell
# 1. Open PowerShell and navigate to the backend directory
Set-Location Full-Stack/backend

# 2. (Optional) Create and activate a Python virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Install required Python packages
pip install -r requirements.txt
```

## 7. Frontend Installation Instructions
```powershell
# 1. Open a new PowerShell terminal and navigate to frontend directory
Set-Location Full-Stack/frontend

# 2. Install Node.js package dependencies
npm install
```

## 8. Environment Variable Configuration
### Backend Configuration (`Full-Stack/backend/.env`)
Copy `.env.example` to `.env`:
```powershell
Copy-Item .env.example .env
```
Default parameters:
```env
APP_ENV=development
BACKEND_HOST=127.0.0.1
BACKEND_PORT=8000
API_V1_PREFIX=/api/v1
FRONTEND_ORIGIN=http://localhost:5173,http://127.0.0.1:5173
DATASET_DIR=../../DataSets
```

### Frontend Configuration (`Full-Stack/frontend/.env`)
Copy `.env.example` to `.env`:
```powershell
Copy-Item .env.example .env
```
Default parameters:
```env
VITE_API_BASE_URL=http://127.0.0.1:8000
VITE_APP_TITLE=DubaiEstate AI 360
```
*Note: Real `.env` files are strictly excluded from Git tracking via `.gitignore`.*

## 9. Backend Startup Command
```powershell
Set-Location Full-Stack/backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
- Server URL: `http://127.0.0.1:8000`
- Interactive OpenAPI Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc UI: `http://127.0.0.1:8000/redoc`

## 10. Frontend Startup Command
```powershell
Set-Location Full-Stack/frontend
npm run dev -- --port 5173
```
- Application Web Dashboard: `http://localhost:5173`

## 11. API Endpoint Documentation

| Method | Endpoint | Description | Query Parameters |
|---|---|---|---|
| `GET` | `/health` | System diagnostics & cache status | None |
| `GET` | `/api/health` | API router health alias | None |
| `GET` | `/api/transactions` | Deterministic paginated transactions | `page`, `page_size`, `area`, `property_type`, `start_date`, `end_date`, `min_value`, `max_value` |
| `GET` | `/api/summary` | Filtered KPI platform metrics | `area`, `property_type`, `start_date`, `end_date` |
| `GET` | `/api/metadata` | Distinct community & property type lists | None |
| `GET` | `/docs` | Interactive Swagger documentation | None |

## 12. Example API Requests and Responses

### Example 1: Paginated Transactions Listing
**Request:**
```http
GET /api/transactions?page=1&page_size=2&area=Dubai%20Marina HTTP/1.1
Host: 127.0.0.1:8000
Accept: application/json
```
**Response (HTTP 200 OK):**
```json
{
  "success": true,
  "total": 1783,
  "page": 1,
  "page_size": 2,
  "total_pages": 892,
  "items": [
    {
      "transaction_number": "102-10073-2026",
      "instance_date": "2026-01-29 11:29:27",
      "group_en": "Sales",
      "procedure_en": "Sell - Pre registration",
      "is_offplan_en": "Off-Plan",
      "is_free_hold_en": "Free Hold",
      "usage_en": "Residential",
      "area_en": "DUBAI MARINA",
      "prop_type_en": "Unit",
      "prop_sb_type_en": "Flat",
      "trans_value": 3750000.0,
      "procedure_area": 152.99,
      "actual_area": 152.99,
      "rooms_en": "2 B/R",
      "parking": 1.0,
      "nearest_metro_en": "Marina Towers",
      "nearest_mall_en": "Marina Mall",
      "nearest_landmark_en": "Burj Al Arab",
      "total_buyer": 0.0,
      "total_seller": 0.0,
      "master_project_en": null,
      "project_en": "Aba Lux Living"
    }
  ]
}
```

### Example 2: Synchronized Summary KPIs
**Request:**
```http
GET /api/summary?area=Dubai%20Marina HTTP/1.1
Host: 127.0.0.1:8000
Accept: application/json
```
**Response (HTTP 200 OK):**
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
  }
}
```

### Example 3: Input Validation Failure (HTTP 422)
**Request:**
```http
GET /api/transactions?page_size=500 HTTP/1.1
Host: 127.0.0.1:8000
```
**Response (HTTP 422 Unprocessable Entity):**
```json
{
  "detail": [
    {
      "type": "less_than_equal",
      "loc": ["query", "page_size"],
      "msg": "Input should be less than or equal to 100",
      "input": "500",
      "ctx": {"le": 100}
    }
  ]
}
```

## 13. Pagination Explanation
- Pagination is **1-based** (`page >= 1`).
- `page_size` allows integers between `1` and `100` (default `20`). Requesting `page_size > 100` returns HTTP 422 to protect memory.
- The API returns deterministic slice bounds:
  - `total`: Total matching records.
  - `total_pages`: `ceil(total / page_size)`.
  - `items`: Sliced array for the current page (`(page - 1) * page_size` to `page * page_size`).
- In the frontend `PaginationControls`, First/Previous buttons disable when `page <= 1`, and Next/Last buttons disable when `page >= total_pages` or when total is 0.

## 14. Area and Property Type Filtering Explanation
- **Consistency Guarantee:** Both `GET /api/transactions` and `GET /api/summary` use identical filter parameter names:
  - `area`: Case-insensitive substring match against `AREA_EN`.
  - `property_type`: Matches `PROP_TYPE_EN` or `PROP_SB_TYPE_EN`.
  - `start_date` / `end_date`: Chronological bounds against `INSTANCE_DATE` (`YYYY-MM-DD`).
- **Synchronized React State:**
  - Selecting an Area or Property Type dropdown immediately resets the page to `1` and dispatches concurrent requests to both endpoints.
  - Request sequence tracking (`requestIdRef`) prevents out-of-order stale responses from overwriting active state.
  - Clicking "Reset Filters" restores the entire 134,185 record dataset and updates the summary KPI cards.

## 15. KPI Definitions
All KPI definitions are calculated strictly on the backend as the single source of truth:
1. **Transaction Count (`transaction_count`):** Total count of eligible records matching the active filter criteria.
2. **Total Transaction Value (`total_transaction_value`):** Cumulative sum of valid positive transaction values (`TRANS_VALUE > 0`) in UAE Dirhams (AED). Missing/null values are excluded without corrupting the sum.
3. **Median Transaction Value (`median_transaction_value`):** Robust midpoint benchmark of positive consideration values in AED.
4. **Distinct Areas (`distinct_areas`):** Count of unique valid non-null registered communities (`AREA_EN`) in the filtered subset.
5. **Currency Unit:** Fixed at `"AED"` (UAE Dirhams).

## 16. Testing Instructions
The test suite consists of **49 automated tests** executed using PyTest and FastAPI TestClient:
```powershell
# From the repository root
python -m pytest Full-Stack/backend/tests -v
```
**Test Results:**
- `tests/test_api_integration.py` (21 tests): Synthetic fixture testing covering all 12 transaction scenarios, summary KPIs, input validation (HTTP 422), and metadata endpoints.
- `tests/test_architecture.py` (5 tests): Verifies router registration, service encapsulation, schema validation, and singleton patterns.
- `tests/test_health.py` (4 tests): Health endpoints and diagnostics.
- `tests/test_transactions.py` (11 tests): Production dataset transactions listing, deterministic pagination, and bounds.
- `tests/test_summary.py` (8 tests): Production dataset summary KPIs with independent Pandas calculation assertions.
- **Status:** **49 / 49 PASSED (100% Pass Rate in ~3.6s)**

## 17. Screenshot References
All genuine screenshots captured from the live running application are available in `docs/screenshots/` and `Full-Stack/evidence/screenshots/`:
- `01_main_dashboard.png`: Executive Dashboard with platform KPIs, monthly volume chart, and community leaderboard.
- `02_transaction_explorer_default.png`: Default Transaction Explorer with 4 synchronized Summary KPI cards and transaction table.
- `03_area_filter_applied.png`: Live synchronized filtering for `DUBAI MARINA` (1,783 transactions, AED 5.17B value).
- `04_filtered_pagination.png`: Pagination navigation (Page 2) with active filters.
- `05_property_type_filter_applied.png`: Property Type filter applied (`Building`).
- `06_empty_results_state.png`: Empty-state card with guidance when filters return 0 records.
- `07_fastapi_docs_swagger.png`: Interactive Swagger UI (`/docs`).
- `08_automated_test_results.png`: Terminal output verifying 49 passing automated tests.

## 18. Known Limitations
1. **In-Memory Caching:** The 134,185 records are cached in a Pandas DataFrame in backend memory. While fast for read-only analytics, a production deployment with multi-year datasets should migrate to a dedicated relational database (e.g. PostgreSQL with TimescaleDB / PostGIS).
2. **Read-Only Scope:** The API currently provides read-only inspection and analytics; transaction creation/mutation endpoints are not part of the Week 2 specification.
3. **No Direct CSV Export:** Frontend export to CSV/Excel is planned for a subsequent milestone.

## 19. Dataset Handling Notes
- **Source Files:** `DataSets/dubai_transactions_2026_part_1.csv` and `DataSets/dubai_transactions_2026_part_2.csv`.
- **Integrity Rule:** Original CSV files are read-only and preserved with unchanged SHA-256 hashes.
- **Missing Value Handling:** Missing or NaN values in `TRANS_VALUE` or `AREA_EN` are handled safely in `transaction_service.py` and `summary_service.py`, excluding invalid records from arithmetic calculations without crashing the application.
