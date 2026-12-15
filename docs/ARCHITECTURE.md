# DubaiEstate AI 360 — Architecture Specification (Week 1)

## 1. System Overview

**DubaiEstate AI 360** is an Agentic AI-powered real estate investment, brokerage, and property management intelligence platform for the Dubai real estate market. The Full Stack domain provides:
- High-performance, asynchronous REST APIs built with **Python 3.12** and **FastAPI**.
- Fast dataset ingestion, caching, and querying of 134,185 official Dubai Land Department transaction records.
- Modern, responsive analytical client applications built with **React 18** and **Vite 5**.
- Modular service-oriented design ready for Week 2 extensions (dynamic aggregations, advanced search, agentic interfaces).

---

## 2. Architecture Diagram

```mermaid
flowchart TD
    subgraph Client["Frontend Client (React + Vite)"]
        UI["UI Layer (DashboardView & TransactionsView)"]
        Components["Modular Components (KPI Cards, Charts, Tables, Filters)"]
        APIService["Frontend API Service (src/services/api.js)"]
        UI --> Components
        Components --> APIService
    end

    subgraph Server["Backend Server (FastAPI + Uvicorn)"]
        CORS["CORS Middleware (Port 5173 / Port 8000)"]
        Router["API Routers (/health, /api/v1/..., /api/...)"]
        Endpoints["Endpoint Controllers (health.py, transactions.py)"]
        Service["TransactionService (transaction_service.py)"]
        Loader["DataLoader Singleton (data_loader.py)"]

        CORS --> Router
        Router --> Endpoints
        Endpoints --> Service
        Service --> Loader
    end

    subgraph Data["Read-Only Shared Datasets"]
        CSV1["DataSets/dubai_transactions_2026_part_1.csv (127,000 records)"]
        CSV2["DataSets/dubai_transactions_2026_part_2.csv (7,185 records)"]
        Loader --> CSV1
        Loader --> CSV2
    end

    APIService -->|HTTP REST JSON| CORS
```

---

## 3. Backend Architecture (`Full-Stack/backend/`)

The backend follows clean architecture principles with distinct boundaries:

| Layer | Path | Responsibility |
| :--- | :--- | :--- |
| **Configuration** | `app/config.py` | Centralized settings, environment variables with non-secret fallbacks. |
| **Data Loader** | `app/utils/data_loader.py` | Singleton caching, dataset discovery, sanitization, and type-safe transformations. |
| **Service Layer** | `app/services/transaction_service.py` | Pure business logic: date validation, multi-field filtering, deterministic pagination, KPI math. |
| **Schemas** | `app/schemas/` | Pydantic v2 validation models (`TransactionItem`, `TransactionListResponse`, `HealthResponse`, `TransactionSummaryResponse`). |
| **Endpoints** | `app/api/v1/endpoints/` | HTTP controllers handling request parameters, query validation, and status codes. |
| **Routers** | `app/api/router.py` | Versioned route mounting (`/api/v1`) and legacy/direct compatibility aliases (`/api`). |
| **Application** | `app/main.py` | Lifespan initialization, CORS policy, root routes, and Swagger OpenAPI documentation. |
| **Test Suite** | `tests/` | Pytest + FastAPI `TestClient` covering unit, validation, and integration tests. |

---

## 4. Frontend Architecture (`Full-Stack/frontend/`)

The frontend is constructed using component-driven development in React 18:

| Layer | Path | Responsibility |
| :--- | :--- | :--- |
| **API Client** | `src/services/api.js` | Centralized Fetch wrapper with query parameter serialization and error extraction. |
| **Layout** | `src/components/layout/` | Application header with branding, live backend health badge, navigation tabs, and footer. |
| **Dashboard** | `src/components/Dashboard/` | KPI metric cards, monthly bar chart, property distribution, and top communities leaderboard. |
| **Transactions** | `src/components/Transactions/` | Search and filter controls, responsive table, pagination bar, and 4 explicit UI states. |
| **Common** | `src/components/common/` | Reusable cards, status badges, typography tokens, and design variables. |

---

## 5. Non-Negotiable Data Safety Boundaries

1. **Read-Only Datasets:** The backend never writes to, modifies, or deletes the original CSV files in `DataSets/`.
2. **Secrets Protection:** No credentials or API keys exist in git. Safe templates (`.env.example`) provide clear non-secret defaults.
3. **Domain Isolation:** All Full Stack code resides cleanly inside `Full-Stack/` and `docs/`, with zero modifications to peer domain directories (`AI-ML/`, `Data-Science/`, etc.).
