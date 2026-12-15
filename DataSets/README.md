# Dubai Real Estate Transactions Dataset (2026)

## Overview
This directory contains official Dubai real estate transaction datasets representing real property sales, mortgages, gifts, and related registrations across the Emirate of Dubai for 2026.

## Dataset Files
1. **`dubai_transactions_2026_part_1.csv`**
   - Size: ~24.1 MB
   - Records: 127,000 transactions
   - Focus: Initial tranche of registered 2026 transactions.
2. **`dubai_transactions_2026_part_2.csv`**
   - Size: ~1.35 MB
   - Records: 7,185 transactions
   - Focus: Subsequent tranche of 2026 transactions.

Total verified records across both files: **134,185 records**.

## Data Schema & Column Definitions

| Column | Type | Description | Sample Values |
|---|---|---|---|
| `TRANSACTION_NUMBER` | String | Unique transaction registration identifier | `102-1-2026`, `102-10073-2026` |
| `INSTANCE_DATE` | Timestamp | Date and time of transaction record (YYYY-MM-DD HH:MM:SS) | `2026-01-01 16:21:33` |
| `GROUP_EN` | String | High-level transaction group | `Sales`, `Mortgages`, `Gifts` |
| `PROCEDURE_EN` | String | Specific administrative procedure | `Sell - Pre registration`, `Sell` |
| `IS_OFFPLAN_EN` | String | Development stage | `Off-Plan`, `Ready` |
| `IS_FREE_HOLD_EN` | String | Foreign ownership eligibility | `Free Hold`, `Non Free Hold` |
| `USAGE_EN` | String | Property usage categorization | `Residential`, `Commercial`, `Industrial` |
| `AREA_EN` | String | Registered community / area name | `DUBAI MARINA`, `BUSINESS BAY`, `PALM JUMEIRAH` |
| `PROP_TYPE_EN` | String | Primary classification | `Unit`, `Building`, `Land` |
| `PROP_SB_TYPE_EN` | String | Sub-classification | `Flat`, `Villa`, `Office`, `Commercial` |
| `TRANS_VALUE` | Float | Transaction consideration in UAE Dirhams (AED) | `1099573.0`, `3750000.0` |
| `PROCEDURE_AREA` | Float | Registered procedure area in square meters (m²) | `72.41`, `152.99` |
| `ACTUAL_AREA` | Float | Physical floor / plot area in square meters (m²) | `72.41`, `152.99` |
| `ROOMS_EN` | String | Room configuration | `1 B/R`, `2 B/R`, `Studio`, `5 B/R` |
| `PARKING` | Float | Allocated vehicle parking spaces | `1.0`, `2.0` |
| `NEAREST_METRO_EN` | String | Closest Dubai Metro station | `ENERGY Metro Station`, `Marina Towers` |
| `NEAREST_MALL_EN` | String | Nearest shopping destination | `Ibn-e-Battuta Mall`, `Marina Mall` |
| `NEAREST_LANDMARK_EN` | String | Nearest landmark reference | `Expo 2020 Site`, `Burj Al Arab` |
| `TOTAL_BUYER` | Float | Count of registered purchasing entities | `1.0`, `2.0` |
| `TOTAL_SELLER` | Float | Count of registered selling entities | `1.0`, `2.0` |
| `MASTER_PROJECT_EN` | String | Master community development name | `Downtown Dubai`, `Palm Jumeirah` |
| `PROJECT_EN` | String | Specific building or development title | `PIER 8`, `Hills View at Wasl Gate` |

## Integrity Guidelines
- **Strict Immutability:** Original CSV files in this directory are read-only and must never be modified, re-saved, or overwritten.
- **Null & Missing Value Handling:** Null or NaN values in `TRANS_VALUE` or `AREA_EN` are handled gracefully in application services and excluded from positive monetary summations and medians without corrupting underlying counts.
