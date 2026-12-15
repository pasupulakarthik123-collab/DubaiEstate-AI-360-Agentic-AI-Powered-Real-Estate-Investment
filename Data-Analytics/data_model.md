
@'
# Dashboard Data Model – Dubai Real Estate Transactions

## 1. Objective

This document describes the prepared analytical data model for the DubaiEstate AI Data Analytics dashboard. It covers source files, data preparation, transaction-level records, calculated fields, calendar dimensions, and data-quality rules.

## 2. Source Data

Two CSV files are used:

- `DataSets/dubai_transactions_2026_part_1.csv` – 127,000 rows
- `DataSets/dubai_transactions_2026_part_2.csv` – 7,185 rows

Combined source records: 134,185.

Both files contain the same 22 columns in the same order. Original source files are read-only and are not modified by the model-building script.

## 3. Transaction-Level Data

- Primary transaction key: `TRANSACTION_NUMBER`
- Combined source rows: 134,185
- Duplicate transaction IDs: 24
- Unique transaction records after deduplication: 134,161
- Duplicate transaction records are checked for conflicts in transaction value, actual area, transaction date, and group.
- No conflicts were found in these checked fields.
- One representative record per transaction ID is retained.

The model uses transaction-level records for distinct transaction analysis. Source CSV files remain unchanged.

## 4. Data Preparation

The model performs the following steps:

1. Checks that both source files exist.
2. Reads both CSV files using Pandas.
3. Verifies that their column headers match exactly.
4. Appends both datasets into one DataFrame.
5. Checks duplicate transaction IDs for conflicting key fields.
6. Removes records with missing transaction IDs.
7. Retains one record per unique transaction ID.
8. Converts numeric fields to numeric data types.
9. Parses `INSTANCE_DATE` into a datetime field.
10. Replaces missing or blank categorical values with `Missing`.

## 5. Source Fields

The source dataset contains 22 fields:

| Field | Description |
|---|---|
| TRANSACTION_NUMBER | Unique transaction identifier |
| INSTANCE_DATE | Transaction date and time |
| GROUP_EN | Transaction group |
| PROCEDURE_EN | Transaction procedure |
| IS_OFFPLAN_EN | Off-plan indicator |
| IS_FREE_HOLD_EN | Freehold indicator |
| USAGE_EN | Property usage |
| AREA_EN | Dubai area |
| PROP_TYPE_EN | Property type |
| PROP_SB_TYPE_EN | Property subtype |
| TRANS_VALUE | Transaction value in AED |
| PROCEDURE_AREA | Procedure area |
| ACTUAL_AREA | Actual property area |
| ROOMS_EN | Room category |
| PARKING | Parking information |
| NEAREST_METRO_EN | Nearest metro |
| NEAREST_MALL_EN | Nearest mall |
| NEAREST_LANDMARK_EN | Nearest landmark |
| TOTAL_BUYER | Total buyers |
| TOTAL_SELLER | Total sellers |
| MASTER_PROJECT_EN | Master project |
| PROJECT_EN | Project name |

## 6. Calculated Calendar Fields

Calendar fields are derived from `INSTANCE_DATE`.

| Field | Description |
|---|---|
| YEAR | Calendar year |
| QUARTER | Calendar quarter (1–4) |
| MONTH_NUMBER | Month number (1–12) |
| MONTH_NAME | Month name |
| MONTH_START | First date of the month |
| YEAR_MONTH | Year-month label in YYYY-MM format |

These fields support monthly and quarterly transaction analysis.

## 7. Calculated Analytical Fields

| Field | Description |
|---|---|
| IS_VALID_TRANSACTION_VALUE | True when transaction value is present and positive |
| IS_VALID_ACTUAL_AREA | True when actual area is present and positive |
| IS_VALID_PRICE_PER_SQM | True when both transaction value and actual area are valid |
| PRICE_PER_SQM | Transaction value divided by actual area, in AED/m² |

`PRICE_PER_SQM` uses `ACTUAL_AREA`. `PROCEDURE_AREA` is not substituted when actual area is unavailable.

## 8. Data Types

- Transaction identifier: object/string
- Transaction date: datetime
- Numeric measures: numeric
- Category and descriptive fields: object/string
- Calendar year, quarter, and month number: integer
- Validity indicators: boolean
- Price per square metre: floating-point numeric

## 9. Validation Summary

| Check | Result |
|---|---:|
| Combined source rows | 134,185 |
| Source columns | 22 |
| Duplicate transaction IDs | 24 |
| Unique transaction records | 134,161 |
| Prepared model columns | 32 |
| Valid transaction values | 134,161 |
| Valid actual areas | 134,161 |
| Valid price per sqm records | 134,161 |
| Missing transaction dates | 0 |
| Distinct areas | 253 |
| Date coverage | 01 Jan 2026 – 29 Oct 2026 |

## 10. Dashboard Dimensions and Filters

The following categorical fields can be used as dashboard dimensions or filters:

- `AREA_EN`
- `PROP_TYPE_EN`
- `PROP_SB_TYPE_EN`
- `IS_OFFPLAN_EN`
- `IS_FREE_HOLD_EN`
- `USAGE_EN`
- `PROCEDURE_EN`
- `GROUP_EN`
- `ROOMS_EN`
- `NEAREST_METRO_EN`
- `NEAREST_MALL_EN`
- `NEAREST_LANDMARK_EN`
- `MASTER_PROJECT_EN`
- `PROJECT_EN`

Date filtering can use `INSTANCE_DATE`, `YEAR`, `QUARTER`, or `YEAR_MONTH`.

Missing categorical values are represented as `Missing` so that they remain visible and are not silently discarded.

## 11. Scope and Limitations

- The current source data represents sales transactions; it does not provide rental performance.
- Rental yield, occupancy, tenancy, and maintenance KPIs cannot be calculated from the available fields.
- The available transaction date range is 01 January 2026 to 29 October 2026.
- Recorded transaction values are historical records, not guaranteed property valuations or future returns.
- The data model is built in memory by `data_model.py
`; this script does not export a separate processed CSV.

## 12. Reproducibility

Run the following command from the repository root:

```powershell
& "E:\deep\python.exe" Data-Analytics\data_model.py
```


# Dubai Real Estate Transactions – Dashboard Data Model

## 1. Overview

This document describes the combined dashboard data model created for Week 2 – Day 9 of the DubaiEstate AI 360 project.

The model combines two approved Dubai real estate transaction CSV files into one dataset. It also creates calendar fields and identifies categorical fields for dashboard filtering.

## 2. Source Datasets

The following source files were used:

1. `dubai_transactions_2026_part_1.csv`
2. `dubai_transactions_2026_part_2.csv`

Both files are stored in the `DataSets/` directory.

| Dataset | Records |
|---|---:|
| Part 1 | 127,000 |
| Part 2 | 7,185 |
| **Combined** | **134,185** |

The original source files were not modified.

## 3. Data Model Creation

The Python script `dashboard_data_model.py` performs the following operations:

1. Loads both CSV files using Pandas.
2. Checks whether both datasets have matching column schemas.
3. Appends the records using `pd.concat()`.
4. Creates additional calendar fields from `INSTANCE_DATE`.
5. Identifies categorical fields for dashboard filters.
6. Displays the schema, record count and date range.
7. Exports the combined dataset.

## 4. Dataset Schema

The original dataset contains 22 columns.

The combined model contains 26 columns after adding four calendar fields.

### Original fields

- `TRANSACTION_NUMBER`
- `INSTANCE_DATE`
- `GROUP_EN`
- `PROCEDURE_EN`
- `IS_OFFPLAN_EN`
- `IS_FREE_HOLD_EN`
- `USAGE_EN`
- `AREA_EN`
- `PROP_TYPE_EN`
- `PROP_SB_TYPE_EN`
- `TRANS_VALUE`
- `PROCEDURE_AREA`
- `ACTUAL_AREA`
- `ROOMS_EN`
- `PARKING`
- `NEAREST_METRO_EN`
- `NEAREST_MALL_EN`
- `NEAREST_LANDMARK_EN`
- `TOTAL_BUYER`
- `TOTAL_SELLER`
- `MASTER_PROJECT_EN`
- `PROJECT_EN`

### Additional calendar fields

| Field | Description |
|---|---|
| YEAR | Year of the transaction |
| MONTH | Numeric month |
| MONTH_NAME | Full month name |
| QUARTER | Calendar quarter |

## 5. Calendar Fields

The `INSTANCE_DATE` column was converted into datetime format using Pandas.

The following fields were generated:

- YEAR – Extracts the transaction year.
- MONTH – Extracts the transaction month number.
- MONTH_NAME – Displays the full month name.
- QUARTER – Identifies the calendar quarter.

These fields support monthly, quarterly and yearly dashboard analysis.

## 6. Categorical Dashboard Filters

The following categorical fields were identified:

| Field | Number of Categories |
|---|---:|
| AREA_EN | 253 |
| PROP_TYPE_EN | 3 |
| PROP_SB_TYPE_EN | 31 |
| USAGE_EN | 2 |
| IS_OFFPLAN_EN | 2 |
| IS_FREE_HOLD_EN | 2 |

These fields can be used to filter dashboard results by location, property type, subtype, usage, development status and ownership category.

## 7. Date Coverage

| Description | Result |
|---|---|
| Start Date | 01 January 2026 |
| End Date | 29 October 2026 |
| Total Records | 134,185 |

October 2026 contains partial-month data through October 29. Therefore, monthly comparisons should account for the incomplete month.

## 8. Output File

The combined dashboard data model is saved as:

`Data-Analytics/outputs/dashboard_data_model.csv`

The output contains 134,185 records and 26 columns.

## 9. Data Handling and Assumptions

- Both source CSV files are preserved without modification.
- The two datasets are appended after checking column compatibility.
- Repeated transaction numbers are retained.
- No automatic deduplication is performed.
- Calendar fields are derived from `INSTANCE_DATE`.
- Invalid dates are converted to missing datetime values by Pandas.
- The original transaction fields are retained in the exported model.

## 10. Execution

Run the following command from the repository root:

```bash
python3 "Data-Analytics/dashboard_data_model.py"
```

The script prints the model summary and creates the combined CSV output.

## 11. Limitations

- October 2026 is a partial month.
- Repeated transaction numbers are retained pending confirmation of the source transaction-key definition.
- Currency and area measurement units require authoritative confirmation.
- Categorical filter counts represent distinct non-null values, not transaction counts.

## 12. Conclusion

The Day 9 dashboard data model was successfully created by combining both approved transaction datasets.

The resulting model contains 134,185 records, 26 columns, four additional calendar fields and six categorical dashboard filter fields.

This model provides a reusable data source for the upcoming executive overview, market segmentation and time-trend dashboard tasks.
 
