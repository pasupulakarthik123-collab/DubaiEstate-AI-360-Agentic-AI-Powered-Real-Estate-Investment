# Day 13 – Dashboard Usability and QA Checklist

## 1. Dashboard Functionality

| Test | Expected Result | Status |
|---|---|---|
| Dashboard launch | Dashboard opens successfully | PASS |
| KPI cards | Five KPI cards are displayed | PASS |
| Property Area filter | Filters transactions by selected area | PASS |
| Property Type filter | Filters transactions by property type | PASS |
| Property Status filter | Filters Off-Plan and Ready transactions | PASS |
| Property Usage filter | Filters Residential and Commercial transactions | PASS |
| Date Range filter | Filters transactions within selected dates | PASS |
| Reset all filters | Restores default dashboard view | PASS |
| Property Type chart | Displays filtered transaction counts | PASS |
| Monthly chart | Displays monthly transaction counts | PASS |
| Transaction table | Displays filtered transaction records | PASS |

## 2. Independent KPI Validation

All five KPIs were independently calculated using the prepared transaction-level dataset.

| KPI | Expected Value |
|---|---:|
| Total Transactions | 134,161 |
| Total Transaction Value | 410,090,832,682.73 |
| Median Transaction Value | 1,410,000.00 |
| Distinct Areas | 253 |
| Median Price per Sq Metre | 18,397.73 |

Validation result: 5/5 KPIs passed independent validation.

**Note:** Monetary values are provisionally labelled in AED. Source currency and area measurement units require authoritative confirmation.

## 3. Usability Checks

- Monetary values have descriptive labels.
- Price per square metre has a descriptive label.
- Sidebar filters have descriptive labels.
- Reset all filters button is available.
- Filter reset instructions are provided.
- Empty chart results display informative messages.
- Filtered transaction data is displayed in a table.

## 4. Dataset Scope and Limitations

- Source: Two Dubai real estate transaction CSV files.
- Total source records: 134,185.
- Unique transaction IDs: 134,161.
- Duplicate transaction IDs: 24.
- Date coverage: 01 January 2026 to 29 October 2026.
- Duplicate transaction IDs are counted once for transaction-level KPIs.
- The dataset contains multiple procedure categories; sale-specific eligibility requires confirmation.
- October represents a partial month.
- Historical transaction prices are not guaranteed property valuations or investment returns.
- Rental yield, occupancy and maintenance metrics cannot be calculated from the available fields.

## 5. QA Conclusion

The Day 13 interactive dashboard was launched and tested.

All five independent KPI validations passed. Dashboard filters, charts, reset functionality and transaction table were checked.

The dashboard usability and KPI validation activities were completed successfully, subject to the documented dataset and unit limitations.

---

**Prepared for:** DubaiEstate AI 360 – Week 2  
**Task:** Day 13 – Dashboard Usability and QA  
**Domain:** Data Analytics