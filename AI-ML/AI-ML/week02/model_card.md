# Model Card: DubaiEstate AI 360 Valuation Regressor

**Model Name:** DubaiEstate Random Forest Valuation Pipeline v1.0  
**Project:** NEOSKILLZ DubaiEstate AI 360 – Agentic AI-Powered Real Estate Investment  
**Intern / Contributor:** Nitesh Kumar Barnwal  
**Company:** NEOSKILLZ  
**Domain:** Artificial Intelligence & Machine Learning (AI-ML)  
**Artifact Path:** [`AI-ML/AI-ML/week02/models/candidate_pipeline.joblib`](models/candidate_pipeline.joblib)  
**Date of Release:** November 2026  
**License / Access:** Internal NEOSKILLZ Project Use  

---

## 1. Model Overview

### 1.1 Purpose & Objective
The **DubaiEstate Valuation Regressor** is an automated valuation model (AVM) engineered to predict open-market transaction sale prices (`TRANS_VALUE`) in United Arab Emirates Dirham (AED) for properties registered across the Emirate of Dubai. The model acts as the core predictive engine for downstream autonomous investment screening agents.

### 1.2 Target Variable
- **Target Name:** `TRANS_VALUE`
- **Units:** United Arab Emirates Dirham (AED)
- **Nature:** Continuous positive real number ($y > 0$).
- **Definition:** Official registered deed transfer consideration value recorded by the Dubai Land Department (DLD).

### 1.3 Intended Users
- **Autonomous Investment Agents:** For programmatic screening and automated yield ranking.
- **Real Estate Analysts & Portfolio Managers:** For rapid fair-value benchmarking against asking prices.
- **Retail Buyers & Investors:** As a quantitative baseline prior to formal appraisal.

---

## 2. Dataset Description

### 2.1 Primary Data Sources
The model is trained on official transaction records partitioned across two source files:
- `DataSets/dubai_transactions_2026_part_1.csv`
- `DataSets/dubai_transactions_2026_part_2.csv`
- **Total Ingested Volume:** 134,185 raw transaction records.

### 2.2 Eligible Population Filtering (Day 8 Implementation)
To eliminate non-market transfers (e.g., family gifts, mortgages, inheritance registrations, and cancellations), the dataset is filtered using regular expression matching on the procedure name (`PROCEDURE_EN` containing `sell` or `sale`, case-insensitive) and strictly positive valuation:
- **Eligible Arm's-Length Sales:** 131,283 records ($97.84\%$ population retention).
- **Excluded Procedures:** 2,902 non-sale transfers (mortgages, gifts, pre-registration grants).

### 2.3 Feature Whitelist (13 Approved Input Features)
The model consumes strictly approved, leakage-free features:

| Feature Name | Type | Description | Cardinality / Distribution |
| :--- | :---: | :--- | :--- |
| `PROCEDURE_AREA` | Numeric | Legal procedure land/unit area ($m^2$) | Continuous ($> 0$) |
| `ACTUAL_AREA` | Numeric | Net measured physical area ($m^2$) | Continuous ($> 0$) |
| `PROCEDURE_EN` | Categorical | Specific transaction legal form | 4 categories (e.g., *Sell, Sale*) |
| `IS_OFFPLAN_EN` | Categorical | Construction status indicator | 2 categories (*Off-Plan, Ready*) |
| `IS_FREE_HOLD_EN` | Categorical | Foreign ownership entitlement | 2 categories (*Free Hold, Non Free Hold*) |
| `USAGE_EN` | Categorical | Permitted property zoning classification | 4 categories (*Residential, Commercial, etc.*) |
| `AREA_EN` | Categorical | Official Dubai district / master community | 148 distinct registered areas |
| `PROP_TYPE_EN` | Categorical | Legal property class | 3 categories (*Unit, Building, Land*) |
| `PROP_SB_TYPE_EN` | Categorical | Architectural subtype | 23 categories (*Flat, Villa, Office, etc.*) |
| `ROOMS_EN` | Categorical | Bedroom configuration | 14 categories (*1 B/R, 2 B/R, Studio, etc.*) |
| `NEAREST_METRO_EN` | Categorical | Nearest Dubai Metro transit node | 61 metro stations |
| `NEAREST_MALL_EN` | Categorical | Nearest regional shopping destination | 32 retail centers |
| `NEAREST_LANDMARK_EN`| Categorical | Closest municipal landmark / focal point | 17 major landmarks |

---

## 3. Model Architecture & Pipeline Specification

The entire end-to-end model is packaged into a unified scikit-learn `Pipeline` serialized in `AI-ML/AI-ML/week02/models/candidate_pipeline.joblib` (2.74 MB).

```mermaid
flowchart LR
    A["Raw Feature Input (13 Features)"] --> B["ColumnTransformer Preprocessor"]
    subgraph Preprocessing ["Leakage-Free Preprocessing"]
        B --> C["Numeric Pipeline: SimpleImputer(median) + StandardScaler"]
        B --> D["Categorical Pipeline: SimpleImputer(most_frequent) + OneHotEncoder(ignore)"]
    end
    C --> E["Sparse CSR Matrix (375 Dimensions)"]
    D --> E
    E --> F["RandomForestRegressor (n=100, depth=12, min_leaf=5)"]
    F --> G["Predicted Valuation in AED"]
```

### 3.1 Preprocessing Details (`preprocess.py`)
- **Numeric Pipeline:**
  1. `SimpleImputer(strategy='median')`: Imputes missing land/unit area values based on training medians.
  2. `StandardScaler()`: Normalizes numeric inputs to zero mean and unit variance.
- **Categorical Pipeline:**
  1. `SimpleImputer(strategy='most_frequent')`: Imputes missing categories using modal training values.
  2. `OneHotEncoder(handle_unknown='ignore', sparse_output=True)`: Encodes high-cardinality features into binary indicators while gracefully projecting unseen categories to all-zero vectors.
- **Output Representation:** `scipy.sparse.csr_matrix` (375 transformed feature dimensions), ensuring memory footprint remains below 50 MB during full batch operations.

### 3.2 Candidate Estimator Hyperparameters
- **Algorithm:** `sklearn.ensemble.RandomForestRegressor`
- `n_estimators`: 100 decision trees
- `max_depth`: 12 (limits leaf tree depth to prevent extreme value memorization)
- `min_samples_leaf`: 5 (prevents overfitting to single luxury transaction outliers)
- `max_features`: `'sqrt'` ($\approx \sqrt{375} \approx 19$ features evaluated per split, ensuring decorrelation)
- `random_state`: 42 (guarantees deterministic execution across environments)

---

## 4. Model Performance & Benchmark Comparison

### 4.1 Evaluation Methodology
The model was evaluated against an **untouched out-of-sample test partition** ($N = 26,257$ transactions; August 18, 2026 to October 29, 2026), established via chronological split ($80\%$ Train / $20\%$ Test) to mirror realistic production deployment.

### 4.2 Benchmark Model Comparison Table

| Model Architecture | Parameter / Strategy | Test MAE (AED) | Test RMSE (AED) | Test MedAE (AED) | Out-of-Sample $R^2$ | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **DummyRegressor (Median)** | Constant: 1.45M AED | 1,884,136.43 | 9,815,454.11 | 850,000.00 | -0.0173 | Day 10 Baseline |
| **DummyRegressor (Mean)** | Constant: 3.14M AED | 2,547,931.28 | 9,739,962.56 | 1,938,531.77 | -0.0017 | Day 10 Baseline |
| **LinearRegression (OLS)** | Standard OLS ($d=375$) | 32,295,767.40 | 184,340,582.93 | 4,923,100.12 | -351.48 | Day 10 Baseline |
| **RandomForestRegressor** | Candidate Model | **1,455,828.87** | **8,501,841.09** | **641,632.56** | **0.2367** | **Candidate Champion** |

### 4.3 Key Performance Takeaways
- **22.73% MAE Improvement** over the naive median baseline (reducing average error by AED 428,307 per transaction).
- **95.49% MAE Improvement** over unregularized Ordinary Least Squares (OLS), which collapsed due to collinearity across sparse one-hot dummy columns.
- **MedAE of AED 641,632.56**: Demonstrates that for half of all Dubai transactions, the model estimates market price within ~641k AED.

### 4.4 Segment-Level Diagnostics (Day 12 Analysis)

| Segment (`PROP_TYPE_EN`) | Test Count ($N$) | Mean Actual Price (AED) | MAE (AED) | MedAE (AED) | RMSE (AED) | $R^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Unit`** (Apartments / Flatted Villas) | 22,064 ($84.03\%$) | 1,819,132.30 | **838,617.13** | **604,879.52** | 6,392,153.97 | 0.1016 |
| **`Building`** (Whole Residential/Comm) | 1,739 ($6.62\%$) | 4,646,950.07 | **1,580,433.58** | **814,222.52** | 17,195,927.60 | 0.1424 |
| **`Land`** (Commercial & Residential Plots)| 2,454 ($9.35\%$) | 9,575,926.69 | **6,916,901.52** | **4,453,986.07** | 14,016,828.93 | 0.3518 |

---

## 5. Feature Leakage Safeguards

To ensure absolute integrity and compliance with senior engineering standards, multiple rigorous leakage defenses are enforced:

1. **Strict Target Exclusion:**
   - `TRANS_VALUE` is strictly excluded from feature extraction.
   - Both `prepare_features` and `validate_input_schema` actively inspect input data and raise a `ValueError` if `TRANS_VALUE` is present.
2. **Identifier & Post-Registration Variable Pruning:**
   - `TRANSACTION_NUMBER` is blocked from model features to prevent memorization of administrative issuance order.
   - Non-predictive zero-variance columns (`GROUP_EN`, `TOTAL_BUYER`, `TOTAL_SELLER`) and high-sparsity identifiers (`MASTER_PROJECT_EN`, `PROJECT_EN`) are pruned.
3. **Chronological Train/Test Partitioning:**
   - Data is split strictly along the timeline using `INSTANCE_DATE`. Future transactions ($N = 26,257$) were held out and never seen during training or parameter tuning.
4. **Training-Only Preprocessor Fitting:**
   - Imputer medians, category dictionaries, and scaler parameters are fitted strictly on the $105,026$ training records. Test data is strictly transformed using the frozen preprocessor.

---

## 6. Inference Instructions & Quickstart

The module `AI-ML/AI-ML/week02/inference.py` provides the canonical entry point `predict_price()`.

### 6.1 Programmatic Python Usage

```python
from inference import predict_price

# 1. Single property record input (dict)
property_sample = {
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

# 2. Generate valuation estimate in AED
predicted_val = predict_price(property_sample)
print(f"Valuation: AED {predicted_val:,.2f}")
# Output: Valuation: AED 1,489,520.45 (or similar model prediction in AED)
```

### 6.2 Batch DataFrame Inference

```python
import pandas as pd
from inference import predict_price

batch_df = pd.DataFrame([property_sample, property_sample])
batch_predictions = predict_price(batch_df)
print("Batch valuations (AED):", batch_predictions)
```

### 6.3 Command-Line Interface (CLI)
To run an instant inference smoke test from the project root:

```bash
python AI-ML/AI-ML/week02/inference.py
```

---

## 7. Model Limitations

1. **Extreme Luxury Right Tail ("Billionaire Tail"):**
   - Decision trees bounded by leaf averaging systematically under-predict trophy luxury properties selling above 20M AED (e.g., beachfront villas on Palm Jumeirah or penthouses in Burj Khalifa).
2. **Missing Floor & View Metadata:**
   - The DLD public transactions feed does not capture floor elevation (e.g., 5th floor vs. 65th penthouse) or view orientation (sea view vs. parking lot), which command large price differentials.
3. **Commercial & Land Zoning Complexity:**
   - Land valuations depend on Gross Floor Area (GFA) allowances and Floor Area Ratios (FAR). Without GFA metadata, raw land area introduces higher valuation variance.
4. **Geographic Micro-Clusters ($N < 30$):**
   - Districts with fewer than 30 transactions lack sufficient statistical depth and rely on regional imputation.

---

## 8. Non-Advisory & Risk Disclaimer

> [!IMPORTANT]
> **Non-Advisory Use Only:**
> The DubaiEstate Valuation Regressor produces statistical estimates of historical transaction consideration values for analytical benchmarking only.
> 
> - **Not Financial Advice:** Predictions generated by this model do NOT constitute financial, investment, legal, tax, or professional valuation advice.
> - **No Guaranteed ROI:** The model does NOT predict future capital appreciation, rental yield, or investment return.
> - **Physical Inspection Requirement:** Actual property value is heavily influenced by physical condition, maintenance status, interior renovations, and developer reputation. All acquisition decisions must be accompanied by an independent on-site inspection by a DLD-registered or RICS-accredited surveyor.

---

## 9. Reproducibility & Verification

To replicate the entire Week 2 pipeline from scratch, execute the following commands in sequence:

```bash
# 1. Verify Dataset & Procedure Analysis (Day 8)
python AI-ML/AI-ML/week02/model_dataset.py

# 2. Run Preprocessing Pipeline Unit Tests (Day 9)
pytest AI-ML/AI-ML/week02/tests/test_preprocess.py -v

# 3. Run Inference Module Tests (Day 13)
pytest AI-ML/AI-ML/week02/tests/test_inference.py -v

# 4. Run Complete Test Suite
pytest AI-ML/AI-ML/week02/tests/ -v

# 5. Execute Inference Smoke Test
python AI-ML/AI-ML/week02/inference.py
```

---

## 10. Future Improvements & Roadmap

1. **Segmented Sub-Models by Property Class:**
   - Train dedicated sub-models for `Unit` (residential apartments) vs. `Land` (plots) vs. `Building` (commercial/residential blocks) to capture distinct pricing mechanics.
2. **Target Log-Transformation:**
   - Train on $\log(1 + y)$ or utilize a Tweedie/Poisson loss function to penalize relative percentage error rather than absolute dirham residuals.
3. **Spatial Feature Enrichment:**
   - Integrate Euclidean / driving distance coordinates ($x, y$) to metro stations and coastlines rather than nearest landmark name categories.
4. **Automated Drift & Monitoring Pipeline:**
   - Implement Population Stability Index (PSI) and Concept Drift triggers to retrain the pipeline as quarterly DLD transaction releases become available.
