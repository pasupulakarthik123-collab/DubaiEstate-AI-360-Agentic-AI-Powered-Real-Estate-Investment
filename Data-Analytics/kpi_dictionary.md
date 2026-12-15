
# DubaiEstate AI 360
## Week 2 – Day 8: KPI Dictionary


**Domain:** Data Analytics
**Project:** Agentic AI-Powered Real Estate Investment, Brokerage & Property Management Intelligence Platform
**Dataset:** Dubai Real Estate Transactions 2026
**Coverage:** 01 January 2026 – 29 October 2026

- **Source files:**
  - `dubai_transactions_2026_part_1.csv`
  - `dubai_transactions_2026_part_2.csv`
- **Combined records:** 134,185
- **Date coverage:** 01 January 2026 to 29 October 2026
- **Procedure categories:** All 15 available procedure categories are included in the overall dataset.
- Original source CSV files remain unchanged.
- No records have been removed based on repeated transaction numbers.
- Transaction counts represent dataset records and not necessarily unique transactions.


---

## 1. Objective

This document defines the key performance indicators (KPIs)
used in the DubaiEstate AI 360 Data Analytics dashboard.

It establishes consistent definitions, calculation formulas,
eligibility criteria, units, filters, and missing-value handling
to ensure reliable and reproducible reporting.

## 2. Data Sources

Two approved CSV files are used:

- DataSets/dubai_transactions_2026_part_1.csv
- DataSets/dubai_transactions_2026_part_2.csv

Both files contain 22 matching columns.

The source CSV files are read-only and must not be modified.

## 3. Transaction Eligibility

A transaction is eligible for transaction-level KPIs when:

1. TRANSACTION_NUMBER is not missing.
2. Duplicate transaction IDs are counted only once.
3. One representative record is retained per transaction ID
   for KPI aggregation.
4. TRANS_VALUE must be numeric and greater than zero
   for monetary KPIs.
5. ACTUAL_AREA must be numeric and greater than zero
   for price-per-square-metre calculations.
6. INSTANCE_DATE must be successfully parsed for time-based
   analysis.

The transaction dataset currently contains Sales records only.

## 4. KPI Definitions

### KPI 1: Total Transactions

**Definition:** Number of unique eligible transaction IDs.

**Formula:**

Total Transactions = COUNT(DISTINCT TRANSACTION_NUMBER)

**Source Column:** TRANSACTION_NUMBER


**Unit:** Transactions

**Inclusion rules:**
- Include all records from both source files in the overall dataset.
- Do not automatically remove repeated transaction numbers.
- Repeated transaction numbers require confirmation of the source transaction-key definition before deduplication.
- Apply transaction eligibility rules when performing sale-specific analysis.
- Report the number of eligible records separately when additional transaction filters are applied.

**Unit:** Number of records.


**Handling:** Missing transaction IDs are excluded.
Repeated transaction IDs are counted once.

### KPI 2: Total Transaction Value

**Definition:** Sum of valid transaction values across
eligible unique transactions.

**Formula:**

Total Transaction Value = SUM(TRANS_VALUE)

**Source Column:** TRANS_VALUE



**Handling:** Missing, non-numeric, zero and negative values
are excluded from this KPI.

**Inclusion rules:**
- Use the `TRANS_VALUE` column.
- Include numeric, positive transaction values.
- Exclude missing, non-numeric, zero and negative transaction values.
- Apply the selected transaction eligibility and analysis filters.
- No records are excluded based on property type or procedure category in the overall Week 1 calculation.

**Unit:** Source currency unit (not yet independently verified).

**Note:** The currency unit must be confirmed from authoritative source documentation before assigning a currency label.


### KPI 3: Median Transaction Value


**Definition:** Represents the middle transaction value after sorting all valid transaction values in ascending order.


**Formula:**

Median Transaction Value = MEDIAN(TRANS_VALUE)

**Source Column:** TRANS_VALUE

**Unit:** AED

**Inclusion rules:**
- Use valid numeric `TRANS_VALUE` values.
- Include only positive transaction values.
- Exclude missing, non-numeric, zero and negative values.
- Apply the selected transaction eligibility and analysis filters.
- No records are excluded based on procedure category in the overall Week 1 calculation.

**Unit:** Source currency unit (not yet independently verified).


**Handling:** Only positive numeric transaction values
are included.

### KPI 4: Median Price per Square Metre

**Definition:** Median of individual transaction prices
per square metre.

**Formula:**

Price per Square Metre = TRANS_VALUE / ACTUAL_AREA

Median Price per Square Metre =
MEDIAN(TRANS_VALUE / ACTUAL_AREA)

**Source Columns:**
- TRANS_VALUE
- ACTUAL_AREA


**Unit:** AED/m²

**Handling:** Only transactions with valid positive
transaction values and positive actual areas are included.

PROCEDURE_AREA is not substituted for ACTUAL_AREA.

**Inclusion rules:**
- Use `TRANS_VALUE` as the transaction value.
- Use `ACTUAL_AREA` as the area denominator.
- Include records with valid, positive transaction values and actual areas.
- All 134,185 records have valid `TRANS_VALUE` and `ACTUAL_AREA` values according to the Week 1 validation.
- No records are excluded for this KPI in the Week 1 calculation.
- Exclude records with missing, non-numeric, zero or negative values when calculating this KPI in future filtered datasets.
- Do not arbitrarily remove extreme calculated values; document any exclusions with a valid data-quality reason.

**Unit:** Provisional source currency unit per square metre.

**Area column comparison:**
- `ACTUAL_AREA` median rate: 18,396.226567255
- `PROCEDURE_AREA` median rate: 18,423.9327579096
- Valid `PROCEDURE_AREA` records: 134,183
- Two records have blank `PROCEDURE_AREA` values.

**Decision:** `ACTUAL_AREA` is the provisional denominator because it is valid for all records and represents actual area. This definition should be confirmed against source documentation or the mentor's guidance.


### KPI 5: Distinct Areas


**Definition:** Number of unique non-missing area names
represented in eligible transactions.

**Formula:**

Distinct Areas = COUNT(DISTINCT AREA_EN)

**Source Column:** AREA_EN

**Unit:** Areas

**Handling:** Missing area names are excluded.

## 5. Filters and Dimensions

The dashboard may provide the following filters:

| Filter | Source Column |
|---|---|
| Transaction Date | INSTANCE_DATE |
| Area | AREA_EN |
| Property Type | PROP_TYPE_EN |
| Property Sub-Type | PROP_SB_TYPE_EN |
| Off-plan Status | IS_OFFPLAN_EN |
| Freehold Status | IS_FREE_HOLD_EN |
| Usage | USAGE_EN |
| Transaction Procedure | PROCEDURE_EN |
| Transaction Group | GROUP_EN |

All filters must operate on the same transaction-level
dataset to avoid inconsistent KPI calculations.

## 6. Missing and Invalid Value Handling

| Field | Handling |
|---|---|
| TRANSACTION_NUMBER | Exclude missing IDs |
| TRANS_VALUE | Exclude invalid or non-positive values from monetary KPIs |
| ACTUAL_AREA | Exclude invalid or non-positive values from price-per-area KPI |
| INSTANCE_DATE | Exclude unparseable dates from time-based analysis |
| AREA_EN | Exclude missing values from distinct area count |
| Categorical fields | Preserve missing values as Unknown where useful |

Missing values must not be silently replaced with zero.

## 7. Duplicate Transaction Handling

Initial dataset validation identified:

- Total source records: 134,185
- Unique transaction IDs: 134,161
- Duplicate transaction IDs: 24
- Rows associated with duplicate IDs: 48
- Exact full-row duplicates: 0

All 24 repeated transaction IDs were checked.

The following fields showed no variations within duplicate IDs:

- INSTANCE_DATE
- TRANS_VALUE
- ACTUAL_AREA
- AREA_EN
- GROUP_EN
- PROP_TYPE_EN
- IS_OFFPLAN_EN

For transaction-level KPIs, one representative record per
transaction ID will be used.

Original source files will remain unchanged.

## 8. Dataset Validation Summary

| Validation | Result |
|---|---:|
| Part 1 records | 127,000 |
| Part 2 records | 7,185 |
| Combined records | 134,185 |
| Matching CSV headers | Yes |
| Total columns | 22 |
| Missing transaction IDs | 0 |
| Unique transaction IDs | 134,161 |
| Duplicate transaction IDs | 24 |
| Invalid transaction values | 0 |
| Invalid actual areas | 0 |
| Missing dates | 0 |
| Invalid dates | 0 |
| Distinct areas | 253 |
| Missing area names | 0 |

Date parsing was validated using:

`pd.to_datetime(..., format='mixed', dayfirst=True)`

Validated date coverage:

01 January 2026 to 29 October 2026.

## 9. Assumptions and Limitations

1. Each unique TRANSACTION_NUMBER represents one
   transaction for transaction-level reporting.

2. Duplicate records are not treated as additional
   independent transactions.

3. Transaction values represent recorded transaction
   values, not guaranteed market valuations.

4. Price per square metre is calculated using ACTUAL_AREA.

5. The available dataset represents Sales transactions
   only in the current combined files.

6. Rental yield, occupancy, tenancy and maintenance
   metrics cannot be calculated because the required
   source fields are unavailable.

7. Time-based insights are limited to the available
   date coverage.

8. Monetary values are provisionally labelled in AED; source currency verification is still pending.

9. Sale-specific procedure categories must be confirmed before applying sale-only filters.

10. Currency and area measurement units require confirmation from authoritative source documentation.

11. October 2026 data is partial and covers records only through 29 October 2026.

## 10. Reproducibility

The KPI calculations are based on the two approved CSV files.

Python and Pandas are used for data processing and
independent validation.

All calculations must be reproducible without modifying
the original source datasets.

---

**Prepared for:** DubaiEstate AI 360 – Week 2
**Task:** Day 8 – KPI Definitions
**Domain:** Data Analytics

1. Repeated transaction numbers have not been removed because their meaning as unique transaction keys is not confirmed.
2. The currency unit has not yet been verified.
3. The selected area denominator is provisional pending source or mentor confirmation.
4. These KPIs describe the supplied transaction records; they do not represent rental yield, occupancy or guaranteed investment returns.
5. KPI results may change if the source definitions or inclusion rules are revised.
6. The overall dataset contains multiple procedure categories; sale-specific eligibility must be confirmed before describing all records as sale transactions.
7. October 2026 data covers only records available through 29 October 2026 and therefore represents a partial month.



## 7. Week 2 – Transaction Eligibility and KPI Definitions

### 7.1 Transaction Eligibility

**Source datasets:**
- `dubai_transactions_2026_part_1.csv`
- `dubai_transactions_2026_part_2.csv`

**Eligibility rules:**
- Use both approved transaction CSV files.
- Verify available transaction procedure and type fields before applying sale-specific filters.
- Retain all procedure categories in the overall dataset unless a specific analysis requires a documented eligibility filter.
- Do not assume every procedure category represents a sale transaction.
- Do not automatically remove repeated transaction numbers.
- Record the number of records before and after applying any eligibility filters.
- Do not modify the original source CSV files.

**Important:** The exact sale-specific procedure categories must be confirmed from the dataset documentation before applying a sale-only filter.

### 7.2 Common Analysis Filters

The following available fields can be used to filter KPI calculations:

| Filter | Dataset Column |
|---|---|
| Transaction Date | `INSTANCE_DATE` |
| Area | `AREA_EN` |
| Property Type | `PROP_TYPE_EN` |
| Property Subtype | `PROP_SB_TYPE_EN` |
| Property Usage | `USAGE_EN` |
| Off-plan Status | `IS_OFFPLAN_EN` |
| Ownership Status | `IS_FREE_HOLD_EN` |

**Filter handling:**
- Apply the selected filters consistently across KPI calculations.
- Allow date-range filtering using valid transaction dates.
- Allow area and property category comparisons.
- Preserve records with missing optional categorical values and identify them as Not Specified where appropriate.
- Clearly document any additional eligibility filters.

### 7.3 Missing and Invalid Value Handling

**Transaction Value (`TRANS_VALUE`):**
- Missing values are excluded from value-based KPI calculations.
- Non-numeric values are excluded.
- Zero and negative values are excluded from positive transaction value calculations.
- Invalid values must not be replaced with zero.

**Actual Area (`ACTUAL_AREA`):**
- Missing values are excluded from price-per-area calculations.
- Non-numeric values are excluded.
- Zero and negative values are excluded.
- Invalid area values must not be used as denominators.

**Transaction Date (`INSTANCE_DATE`):**
- Invalid or unparseable dates are excluded from date-based analysis.
- Missing dates are excluded from monthly trend calculations.
- Original date values must remain unchanged in the source files.

**Categorical fields:**
- Missing optional categories can be labelled as Not Specified.
- Do not remove a record solely because an optional category is missing unless the analysis specifically requires that category.

**General handling:**
- Report missing and invalid value counts.
- Record the number of excluded records for each KPI.
- Preserve original source values.
- Do not silently remove records or make unsupported assumptions.

### 7.4 KPI Definitions and Calculation Rules

| KPI | Calculation | Required data validation |
|---|---|---|
| Transaction Record Count | COUNT of eligible records | Apply documented eligibility and filters |
| Total Transaction Value | SUM of valid `TRANS_VALUE` | Positive numeric values only |
| Median Transaction Value | MEDIAN of valid `TRANS_VALUE` | Positive numeric values only |
| Median Price per Square Metre | MEDIAN of `TRANS_VALUE / ACTUAL_AREA` | Both values must be positive and valid |

All KPI calculations must use the same documented transaction eligibility and selected analysis filters when results are compared.

### 7.5 KPI Units

| KPI | Unit |
|---|---|
| Transaction Record Count | Number of records |
| Total Transaction Value | Source currency unit (unverified) |
| Median Transaction Value | Source currency unit (unverified) |
| Median Price per Square Metre | Provisional source currency unit per square metre |

The exact currency and area measurement units must be confirmed using authoritative source documentation.

### 7.6 Week 2 Day 8 Completion Summary

The KPI dictionary documents:

1. Transaction eligibility and inclusion rules.
2. Transaction record count and calculation method.
3. Total transaction value and calculation method.
4. Median transaction value and calculation method.
5. Median price per square metre and denominator selection.
6. Common analysis filters.
7. Missing and invalid value handling.
8. KPI units and known limitations.

**Outstanding clarifications:**
- Confirm sale-specific procedure categories.
- Verify the source currency unit.
- Verify the area measurement unit.
- Confirm the `ACTUAL_AREA` denominator with source documentation or mentor guidance.

**Status:** Week 2 – Day 8 KPI documentation prepared.

