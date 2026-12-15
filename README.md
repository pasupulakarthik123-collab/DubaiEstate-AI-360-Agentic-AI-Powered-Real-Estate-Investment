# DubaiEstate-AI-360-Agentic-AI-Powered-Real-Estate-Investment
Agentic AI-powered real estate intelligence platform for property investment analysis, brokerage automation, lead intelligence, property management, forecasting and decision support.

# DubaiEstate AI 360° — Day 1

## Overview

Day 1 focused on understanding the Dubai real estate transaction datasets, defining the prediction target, identifying potential comparable sales, and selecting suitable features for future analysis.

## Dataset Inspection

* Inspected two datasets containing **127,000** and **7,185** records.
* Checked column names, data types, missing values, and duplicate records.
* Verified that `TRANS_VALUE` contains no missing, zero, or negative values in either dataset.

## Target Variable

* **Target:** `TRANS_VALUE`
* This variable represents the transaction value to be predicted.

## Feature Selection

Selected 10 provisional predictors:
`AREA_EN`, `PROP_TYPE_EN`, `PROP_SB_TYPE_EN`, `ACTUAL_AREA`, `ROOMS_EN`, `PARKING`, `IS_OFFPLAN_EN`, `IS_FREE_HOLD_EN`, `USAGE_EN`, and `PROJECT_EN`.

Excluded identifiers and initially unsuitable columns, including `TRANSACTION_NUMBER`, `GROUP_EN`, `TOTAL_BUYER`, `TOTAL_SELLER`, and `MASTER_PROJECT_EN`. `INSTANCE_DATE` is reserved for chronological splitting in a later stage.

## Comparable-Sales Audit

* Dataset 1 contains **120,553 candidate records (94.92%)** with procedure labels `Sale` or `Sell - Pre registration`.
* Dataset 2 contains no records with these exact labels.
* Other transaction procedures require further review before confirming comparable-sales eligibility.

## Outcome

Completed initial dataset validation, target definition, provisional feature selection, and comparable-sales auditing. No original records were deleted or modified.

**Note:** Comparable-sales eligibility and final feature suitability remain provisional pending further validation.

---

# Full Stack Application & Intelligence Platform (Week 2 Complete)

## Overview
The Full Stack domain provides the production REST API and interactive analytics dashboard for **DubaiEstate AI 360**.

### Key Deliverables (Week 2 — Days 1 to 7 Complete):
- **Backend (FastAPI):** Modular layered architecture (`api`, `schemas`, `services`, `utils`) caching 134,185 verified transactions from `DataSets/dubai_transactions_2026_part_1.csv` and `DataSets/dubai_transactions_2026_part_2.csv`.
- **API Endpoints:** `/health`, `GET /api/transactions` (paginated with strict 422 validation & multi-field filters), `GET /api/summary` (KPI aggregations), and `GET /api/metadata`.
- **Frontend (React 18 + Vite):** Executive Dashboard and Transaction Explorer with synchronized Summary KPI cards, Area & Property Type dropdown filters, deterministic pagination, race-condition safety, and 4 UI states (loading, live data, empty, error).
- **Automated Tests:** **49/49 passing Pytest tests** verifying architecture, health, production queries, independent Pandas KPI alignment, and fixture-based API scenarios.
- **Genuine Screenshots:** 8 verified implementation screenshots in `docs/screenshots/` and `Full-Stack/evidence/screenshots/`.

## Quickstart Instructions

### 1. Backend Startup
```powershell
# Navigate to backend
Set-Location Full-Stack/backend

# Install dependencies
pip install -r requirements.txt

# Start FastAPI server
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
- API Documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- Health Check: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

### 2. Frontend Startup
```powershell
# Navigate to frontend
Set-Location Full-Stack/frontend

# Install dependencies & run development server
npm install
npm run dev -- --port 5173
```
- Web Application: [http://localhost:5173](http://localhost:5173)

### 3. Automated Test Execution
```powershell
python -m pytest Full-Stack/backend/tests -v
```

See [docs/WEEK_2_COMPLETION_REPORT.md](docs/WEEK_2_COMPLETION_REPORT.md) and [Full-Stack/README.md](Full-Stack/README.md) for complete technical documentation.

