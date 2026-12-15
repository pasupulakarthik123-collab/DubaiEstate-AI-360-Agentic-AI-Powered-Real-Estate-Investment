# DubaiEstate AI 360 — Dataset Analysis & Integration Notes

## 1. Verified Raw Datasets

| Dataset File | File Size | Total Rows | Columns | SHA-256 Hash |
| :--- | :--- | :--- | :--- | :--- |
| `dubai_transactions_2026_part_1.csv` | ~58 MB | 127,000 | 22 | `971CC47F21F4A59440BEDE1057433598A4EBDBA71B00F2E8C6A6A0E8A345F18F` |
| `dubai_transactions_2026_part_2.csv` | ~3.3 MB | 7,185 | 22 | `FAB525C7C4B1C61B891E4B768C182EC8D7B1B03F1309439359258CCC114997A6` |
| **Combined Total** | **~61 MB** | **134,185** | **22** | **Zero duplicate transaction IDs between files** |

---

## 2. Verified Column Dictionary & Types

| Column Name | Ingested Type | Description | Sample Values | Null Handling |
| :--- | :--- | :--- | :--- | :--- |
| `TRANSACTION_NUMBER` | `str` | Unique transaction ID | `102-1-2026` | Never null |
| `INSTANCE_DATE` | `str` | Timestamp of recording | `2026-01-01 16:21:33` | Parsed into `DATE_ONLY` |
| `GROUP_EN` | `str` | Transaction grouping | `Sales`, `Mortgages` | Kept as string |
| `PROCEDURE_EN` | `str` | Registration procedure | `Sell - Pre registration` | Kept as string |
| `IS_OFFPLAN_EN` | `str` | Construction phase | `Off-Plan`, `Ready` | Kept as string |
| `IS_FREE_HOLD_EN` | `str` | Ownership tenure | `Free Hold`, `Non Free Hold` | Kept as string |
| `USAGE_EN` | `str` | Permitted zoning | `Residential`, `Commercial` | Kept as string |
| `AREA_EN` | `str` | Community name (253 unique) | `Dubai Marina`, `Business Bay` | Filterable |
| `PROP_TYPE_EN` | `str` | High-level type (3 unique) | `Unit`, `Building`, `Land` | Filterable |
| `PROP_SB_TYPE_EN` | `str` | Sub-classification | `Flat`, `Villa`, `Office` | Filterable |
| `TRANS_VALUE` | `float` | Monetary consideration | `1099573.0` | Range: `163.35` to `1.71B` AED |
| `PROCEDURE_AREA` | `float` | Registered floor/plot area | `72.41` | Coerced to float / null |
| `ACTUAL_AREA` | `float` | Actual measured area | `72.41` | Coerced to float / null |
| `ROOMS_EN` | `str` | Bedroom configuration | `1 B/R`, `2 B/R`, `Studio` | Kept as string |
| `PARKING` | `float` | Dedicated parking spaces | `1.0` | Coerced to float / null |
| `NEAREST_METRO_EN` | `str` | Nearest transit station | `ENERGY Metro Station` | Kept as string |
| `NEAREST_MALL_EN` | `str` | Nearest shopping mall | `Ibn-e-Battuta Mall` | Kept as string |
| `NEAREST_LANDMARK_EN` | `str` | Geographic landmark | `Expo 2020 Site` | Kept as string |
| `TOTAL_BUYER` | `float` | Count of registered buyers | `1.0` | Coerced to float / null |
| `TOTAL_SELLER` | `float` | Count of registered sellers | `1.0` | Coerced to float / null |
| `MASTER_PROJECT_EN` | `str` | Master development name | `Dubai Marina` | Converted NaN to `None` |
| `PROJECT_EN` | `str` | Specific building / phase | `Hills View at Wasl Gate` | Converted NaN to `None` |

---

## 3. Data Integrity & Ingestion Rules

1. **Uniqueness:** The primary key `TRANSACTION_NUMBER` has 0 collisions across `part_1` and `part_2`.
2. **Deterministic Ordering:** Results are deterministically sorted by `TRANSACTION_NUMBER` ascending to eliminate pagination drift.
3. **JSON Serialization:** All pandas `NaN`, `inf`, and `-inf` floating values are cleaned to standard JSON `null`.
4. **Dates:** The dataset covers calendar year 2026. Date queries accept `YYYY-MM-DD` and match the `YYYY-MM-DD` prefix of `INSTANCE_DATE`.
5. **Monetary Values:** All `TRANS_VALUE` fields are positive values denominated in UAE Dirhams (AED).
