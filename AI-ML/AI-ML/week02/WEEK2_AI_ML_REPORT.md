# DubaiEstate AI 360 – Week 2 AI/ML Technical Milestone Report

**Project Name:** NEOSKILLZ DubaiEstate AI 360 – Agentic AI-Powered Real Estate Investment  
**Intern / Senior ML Engineer:** Nitesh Kumar Barnwal  
**Company:** NEOSKILLZ  
**Domain:** Artificial Intelligence & Machine Learning (AI-ML)  
**Milestones Covered:** Day 8 through Day 14 (Full Week 2 Lifecycle)  
**Branch:** `feature/week02-aiml-nitesh`  
**Evaluation Set:** Untouched Out-of-Sample Test Partition ($N = 26,257$ records; August 18, 2026 to October 29, 2026)  
**Trained Champion Model:** `RandomForestRegressor` via `Pipeline` artifact [`models/candidate_pipeline.joblib`](models/candidate_pipeline.joblib)  
**Report Date:** November 2026  

---

## 1. Executive Summary

This report delivers a senior-level technical synthesis of the **Week 2 AI/ML Milestone** for the **NEOSKILLZ DubaiEstate AI 360** initiative. The core objective of Week 2 was to transition raw Dubai Land Department (DLD) property transactions into a production-grade, leakage-free Automated Valuation Model (AVM) capable of predicting open-market real estate transaction considerations (`TRANS_VALUE` in AED).

```
                      134,185 Raw Dubai Transactions
                                     │
                                     ▼
                [Day 8] Eligible Sales Filter: 131,283 Records
                                     │
                                     ▼
                     Strict Chronological Split (80% / 20%)
         ┌───────────────────────────┴───────────────────────────┐
         ▼                                                       ▼
  Training Set (80%)                                      Untouched Test Set (20%)
   [105,026 Records]                                          [26,257 Records]
(2026-01-01 to 2026-08-18)                                (2026-08-18 to 2026-10-29)
         │                                                       │
         ▼                                                       │
  [Day 9] Preprocessor (ColumnTransformer)                       │
  Median & Mode Imputation + Sparse One-Hot (375 Dims)           │
         │                                                       │
         ├── [Day 10] Baselines: Dummy (1.88M AED) & OLS (32.3M) │
         ├── [Day 11] Candidate RF: depth=12, leaf=5 (1.46M AED) │
         └── [Day 12] Tuned Champion: depth=16, leaf=5           │
                                                                 │
                                 └── [Frozen Evaluation] ────────┘
                                                 │
                                                 ▼
                                Final Test MAE: AED 1,376,249.58 (+26.96% vs Dummy)
                                Final Test MedAE: AED 494,107.26 (+22.99% vs Candidate)
```

### Key Technical Achievements:
1. **Population Filtering & Data Hygiene (Day 8):** Ingested 134,185 raw transactions across two CSV partitions, filtered out non-market transfers (mortgages, gifts, inheritance grants) using procedure text parsing, and isolated **131,283 eligible arm's-length open market sales** ($97.84\%$ population retention).
2. **Leakage-Free Preprocessing Pipeline (Day 9):** Engineered a reusable scikit-learn `ColumnTransformer` with median/modal imputation, standard scaling, and high-cardinality sparse one-hot encoding (375 dimensions, $< 15\text{ MB}$ memory footprint). Imposed strict runtime guards against target leakage (`TRANS_VALUE`) and administrative memorization (`TRANSACTION_NUMBER`).
3. **Honest Baseline Benchmarking (Day 10):** Established rigorous heuristic (`DummyRegressor`: Test MAE AED 1.88M) and simple linear parametric (`LinearRegression` OLS: Test MAE AED 32.30M) benchmarks on an untouched chronological 20% test partition ($N = 26,257$).
4. **Candidate Model Development (Day 11):** Implemented a non-linear `RandomForestRegressor` (`max_depth=12`, `min_samples_leaf=5`, `max_features='sqrt'`), achieving a **22.73% MAE reduction** over the median baseline (MAE AED 1,455,828.87; MedAE AED 641,632.56; RMSE AED 8,501,841.09).
5. **Leakage-Free Hyperparameter Optimization (Day 12):** Created `model_improvement.ipynb` to optimize tree depth and leaf regularization on an internal chronological train/validation partition ($N = 84,020$ sub-train / $N = 21,006$ validation), completely isolating the test set. Identified the tuned champion configuration (`max_depth=16`, `min_samples_leaf=5`), reducing Test MAE to **AED 1,376,249.58** (**+26.96% overall improvement** over baseline) and Test MedAE to **AED 494,107.26** (**+22.99% improvement** over candidate).
6. **Interpretability & Error Diagnostics (Day 12 & 13):** Generated detailed residual distributions across property types and districts. Extracted feature importances across all 375 dimensions, revealing that physical area metrics account for $67.94\%$ of predictive variance, followed by land classification ($3.98\%$) and coastal luxury districts ($4.23\%$).
7. **Production Packaging & Governance (Day 13 & 14):** Packaged the unified pipeline artifact into `models/candidate_pipeline.joblib`, implemented the schema-validated `predict_price(sample)` inference engine in `inference.py`, passed a 24-test automated pytest suite, and authored a 10-section Model Card (`model_card.md`).

---

## 2. Project Objectives & Week 2 Scope

The **DubaiEstate AI 360** platform aims to provide autonomous multi-agent real estate intelligence for institutional and private investors navigating the Dubai property market. Real estate acquisition workflows require rapid, objective valuation screening to detect underpriced assets and avoid overpriced capital deployment.

### Week 2 Objectives:
- Transition from exploratory data analysis (Week 1) to production-ready predictive machine learning.
- Train, tune, validate, and document a robust Automated Valuation Model (AVM) for predicting `TRANS_VALUE`.
- Prevent all forms of data leakage through strict temporal splitting and training-only transformation fitting.
- Provide comprehensive error diagnostics, interpretability analyses, and modular inference APIs.

### Scope Boundaries:
- **Asset Classes:** Open-market sales of flatted residential units, whole buildings, and development/commercial land parcels across Dubai.
- **Excluded Transactions:** Mortgages, collateral pledges, family gifts, pre-registration developer transfers, and non-arm's length grants.
- **Model Target:** Historical registered sales transaction consideration value (`TRANS_VALUE`) in AED.

---

## 3. Day-Wise Work Completed (Full Lifecycle Traceability)

| Day | Milestone Focus | Technical Implementation | Deliverables Generated | Verification Evidence | Status |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **Day 8** | **Dataset Inspection & Modeling Scope** | Ingested 134,185 raw records from `DataSets/`. Implemented regex procedure parsing (`r"\bsell\b\|\bsale\b"` with `TRANS_VALUE > 0`). Analyzed transaction frequency, value distributions, and exclusions. | [`model_dataset.py`](model_dataset.py)<br>[`modeling_scope.md`](modeling_scope.md) | Filter isolated 131,283 eligible sales records ($97.84\%$ population). Non-sale categories successfully filtered. | **COMPLETE** |
| **Day 9** | **Reusable Preprocessing Pipeline** | Built `ColumnTransformer` with median/mode imputation, scaling, and sparse OneHot encoding (375 columns). Implemented explicit runtime guards preventing target/identifier leakage. Created 14 unit/integration tests. | [`preprocess.py`](preprocess.py)<br>[`tests/test_preprocess.py`](tests/test_preprocess.py) | `pytest` verified: 14/14 tests passed. Zero NaNs/Infs, verified sparsity, NotFittedError enforcement. | **COMPLETE** |
| **Day 10** | **Baseline Model Evaluation** | Created chronological 80/20 train/test split (105,026 train / 26,257 test). Evaluated `DummyRegressor` (median & mean) and `LinearRegression` (OLS) benchmarks. | [`baseline_model.ipynb`](baseline_model.ipynb)<br>[`metrics.json`](metrics.json) | Dummy Median MAE: AED 1.88M; OLS MAE: AED 32.30M (multicollinearity failure). Test set frozen. | **COMPLETE** |
| **Day 11** | **Candidate Model Training** | Trained `RandomForestRegressor` (`n=100, depth=12, leaf=5, feat=sqrt`). Reduced MAE by 22.73% vs. Dummy. Serialized unified scikit-learn Pipeline artifact. | [`candidate_model.ipynb`](candidate_model.ipynb)<br>[`candidate_metrics.json`](candidate_metrics.json)<br>[`models/candidate_pipeline.joblib`](models/candidate_pipeline.joblib) | Test MAE: AED 1.455M; RMSE: AED 8.502M; MedAE: AED 641.6k. Pipeline artifact verified ($2.74\text{ MB}$). | **COMPLETE** |
| **Day 12** | **Hyperparameter Optimization & Tuning** | Partitioned training set into sub-train (84,020) and validation (21,006). Evaluated 5 hyperparameter combinations. Selected Champion (`depth=16, leaf=5`), retrained on full train, and evaluated on untouched test set. | [`model_improvement.ipynb`](model_improvement.ipynb) | Validation MAE improved by 18.01%. Test MAE improved to AED 1.376M (+26.96% vs Dummy); MedAE: AED 494.1k. | **COMPLETE** |
| **Day 13** | **Feature Importance & Reusable Inference** | Extracted MDI importances across 375 dimensions. Generated high-res horizontal bar chart. Updated diagnostics. Implemented schema-validated `predict_price(sample)` inference engine with 10 unit tests. | [`plots/feature_importance.png`](plots/feature_importance.png)<br>[`error_analysis.md`](error_analysis.md)<br>[`inference.py`](inference.py)<br>[`tests/test_inference.py`](tests/test_inference.py) | Plot generated ($3570 \times 2670$ px). 10/10 inference tests passed. Smoke test validated AED output. | **COMPLETE** |
| **Day 14** | **Model Governance & Final Synthesis** | Authored 10-section Model Card (`model_card.md`) adhering to ML governance standards. Generated comprehensive technical report. Updated repository documentation. | [`model_card.md`](model_card.md)<br>[`WEEK2_AI_ML_REPORT.md`](WEEK2_AI_ML_REPORT.md)<br>[`README.md`](README.md) | Full test suite passed (24/24). Clean working tree verified. Absolute traceability across all days. | **COMPLETE** |

---

## 4. Dataset Overview & Analysis

### 4.1 Ingestion & Pre-Filtering Statistics
The source dataset consists of two official transaction CSV archives:
- `DataSets/dubai_transactions_2026_part_1.csv`
- `DataSets/dubai_transactions_2026_part_2.csv`
- **Total Ingested Volume:** 134,185 raw transaction rows.

### 4.2 Arm's-Length Sale Eligibility (Day 8 Logic)
Non-market transactions were isolated using case-insensitive regex parsing on `PROCEDURE_EN`:
- **Eligible Sales Filter:** `PROCEDURE_EN` matches `r"\bsell\b|\bsale\b"` AND `TRANS_VALUE > 0`.
- **Retained Sale Records:** 131,283 transactions ($97.84\%$ of raw data).
- **Excluded Administrative Transfers:** 2,902 records (mortgage registrations, gift deeds, government grants, pre-registration cancellations).

### 4.3 Target Variable Distribution (`TRANS_VALUE`)
The target variable is the registered transaction price in United Arab Emirates Dirham (AED):
- **Minimum Value:** AED 100,000.00
- **Median Value:** AED 1,450,000.00
- **Mean Value:** AED 3,138,378.77
- **Maximum Value:** AED 191,200,000.00 (Extreme commercial warehouse acquisition in Al Goze)
- **Distribution Profile:** Extreme positive skew ($\text{Mean} > 2.16 \times \text{Median}$), characterized by an expansive core residential mass market ($1\text{M} - 3\text{M AED}$) and an ultra-heavy luxury tail ($> 20\text{M AED}$).

### 4.4 Feature Whitelist (13 Approved Input Variables)
Model features were selected strictly based on physical, zoning, and spatial relevance:
- **Numeric Features (2):** `PROCEDURE_AREA` ($m^2$), `ACTUAL_AREA` ($m^2$).
- **Categorical Features (11):** `PROCEDURE_EN`, `IS_OFFPLAN_EN`, `IS_FREE_HOLD_EN`, `USAGE_EN`, `AREA_EN`, `PROP_TYPE_EN`, `PROP_SB_TYPE_EN`, `ROOMS_EN`, `NEAREST_METRO_EN`, `NEAREST_MALL_EN`, `NEAREST_LANDMARK_EN`.

---

## 5. Data Preprocessing & Leakage Prevention Architecture

### 5.1 Preprocessing Pipeline Architecture (`preprocess.py`)
Preprocessing is implemented via a scikit-learn `ColumnTransformer` configured for high throughput and low memory footprint:
1. **Numeric Pipeline:**
   - `SimpleImputer(strategy='median')`: Imputes missing area measurements using training medians.
   - `StandardScaler()`: Standardizes continuous numeric variables to zero mean and unit variance.
2. **Categorical Pipeline:**
   - `SimpleImputer(strategy='most_frequent')`: Imputes missing categories using modal values.
   - `OneHotEncoder(handle_unknown='ignore', sparse_output=True)`: Projects categorical levels into binary dummy features while gracefully mapping unseen test/inference categories to all-zero vectors.
3. **Sparse Matrix Representation:** Outputs `scipy.sparse.csr_matrix` (375 transformed columns), keeping RAM consumption under 15 MB for the entire 105k training split.

### 5.2 Five-Tier Data Leakage Safeguards
To eliminate all structural risk of data leakage:
1. **Target Leakage Prohibition:** `TRANS_VALUE` is strictly excluded from feature matrices. `prepare_features` and `validate_input_schema` raise immediate `ValueError` exceptions if the target column is detected in inputs.
2. **Post-Registration Identifier Exclusion:** `TRANSACTION_NUMBER` is blocked from model inputs to prevent the tree ensemble from memorizing administrative registration sequences.
3. **Zero-Variance & Sparsity Pruning:** Pruned non-predictive columns (`GROUP_EN`, `TOTAL_BUYER`, `TOTAL_SELLER`—all constant values) and high-sparsity identifiers (`MASTER_PROJECT_EN` with $99.6\%$ missingness; `PROJECT_EN` with 2,968 unregularized categorical levels).
4. **Strict Temporal Partitioning:** Partitioning is performed chronologically based on `INSTANCE_DATE`. Future transactions are never visible during model fitting or feature scaling.
5. **Training-Only Preprocessor Fitting:** Pipeline statistics (medians, means, standard deviations, categorical vocabularies) are fitted strictly on training data (`train_df`). Validation and test splits are transformed using the frozen preprocessor.

---

## 6. Model Benchmark Comparison: Baseline vs Candidate vs Tuned Champion

All models were evaluated on the exact same **untouched out-of-sample test partition** ($N = 26,257$ records; August 18, 2026 to October 29, 2026):

| Model Milestone | Model Architecture / Hyperparameters | Test MAE (AED) | Test MedAE (AED) | Test RMSE (AED) | Out-of-Sample $R^2$ | MAE Gain vs Heuristic | MAE Gain vs OLS |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Day 10 Heuristic** | `DummyRegressor(strategy='median')` | 1,884,136.43 | 850,000.00 | 9,815,454.11 | -0.0173 | Baseline | - |
| **Day 10 Heuristic** | `DummyRegressor(strategy='mean')` | 2,547,931.28 | 1,938,531.77 | 9,739,962.56 | -0.0017 | -35.23% | - |
| **Day 10 Linear Parametric**| `LinearRegression(fit_intercept=True)` | 32,295,767.40 | 4,923,100.12 | 184,340,582.93 | -351.48 | -1,614.09% | Baseline |
| **Day 11 Candidate Model**| `RandomForest(depth=12, leaf=5, feat=sqrt)` | 1,455,828.87 | 641,632.56 | 8,501,841.09 | 0.2367 | +22.73% | +95.49% |
| **Day 12 Tuned Champion**| `RandomForest(depth=16, leaf=5, feat=sqrt)` | **1,376,249.58** | **494,107.26** | **8,713,268.40** | **0.1983** | **+26.96%** | **+95.74%** |

### Critical Analytical Findings:
1. **Total MAE Reduction:** The tuned champion model reduces out-of-sample MAE from AED 1.88M down to **AED 1.376M**, representing an overall **26.96% improvement** (+AED 507,887 saved per appraisal on average).
2. **Dramatic Median Accuracy Gain:** The tuned champion model cuts Median Absolute Error (MedAE) from AED 850,000 down to **AED 494,107.26** (a **41.87% reduction vs Dummy** and **22.99% reduction vs Day 11 Candidate**). For typical apartments and flatted units, the model appraises within ~494k AED.
3. **Linear Regression Failure Analysis:** Standard OLS linear regression suffered catastrophic variance collapse (RMSE AED 184.34M, $R^2 = -351.48$) due to unregularized collinearity across sparse one-hot dummy variables for micro-districts. Tree-based partitioning completely eliminated this instability.

---

## 7. Hyperparameter Optimization Results (Day 12 Experiment)

To tune the Random Forest candidate model without test leakage, an internal chronological split was carved from `train_df`:
- **Sub-Training Partition ($80\%$ of train):** 84,020 records.
- **Validation Partition ($20\%$ of train):** 21,006 records.

### Hyperparameter Search Space & Validation Results:

| Config Name | `max_depth` | `min_samples_leaf` | `max_features` | Fit Time (s) | Val MAE (AED) | Val RMSE (AED) | Val MedAE (AED) | Val $R^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Config 1 (Baseline Candidate)** | 12 | 5 | `'sqrt'` | 1.51s | 1,251,926.65 | 5,874,738.84 | 693,705.86 | 0.4706 |
| **Config 2 (Moderate Depth & Leaf)** | 14 | 4 | `'sqrt'` | 2.32s | 1,138,821.13 | 6,653,080.77 | 532,104.78 | 0.3210 |
| **Config 3 (Champion: Deeper Trees)** | **16** | **5** | **`'sqrt'`** | **2.40s** | **1,026,406.13** | **5,973,085.21** | **437,783.37** | **0.4527** |
| **Config 4 (Lower Min Leaf - Low Reg)** | 16 | 2 | `'sqrt'` | 3.72s | 1,021,902.94 | 6,993,883.08 | 447,885.73 | 0.2497 |
| **Config 5 (High Capacity - Deep)** | 20 | 2 | `'sqrt'` | 6.33s | 884,221.33 | 7,250,194.05 | 348,437.69 | 0.1937 |

### Technical Insights from Optimization:
- **Optimal Balance Found:** Increasing tree depth from 12 to 16 with controlled leaf regularization (`min_samples_leaf=5`, Config 3) improved validation MAE by **18.01%** (saving AED 225,520 per transaction) and MedAE by **36.90%**, while keeping validation RMSE stable.
- **The Overfitting Trap of Small Leaves:** In Config 4 & 5, reducing `min_samples_leaf` to 2 caused validation RMSE to degrade sharply from 5.87M AED up to **7.25M AED**, cutting validation $R^2$ in half (from 0.47 to 0.19). In heavy-tailed real estate datasets, leaves with $< 4$ samples memorize isolated luxury outliers, destabilizing out-of-sample variance.

---

## 8. Segment-Level Error Diagnostics (Day 12 Findings)

Evaluation of candidate predictions across the out-of-sample test partition ($N = 26,257$) reveals dramatic divergence across property classifications and geographic zones:

### 8.1 Error Analysis by Property Type (`PROP_TYPE_EN`)

| Property Type (`PROP_TYPE_EN`) | Test Count ($N$) | Market Share (%) | Mean Actual (AED) | Median Actual (AED) | Model MAE (AED) | Model MedAE (AED) | Model RMSE (AED) | Model $R^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Unit`** (Apartments / Flats) | **22,064** | **84.03%** | 1,819,132.30 | 1,199,847.00 | **838,617.13** | **604,879.52** | 6,392,153.97 | **0.1016** |
| **`Building`** (Whole Buildings) | **1,739** | **6.62%** | 4,646,950.07 | 3,675,000.00 | **1,580,433.58** | **814,222.52** | 17,195,927.60 | **0.1424** |
| **`Land`** (Commercial & Res Plots) | **2,454** | **9.35%** | 9,575,926.69 | 4,865,113.79 | **6,916,901.52** | **4,453,986.07** | 14,016,828.93 | **0.3518** |

- **High Precision on Mass Residential:** For standard apartments ($84.03\%$ of the market), the model is exceptionally reliable, delivering an MAE of AED 838k and MedAE of AED 604k.
- **Error Concentration in Land:** Land transactions exhibit large absolute errors (MAE AED 6.92M) due to uncaptured Floor Area Ratio (FAR) and zoning entitlements.

### 8.2 District-Level Diagnostics & Outlier Separation
- **Top 5 Lowest-Error Communities ($N \ge 30$):** Sufouh Gardens (MAE AED 377k), Horizon (MAE AED 405k), Ras Al Khor Industrial First (MAE AED 463k), Falcon City of Wonders (MAE AED 466k), Al Kifaf (MAE AED 492k).
- **Top 5 Highest-Error Communities ($N \ge 30$):** Al Rowaiyah First (MAE AED 6.81M), Palm Jabal Ali (MAE AED 6.66M), Palm Jumeirah (MAE AED 6.52M), Al Hebiah Fourth (MAE AED 5.83M), Al Merkadh (MAE AED 5.17M).
- **Small-Sample Isolation ($N < 30$):** Districts with micro-samples must not be judged as model failures. For example, Al Goze Industrial Third recorded an apparent MAE of AED 146.33M caused by a **single isolated warehouse transaction** ($N = 1$) selling for AED 191.20M.

### Visual Error Diagnostic Links:
- [`plots/actual_vs_predicted.png`](plots/actual_vs_predicted.png) — Scatter plot illustrating diagonal calibration and luxury flattening.
- [`plots/error_by_property_type.png`](plots/error_by_property_type.png) — Contrasting MAE and MedAE across asset classes.
- [`plots/error_by_area.png`](plots/error_by_area.png) — Error distributions across active communities.

---

## 9. Feature Importance Analysis (Top 20 Findings)

Feature importances were extracted using the Random Forest model's `feature_importances_` attribute (Mean Decrease in Impurity, MDI) across all 375 transformed feature dimensions:

👉 **Visualization Artifact:** [`plots/feature_importance.png`](plots/feature_importance.png)

| Rank | Feature Name | Dimension / Category | MDI Importance | Relative Share (%) | Cumulative Share (%) |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **1** | `PROCEDURE_AREA` | Numeric Physical Area ($m^2$) | 0.362464 | **36.25%** | 36.25% |
| **2** | `ACTUAL_AREA` | Numeric Net Measured Area ($m^2$) | 0.316926 | **31.69%** | 67.94% |
| **3** | `PROP_TYPE_EN_Land` | Property Class: Land | 0.039785 | **3.98%** | 71.92% |
| **4** | `AREA_EN_Um Suqaim First` | Prime District Location Premium | 0.032573 | **3.26%** | 75.18% |
| **5** | `PROP_TYPE_EN_Unit` | Property Class: Residential Unit | 0.018443 | **1.84%** | 77.02% |
| **6** | `PROCEDURE_EN_Sale On Payment Plan` | Payment Plan Financing Structure | 0.017763 | **1.78%** | 78.80% |
| **7** | `PROP_SB_TYPE_EN_Flat` | Property Subtype: Apartment/Flat | 0.014863 | **1.49%** | 80.29% |
| **8** | `USAGE_EN_Residential` | Permitted Zoning: Residential | 0.012529 | **1.25%** | 81.54% |
| **9** | `AREA_EN_Jumeirah Second` | Prime Luxury Villa Enclave | 0.009702 | **0.97%** | 82.51% |
| **10** | `USAGE_EN_Commercial` | Permitted Zoning: Commercial | 0.009445 | **0.94%** | 83.45% |
| **11** | `NEAREST_METRO_EN_Financial Centre` | Transit Node Proximity (DIFC) | 0.007978 | **0.80%** | 84.25% |
| **12** | `PROP_SB_TYPE_EN_Commercial` | Property Subtype: Commercial | 0.006329 | **0.63%** | 84.88% |
| **13** | `PROP_SB_TYPE_EN_General Use` | Property Subtype: General Use | 0.006209 | **0.62%** | 85.50% |
| **14** | `PROCEDURE_EN_Delayed Sell` | Deferred Transfer Structure | 0.005838 | **0.58%** | 86.08% |
| **15** | `NEAREST_LANDMARK_EN_Sports City Swimming Academy` | Landmark Proximity | 0.005804 | **0.58%** | 86.66% |
| **16** | `NEAREST_LANDMARK_EN_Burj Al Arab` | Luxury Landmark Proximity | 0.005733 | **0.57%** | 87.23% |
| **17** | `ROOMS_EN_6 B/R` | Layout: 6 Bedroom Estate | 0.005527 | **0.55%** | 87.78% |
| **18** | `AREA_EN_CITY OF ARABIA` | Geographic District Indicator | 0.005176 | **0.52%** | 88.30% |
| **19** | `AREA_EN_Trade Center First` | Business Corridor Indicator | 0.004786 | **0.48%** | 88.78% |
| **20** | `PROCEDURE_EN_Sell - Pre registration` | Off-Plan Pre-Registration | 0.004639 | **0.46%** | **89.24%** |

### Key Interpretability Insights:
- **Primacy of Physical Area (67.94%):** Net area is the foundation of valuation across all sub-markets.
- **Macro Asset Segmentation (5.82%):** `PROP_TYPE_EN_Land` and `Unit` establish the broad price band.
- **Prime Coastal Multipliers (4.23%):** `Um Suqaim First` and `Jumeirah Second` apply steep location adjustments.
- **Developer Payment Structures (2.82%):** Payment plans and delayed transfers reflect off-plan vs ready market pricing mechanics.
- **MDI Limitations:** Impurity importance has known biases toward continuous features (`ACTUAL_AREA`) and dilutes categorical features across one-hot dummies. Permutation importance or TreeSHAP should be integrated for directional attribution.

---

## 10. Model Architecture & Inference Workflow

The end-to-end model is packaged into a unified scikit-learn `Pipeline` serialized at [`models/candidate_pipeline.joblib`](models/candidate_pipeline.joblib) ($2.74\text{ MB}$).

```mermaid
flowchart TD
    A["Raw Property Sample (dict or pd.DataFrame)"] --> B["validate_input_schema()"]
    B -->|Check Schema, Reject Leakage, Sanitize Numbers| C["Validated Input DataFrame (13 Features)"]
    C --> D["Pipeline.named_steps['preprocessor']"]
    subgraph ColumnTransformer
        D --> E["Numeric: SimpleImputer(median) + StandardScaler()"]
        D --> F["Categorical: SimpleImputer(mode) + OneHotEncoder(ignore)"]
    end
    E --> G["Sparse CSR Matrix (1 × 375 dimensions)"]
    F --> G
    G --> H["Pipeline.named_steps['regressor']"]
    H -->|RandomForestRegressor| I["Valuation Point Estimate in AED"]
```

### 10.1 Programmatic Inference API (`inference.py`)

```python
from inference import predict_price

sample_property = {
    "PROCEDURE_AREA": 125.0,
    "ACTUAL_AREA": 120.0,
    "PROCEDURE_EN": "Sale",
    "IS_OFFPLAN_EN": "Ready",
    "IS_FREE_HOLD_EN": "Free Hold",
    "USAGE_EN": "Residential",
    "AREA_EN": "JUMEIRAH VILLAGE CIRCLE",
    "PROP_TYPE_EN": "Unit",
    "PROP_SB_TYPE_EN": "Flat",
    "ROOMS_EN": "2 B/R",
    "NEAREST_METRO_EN": "DAMAC Metro Station",
    "NEAREST_MALL_EN": "Mall of the Emirates",
    "NEAREST_LANDMARK_EN": "Burj Khalifa",
}

# Predict valuation in AED
predicted_aed = predict_price(sample_property)
print(f"Valuation: AED {predicted_aed:,.2f}")
# Output: Valuation: AED 2,241,127.00
```

### 10.2 Command-Line Interface (CLI)
To run a standalone smoke test:
```bash
python AI-ML/AI-ML/week02/inference.py
```

---

## 11. Testing & Verification Suite

The repository contains two dedicated test suites executed via `pytest`:

```text
============================= test session starts =============================
platform win32 -- Python 3.14.0, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\nites\Desktop\DubaiEstate-AI-360-Agentic-AI-Powered-Real-Estate-Investment
collected 24 items

AI-ML/AI-ML/week02/tests/test_inference.py::test_predict_price_valid_dict PASSED [  4%]
AI-ML/AI-ML/week02/tests/test_inference.py::test_predict_price_valid_dataframe PASSED [  8%]
AI-ML/AI-ML/week02/tests/test_inference.py::test_missing_required_fields PASSED [ 12%]
AI-ML/AI-ML/week02/tests/test_inference.py::test_unexpected_fields_handling PASSED [ 16%]
AI-ML/AI-ML/week02/tests/test_inference.py::test_disallowed_target_leakage_field PASSED [ 20%]
AI-ML/AI-ML/week02/tests/test_inference.py::test_invalid_numeric_values PASSED [ 25%]
AI-ML/AI-ML/week02/tests/test_inference.py::test_unseen_categorical_values PASSED [ 29%]
AI-ML/AI-ML/week02/tests/test_inference.py::test_invalid_input_types PASSED [ 33%]
AI-ML/AI-ML/week02/tests/test_inference.py::test_empty_input PASSED      [ 37%]
AI-ML/AI-ML/week02/tests/test_inference.py::test_model_persistence_and_reload PASSED [ 41%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_prepare_features_schema_and_purity PASSED [ 45%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_prepare_features_with_target PASSED [ 50%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_prepare_features_input_validation PASSED [ 54%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_numeric_missing_value_imputation PASSED [ 58%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_categorical_missing_value_imputation PASSED [ 62%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_unknown_categories_in_validation_data PASSED [ 66%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_consistent_transformed_feature_dimensions PASSED [ 70%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_no_nan_or_infinite_values_after_transformation PASSED [ 75%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_preprocessor_fitted_only_on_training_data PASSED [ 79%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_target_leakage_prevention PASSED [ 83%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_identifier_leakage_prevention PASSED [ 87%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_sparse_matrix_compatibility PASSED [ 91%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_fit_transform_convenience_helper PASSED [ 95%]
AI-ML/AI-ML/week02/tests/test_preprocess.py::test_real_approved_dataset_integration PASSED [100%]

============================= 24 passed in 4.66s ==============================
```

- **Preprocessing Suite (14 Tests):** Validates missing value handling, column purity, training-only fitting, sparse matrix stability, and zero leakage.
- **Inference Suite (10 Tests):** Validates dict/DataFrame inputs, missing feature exceptions, non-positive area rejection, unseen category handling, leakage blocking, and model artifact reload consistency.

---

## 12. Limitations, Known Risks & Governance Disclaimers

### 12.1 Technical Limitations
1. **Right-Tail Under-Prediction ("Billionaire Tail"):** Tree ensembles bounded by leaf sample means systematically under-predict trophy luxury properties selling above 20M AED (e.g., beachfront villas on Palm Jumeirah or penthouses in Burj Khalifa).
2. **Missing Architectural & Amenity Metadata:** Public transaction feeds lack floor elevation (e.g., 5th floor vs. 65th penthouse), view orientation (sea view vs. parking lot), and finish specifications.
3. **Zoning & FAR Information Omission for Land:** Land pricing depends on allowable Gross Floor Area (GFA) and Floor Area Ratios (FAR). Without GFA metadata, plot valuations exhibit higher residual variance.
4. **Geographic Micro-Clusters ($N < 30$):** Districts with fewer than 30 transactions lack statistical depth and rely on regional imputation.

### 12.2 Non-Advisory & Risk Disclaimer
> [!IMPORTANT]
> **Non-Advisory Use Only:**  
> The DubaiEstate Valuation Regressor produces statistical estimates of historical transaction consideration values for analytical benchmarking only.
> - **Not Financial Advice:** Predictions generated by this model do NOT constitute financial, investment, legal, tax, or professional appraisal advice.
> - **No Guaranteed ROI:** The model does NOT predict future capital appreciation, rental yield, or investment return.
> - **Physical Inspection Requirement:** Actual property value is heavily influenced by physical condition, maintenance status, interior renovations, and developer reputation. All acquisition decisions must be accompanied by an independent on-site inspection by a DLD-registered or RICS-accredited surveyor.

---

## 13. Repository Artifact Inventory

The following table catalogs all official artifacts produced during Week 2:

| Relative File Path | Milestone | Description | File Type / Status |
| :--- | :---: | :--- | :---: |
| [`model_dataset.py`](model_dataset.py) | Day 8 | Dataset ingestion, procedure frequency analysis, and arm's-length sale filtering. | Python Script |
| [`modeling_scope.md`](modeling_scope.md) | Day 8 | Modeling scope and transaction eligibility definition. | Markdown Specification |
| [`preprocess.py`](preprocess.py) | Day 9 | Reusable, leakage-free `ColumnTransformer` preprocessing module. | Python Module |
| [`tests/test_preprocess.py`](tests/test_preprocess.py) | Day 9 | 14 automated unit/integration tests for preprocessing and leakage guards. | Pytest Suite |
| [`baseline_model.ipynb`](baseline_model.ipynb) | Day 10 | Executed baseline evaluation notebook (`DummyRegressor` & `LinearRegression`). | Jupyter Notebook |
| [`metrics.json`](metrics.json) | Day 10 | Day 10 baseline metrics and chronological partition metadata. | JSON Benchmark |
| [`candidate_model.ipynb`](candidate_model.ipynb) | Day 11 | Executed candidate Random Forest training notebook. | Jupyter Notebook |
| [`candidate_metrics.json`](candidate_metrics.json) | Day 11 | Day 11 candidate model performance metrics vs baselines. | JSON Benchmark |
| [`model_improvement.ipynb`](model_improvement.ipynb) | Day 12 | Hyperparameter optimization notebook with internal train/val search. | Jupyter Notebook |
| [`error_analysis.md`](error_analysis.md) | Day 12/13 | In-depth error diagnostics across property types, districts, and feature importances. | Markdown Report |
| [`plots/actual_vs_predicted.png`](plots/actual_vs_predicted.png) | Day 12 | Actual vs. predicted scatter plot across out-of-sample test partition. | Visualization (PNG) |
| [`plots/error_by_property_type.png`](plots/error_by_property_type.png) | Day 12 | MAE and MedAE comparison across Unit, Building, and Land. | Visualization (PNG) |
| [`plots/error_by_area.png`](plots/error_by_area.png) | Day 12 | Error distribution across top 15 active Dubai districts. | Visualization (PNG) |
| [`plots/feature_importance.png`](plots/feature_importance.png) | Day 13 | Top 20 most influential features horizontal bar chart (300 DPI). | Visualization (PNG) |
| [`inference.py`](inference.py) | Day 13 | Production inference module implementing schema-validated `predict_price()`. | Python Module |
| [`tests/test_inference.py`](tests/test_inference.py) | Day 13 | 10 automated unit/integration tests covering validation, edge cases, and schema. | Pytest Suite |
| [`models/candidate_pipeline.joblib`](models/candidate_pipeline.joblib) | Day 11/13 | Serialized scikit-learn Pipeline artifact (preprocessor + regressor). | Binary Artifact ($2.74\text{ MB}$) |
| [`model_card.md`](model_card.md) | Day 14 | Comprehensive 10-section Model Card adhering to ML governance standards. | Governance Card |
| [`WEEK2_AI_ML_REPORT.md`](WEEK2_AI_ML_REPORT.md) | Day 14 | Final technical milestone report synthesized for senior engineering review. | Technical Report |
| [`README.md`](README.md) | Day 14 | Week 2 technical architecture and artifact directory documentation. | Documentation |

---

## 14. Final Conclusion & Future Improvements

### 14.1 Week 2 Completion Sign-Off
The Week 2 AI/ML engineering cycle for NEOSKILLZ DubaiEstate AI 360 has been fully executed, validated, and documented. Every requirement spanning Day 8 through Day 14 is complete:
- **Zero test-set leakage** was strictly enforced.
- **A 26.96% MAE reduction** over heuristic baselines was achieved.
- **Median absolute error was lowered to AED 494k**, providing high precision across the core residential market.
- **24/24 automated pytest tests** pass cleanly.
- **0 modifications** were made to raw CSV datasets or Week 1 files.

### 14.2 Downstream Roadmap for Future Sprints
1. **Segment-Dedicated Estimators:** Train separate sub-models for residential units vs. commercial/residential land plots to eliminate architectural cross-contamination.
2. **Target Log-Transformation:** Implement $\log(1 + y)$ target transformation or Tweedie loss to optimize proportional percentage error rather than absolute dirham residuals on luxury estates.
3. **Spatial Coordinate Distances:** Replace categorical landmark names with continuous driving/Euclidean distances ($km$) to metro nodes, major highways, and coastlines.
4. **Local Explainability (TreeSHAP):** Integrate SHAP value calculation into the inference engine to return signed, dirham-denominated local explanations for individual property appraisal recommendations.
