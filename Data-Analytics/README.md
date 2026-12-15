

# DubaiEstate AI 360 – Data Analytics

## 1. Project Overview

The Data Analytics module of DubaiEstate AI 360 focuses on analyzing Dubai real estate transaction data to identify transaction patterns, property market segments, area-level activity, and time-based trends.

The project uses Python, Pandas, NumPy, Matplotlib, and Streamlit to perform data cleaning, validation, exploratory analysis, KPI calculations, and interactive dashboard development.

The analysis is based on historical transaction records and is intended for analytical and informational purposes.

## 2. Dataset Information

### Source Files

- `dubai_transactions_2026_part_1.csv`
- `dubai_transactions_2026_part_2.csv`

Dataset location: `DataSets/`

### Dataset Summary

| Metric | Result |
|---|---:|
| Source Records | 134,185 |
| Unique Transactions | 134,161 |
| Duplicate Transaction IDs | 24 |
| Dataset Columns | 22 |
| Distinct Areas | 253 |
| Date Coverage | 01 Jan – 29 Oct 2026 |

### Data Scope and Limitations

- The available records contain Sales transactions only.
- Original source CSV files are preserved.
- Duplicate transaction IDs are checked before analysis.
- Transaction values and actual areas are validated before price-per-square-metre calculations.
- October 2026 represents a partial month.
- Rental yield, occupancy, tenancy, and maintenance analysis are outside the scope because the required data is unavailable.
- Historical transaction prices do not represent guaranteed property valuations or investment returns.

## 3. Week 2 Deliverables

### Day 8 – KPI Dictionary

File: `kpi_dictionary.md`

Defines the key business metrics, calculation logic, dataset scope, and analytical filters.

KPIs include:
- Total Transactions
- Total Transaction Value
- Median Transaction Value
- Median Price per Square Metre
- Distinct Areas

### Day 9 – Data Model

Files:
- `data_model.py`
- `data_model.md`

Developed a reusable data preparation and validation layer.

Key operations:
- Loading and combining source CSV files
- Checking compatible column structures
- Identifying duplicate transaction IDs
- Handling numeric and categorical fields
- Validating transaction values and actual areas
- Deriving price per square metre
- Creating calendar attributes

### Day 10 – Executive Dashboard

File: `day10_executive_dashboard.py`

Developed the initial Streamlit executive dashboard with KPI cards and independent Pandas validation.

### Day 11 – Market Segments Analysis

File: `day11_market_segments.py`

Analyzed:
- Property type distribution
- Off-Plan versus Ready transactions
- Transaction activity across areas
- Median transaction value
- Median price per square metre

Output folder: `outputs/day11_market_segments/`

### Day 12 – Time Trends Analysis

File: `day12_time_trends.py`

Analyzed monthly transaction trends, including:
- Monthly transaction counts
- Monthly transaction values
- Monthly summary reports
- Transaction trend visualizations

Output folder: `outputs/day12_time_trends/`

### Day 13 – Dashboard Usability and QA

Files:
- `day13_qa_dashboard.py`
- `qa_checklist.md`

Developed an interactive dashboard with:
- Five KPI cards
- Property area filter
- Property type filter
- Property status filter
- Property usage filter
- Transaction date range filter
- Reset all filters option
- Property type and monthly transaction charts
- Filtered transaction data table
- Independent KPI validation

All five KPI calculations passed independent validation.

### Day 14 – Final Documentation

This README consolidates the Data Analytics project scope, deliverables, execution instructions, and analytical limitations.

## 4. KPI Results

The following figures were independently calculated from the original CSV files.

| KPI | Validated Result |
|---|---:|
| Total Transactions | 134,161 |
| Total Transaction Value | AED 410,090,832,682.73 |
| Median Transaction Value | AED 1,410,000.00 |
| Distinct Areas | 253 |
| Median Price per Square Metre | AED 18,397.73 |

All five KPI results passed independent validation during Day 13 QA.

## 5. Technology Stack

- Python 3.13
- Pandas
- NumPy
- Matplotlib
- Streamlit
- Git and GitHub
- Visual Studio Code

## 6. Project Structure

```text
Data-Analytics/
│
├── README.md
├── kpi_dictionary.md
├── data_model.py
├── data_model.md
├── day03_day04_analysis.py
├── day10_executive_dashboard.py
├── day11_market_segments.py
├── day12_time_trends.py
├── day13_qa_dashboard.py
├── qa_checklist.md
├── data_quality_validation.md
│
└── outputs/
    ├── day03_monthly_summary.csv
    ├── day03_monthly_transaction_count.png
    ├── day03_monthly_transaction_value.png
    ├── day03_time_analysis_report.md
    ├── day04_area_analysis_report.md
    ├── day04_area_summary_all.csv
    ├── day04_median_price_per_sqm.png
    ├── day04_top_areas_by_count.png
    │
    ├── day11_market_segments/
    │   ├── area_segment_summary.csv
    │   ├── day11_analysis_report.md
    │   ├── offplan_vs_ready_summary.csv
    │   ├── offplan_vs_ready_transactions.png
    │   ├── property_type_summary.csv
    │   ├── property_type_transactions.png
    │   └── top_areas_by_transactions.png
    │
    └── day12_time_trends/
        ├── day12_analysis_report.md
        ├── monthly_transaction_count.csv
        ├── monthly_transaction_count.png
        ├── monthly_transaction_trends.csv
        ├── monthly_transaction_value.csv
        └── monthly_transaction_value.png
```

## 7. Environment Setup

Install the required packages:

```bash
pip install pandas numpy matplotlib streamlit
```

Run commands from the repository root.

### Run Data Model

```bash
python Data-Analytics/data_model.py
```

### Run Executive Dashboard

```bash
python -m streamlit run Data-Analytics/day10_executive_dashboard.py
```

### Run Day 13 QA Dashboard

```bash
python -m streamlit run Data-Analytics/day13_qa_dashboard.py
```

The dataset files must be available in the repository's `DataSets/` directory.

## 8. Quality Assurance

The project includes:
- Source header compatibility checks
- Duplicate transaction ID validation
- Numeric data validation
- Missing-value checks
- Independent KPI calculations
- Dashboard functionality checks
- Filter and reset functionality checks
- Output and documentation verification

Refer to `qa_checklist.md` for Day 13 dashboard QA details.

## 9. Conclusion

The Data Analytics module establishes a reusable foundation for Dubai real estate transaction analysis.

It includes documented KPIs, a reusable data model, executive dashboards, market segmentation, time-series analysis, and independent validation.

The results describe the available historical transaction dataset and should not be interpreted as guaranteed future market performance.
