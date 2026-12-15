# Week 3 – Day 15: Baseline Model & Leakage Verification Review

**Project:** DubaiEstate AI 360 – Agentic AI Powered Real Estate Investment  
**Company:** NEOSKILLZ  
**Intern:** Nitesh Kumar Barnwal  
**Domain:** Artificial Intelligence & Machine Learning (AI/ML)  
**Branch:** `feature/week03-aiml-day15-16-nitesh`  
**Milestone:** Week 3 – Day 15: Review Model Baseline  
**Review Scope:** Read-only verification of Week 2 (`AI-ML/AI-ML/week02/`) deliverables against raw datasets (`DataSets/`), code, metrics JSONs, notebooks, and serialized pipeline artifacts.

---

## 1. Executive Summary

This Day 15 review audits the completed Week 2 Automated Valuation Model (AVM) baseline and candidate models prior to safe cross-validated hyperparameter tuning on Day 16. All claims from Week 2 documentation (`model_card.md`, `modeling_scope.md`, `WEEK2_AI_ML_REPORT.md`) were independently verified against executable source code (`model_dataset.py`, `preprocess.py`, `inference.py`), persisted metrics (`metrics.json`, `candidate_metrics.json`), Week 2 notebooks (`baseline_model.ipynb`, `candidate_model.ipynb`, `model_improvement.ipynb`), and the serialized pipeline (`models/candidate_pipeline.joblib`).

### Key Audit Verdicts
- **Dataset & Sale-Only Target:** Confirmed. `134,185` raw DLD records filter cleanly to `131,283` eligible arm's-length sale records (`PROCEDURE_EN` matching `r"\bsell\b|\bsale\b"` and `TRANS_VALUE > 0`), with `TRANS_VALUE` in AED and zero missing target values.
- **Baseline & Candidate Benchmarks:** Confirmed on an identical chronological 80/20 split (`105,026` train / `26,257` test). The Day 11 `RandomForestRegressor` (`max_depth=12`) reduces Test MAE by **22.73%** vs. `DummyRegressor(strategy="median")` (`AED 1,455,828.87` vs. `AED 1,884,136.43`). The Day 12 `model_improvement.ipynb` configuration (`max_depth=16`) further lowers Test MAE to `AED 1,376,249.58` (**+26.96%** vs. Dummy), though Test RMSE increases slightly (`AED 8,713,268.40` vs. `AED 8,501,841.09`).
- **Leakage Controls:** Target (`TRANS_VALUE`) and identifier (`TRANSACTION_NUMBER`) exclusion guards are strictly enforced in both `preprocess.py` and `inference.py`. However, **prediction-time availability caveats** exist for `PROCEDURE_EN` (registration/financing subtype known at deed filing) and `PROCEDURE_AREA` (versus `ACTUAL_AREA`).
- **Held-Out Split Integrity:** Confirmed chronological 80/20 split on `INSTANCE_DATE` with zero timestamp overlap (`2026-08-18 14:17:11` max train vs. `2026-08-18 14:17:25` min test). Day 11 tuning did not touch test data; Day 12 used a single internal 80/20 chronological split within `train_df` (`84,020` / `21,006`), motivating **training-only multi-fold cross-validation** on Day 16.
- **Documentation & Artifact Discrepancies Observed:**
  1. `week02/modeling_scope.md` is currently empty (0 bytes).
  2. `models/candidate_pipeline.joblib` holds the **Day 11** model (`max_depth=12`), not the Day 12 `max_depth=16` model (which was trained in-memory in `model_improvement.ipynb` without persisting a new `.joblib` or `.json` file).
  3. `week02/model_card.md` lists outdated feature category counts (`AREA_EN`: 148 vs. actual 253 eligible / 245 train; `NEAREST_MALL_EN`: 32 vs. actual 5; `PROCEDURE_EN`: 4 vs. actual 9) and only documents Day 11 metrics.
  4. `WEEK2_AI_ML_REPORT.md` Section 4.3 reports training-set median/mean (`1,450,000` / `3,138,378.77`) as overall dataset statistics, whereas actual eligible (`131,283`) values span `AED 163.35` to `AED 3,130,254,657.13` (median `AED 1,426,929.00`, mean `AED 3,056,976.71`).

---

## 2. Dataset and Sale-Only Target

### 2.1 Source Ingestion (`week02/model_dataset.py`)
`load_transactions()` reads two immutable CSV files from `DataSets/`:
- `DataSets/dubai_transactions_2026_part_1.csv`: `127,000` rows, `22` columns
- `DataSets/dubai_transactions_2026_part_2.csv`: `7,185` rows, `22` columns
- **Combined Raw Volume:** `134,185` records × `22` columns (all rows have `GROUP_EN == "Sales"`).

### 2.2 Sale-Only Eligibility Filter (`week02/preprocess.py` → `get_candidate_sales()`)
Programmatic inspection confirms `get_candidate_sales(raw_df)` applies two conditions:
1. **Procedure Regex Filter:** `PROCEDURE_EN` (cast to `"string"`) matches `r"\bsell\b|\bsale\b"` (`case=False, na=False`).
2. **Positive Target Filter:** `pd.to_numeric(TRANS_VALUE, errors="coerce") > 0`.

Verified record counts:
- **Eligible Sale Records:** **`131,283`** (`97.84%` retention)
- **Excluded Records:** **`2,902`** (`2.16%`), comprising:
  - `Development Registration Pre-Registration`: `2,015`
  - `Lease to Own Registration`: `489`
  - `Development Registration`: `318`
  - `Delayed Development`: `75`
  - `Lease to Own Registration Pre-Registration`: `3`
  - `Lease to Own on Development Registration`: `2`

Breakdown of the `131,283` eligible `PROCEDURE_EN` categories:
- `Sell - Pre registration`: `88,475`
- `Sale`: `32,078`
- `Delayed Sell`: `9,473`
- `Sell Development`: `862`
- `Sale On Payment Plan`: `303`
- `Delayed Sell Lease to Own Registration`: `48`
- `Sell Development - Pre Registration`: `33`
- `Adding Land By Sell`: `7`
- `Delayed Sell Development`: `4`

### 2.3 Target Definition (`TRANS_VALUE`)
- **Column:** `TRANS_VALUE` (continuous real estate transaction price in **UAE Dirhams, AED**).
- **Missing Values:** `0` missing / `0` non-positive values in the `131,283` eligible subset.
- **Verified Distribution (All `131,283` Eligible Sales):**
  - Min: `AED 163.35` | Median: `AED 1,426,929.00` | Mean: `AED 3,056,976.71` | Max: `AED 3,130,254,657.13`
- **Verified Distribution (`train_df`, `N = 105,026`):**
  - Min: `AED 163.35` | Median: `AED 1,450,000.00` | Mean: `AED 3,138,378.77` | Max: `AED 3,130,254,657.13`
- **Verified Distribution (`test_df`, `N = 26,257`):**
  - Min: `AED 675.00` | Median: `AED 1,350,000.00` | Mean: `AED 2,731,374.70` | Max: `AED 919,789,428.00`

---

## 3. Existing Model Architecture

Verified across `week02/preprocess.py`, `week02/candidate_model.ipynb`, `week02/inference.py`, and `week02/models/candidate_pipeline.joblib`:

1. **Feature Extraction (`prepare_features`):** Selects strictly the `13` whitelisted input features (`2` numeric + `11` categorical).
2. **Preprocessing (`build_preprocessor(sparse_output=True)`):**
   - **Numeric Branch (`PROCEDURE_AREA`, `ACTUAL_AREA`):** `SimpleImputer(strategy="median")` → `StandardScaler()`.
   - **Categorical Branch (`11` features):** `SimpleImputer(strategy="most_frequent")` → `OneHotEncoder(handle_unknown="ignore", sparse_output=True)`.
   - **Output Matrix:** `scipy.sparse.csr_matrix` with **`375`** transformed feature dimensions when fitted on `train_df` (`N = 105,026`).
3. **Estimator & Persisted Pipeline (`models/candidate_pipeline.joblib`):**
   - Unified `sklearn.pipeline.Pipeline(steps=[("preprocessor", ColumnTransformer), ("regressor", RandomForestRegressor)])`.
   - Direct inspection of `candidate_pipeline.joblib` confirms it stores the **Day 11** `RandomForestRegressor` (`n_estimators=100`, `max_depth=12`, `min_samples_leaf=5`, `max_features="sqrt"`, `random_state=42`, `n_jobs=-1`).
4. **Inference Entry Point (`week02/inference.py`):**
   - `predict_price(sample)` loads and caches `models/candidate_pipeline.joblib`, validates all 13 required features, enforces positive numeric areas, blocks `TRANS_VALUE` / `TRANSACTION_NUMBER`, and returns rounded AED floats.

---

## 4. Baseline Performance

Verified from `week02/metrics.json` and `week02/baseline_model.ipynb` on the chronological 80/20 split (**Train:** `105,026` rows, **Test:** `26,257` rows):

| Baseline Model | Configuration / Constant | Test MAE (AED) | Test RMSE (AED) | Test MedAE (AED) | Test $R^2$ | Source |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`DummyRegressor` (Median)** | `strategy="median"` (`AED 1,450,000.00`) | `1,884,136.43` | `9,815,454.11` | *Not recorded in `metrics.json`* | *Not recorded in `metrics.json`* | `metrics.json` / `baseline_model.ipynb` |
| **`DummyRegressor` (Mean)** | `strategy="mean"` (`AED 3,138,378.77`) | `2,547,931.28` | `9,739,962.56` | *Not recorded* | *Not recorded* | `metrics.json` / `baseline_model.ipynb` |
| **`LinearRegression` (OLS)** | `fit_intercept=True` (`375` sparse cols) | `32,295,767.40` | `184,340,582.93` | *Not recorded in `metrics.json`* | *Not recorded in `metrics.json`* | `metrics.json` / `baseline_model.ipynb` |

**Note on Missing Baseline Metrics:** `metrics.json` and `baseline_model.ipynb` officially record only `MAE` and `RMSE` for the Day 10 baselines (`MedAE` and `$R^2$` are unavailable in `metrics.json`). *(While `model_improvement.ipynb` printed `MedAE = AED 850,000.00` / `$R^2 = -0.0173` for Dummy Median and `MedAE = AED 4,923,100.12` / `$R^2 = -351.48` for OLS in a summary table cell, those figures were not persisted to `metrics.json`.)*

**Baseline Diagnostic:** Unregularized OLS suffers severe variance inflation across sparse one-hot categorical combinations (`MAE = AED 32.30M`), making **`DummyRegressor(strategy="median")` (`MAE = AED 1,884,136.43`, `RMSE = AED 9,815,454.11`)** the primary benchmark to beat.

---

## 5. Candidate Model Performance

Verified from `week02/candidate_metrics.json`, `week02/candidate_model.ipynb`, `week02/model_improvement.ipynb`, and direct execution of `week02/models/candidate_pipeline.joblib` on the identical `26,257`-row test partition:

| Model Milestone | Configuration | Train / Test $N$ | Test MAE (AED) | Test RMSE (AED) | Test MedAE (AED) | Test $R^2$ | MAE Gain vs. Dummy (Median) | RMSE Gain vs. Dummy (Median) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Day 11 Candidate (`candidate_pipeline.joblib`)** | `RF(n_estimators=100, max_depth=12, min_samples_leaf=5, max_features="sqrt")` | `105,026` / `26,257` | `1,455,828.87` | `8,501,841.09` | `641,632.56`* | `0.2367`* | **+22.73%** | **+13.38%** |
| **Day 12 Tuned RF (`model_improvement.ipynb`)** | `RF(n_estimators=100, max_depth=16, min_samples_leaf=5, max_features="sqrt")` | `105,026` / `26,257` | `1,376,249.58` | `8,713,268.40` | `494,107.26` | `0.1983` | **+26.96%** | **+11.23%** |

\* *Note:* `candidate_metrics.json` records only `MAE` (`1,455,828.87`) and `RMSE` (`8,501,841.09`) for the Day 11 Candidate; `MedAE` (`641,632.56`) and `$R^2$` (`0.2367`) were not stored in `candidate_metrics.json` and were verified directly by evaluating `models/candidate_pipeline.joblib` on `test_df`.

### Observations
- Both Random Forest models substantially outperform `DummyRegressor(median)` and `LinearRegression(OLS)` on both MAE and RMSE.
- Increasing `max_depth` from `12` to `16` (with `min_samples_leaf=5`) improved Test MAE by `+5.47%` (`AED 79,579.29` lower average error) and Test MedAE by `+22.99%`, **but slightly degraded Test RMSE** (`AED 8,501,841.09` → `AED 8,713,268.40`) and Test $R^2$ (`0.2367` → `0.1983`), showing a bias-variance trade-off on high-value tail transactions.

---

## 6. Hyperparameter Configuration

### 6.1 Persisted Candidate (`candidate_model.ipynb` & `models/candidate_pipeline.joblib`)
- `n_estimators = 100`
- `max_depth = 12`
- `min_samples_leaf = 5`
- `min_samples_split = 2`
- `max_features = "sqrt"`
- `bootstrap = True`
- `criterion = "squared_error"`
- `random_state = 42`
- `n_jobs = -1`

### 6.2 Day 12 Tuning Search (`model_improvement.ipynb`, 5 manual configs on single 80/20 split of `train_df`)
| Config | `max_depth` | `min_samples_leaf` | `max_features` | `n_estimators` | Val MAE (AED) | Val RMSE (AED) | Val MedAE (AED) | Val $R^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Config 1 (Day 11 Baseline) | `12` | `5` | `"sqrt"` | `100` | `1,251,926.65` | `5,874,738.84` | `693,705.86` | `0.4706` |
| Config 2 | `14` | `4` | `"sqrt"` | `100` | `1,138,821.13` | `6,653,080.77` | `532,104.78` | `0.3210` |
| **Config 3 (Day 12 Selected)** | **`16`** | **`5`** | **`"sqrt"`** | **`100`** | **`1,026,406.13`** | **`5,973,085.21`** | **`437,783.37`** | **`0.4527`** |
| Config 4 | `16` | `2` | `"sqrt"` | `100` | `1,021,902.94` | `6,993,883.08` | `447,885.73` | `0.2497` |
| Config 5 | `20` | `2` | `"sqrt"` | `100` | `884,221.33` | `7,250,194.05` | `348,437.69` | `0.1937` |

*Note:* Config 3 was selected qualitatively in `model_improvement.ipynb` over Config 5 to avoid RMSE inflation when `min_samples_leaf=2`. No multi-fold cross-validation was performed in Week 2.

---

## 7. Leakage Exclusion Review

### 7.1 Target & Identifier Guards (`week02/preprocess.py` & `week02/inference.py`)
- **`TRANS_VALUE` (Target):** Explicitly listed in `EXCLUDED_COLUMNS` (`preprocess.py`) and `DISALLOWED_FIELDS` (`inference.py`). `prepare_features()`, `fit_preprocessor()`, `transform_features()`, and `validate_input_schema()` all raise `ValueError` if `TRANS_VALUE` is present in feature inputs.
- **`TRANSACTION_NUMBER` (Identifier):** Explicitly blocked in the same four functions to prevent post-registration ID memorization.
- **Other Excluded Columns (`EXCLUDED_COLUMNS` in `preprocess.py`):**
  - `INSTANCE_DATE`: Used solely for chronological sorting/splitting, excluded from `X`.
  - `GROUP_EN`: Constant `"Sales"` across all `134,185` rows (zero variance).
  - `TOTAL_BUYER`, `TOTAL_SELLER`: Constant/zero administrative counters.
  - `MASTER_PROJECT_EN`: ~99.6% missingness.
  - `PROJECT_EN`: High cardinality (2,968+ values), prone to variance inflation.
  - `PARKING`: Mixed inconsistent formatting; excluded from baseline.
- **Training-Only Fitting:** `fit_preprocessor()` is called exclusively on `X_train` (or `X_tr_sub` in Day 12); `transform_features()` verifies `check_is_fitted(preprocessor)` and never refits on validation or test data. Week 2 pytest suite (`24/24` tests in `week02/tests/`) explicitly verifies these guards.

### 7.2 Approved 13 Features & Prediction-Time Availability Audit
Inspected `ALL_FEATURES` (`2` numeric, `11` categorical) on all `131,283` eligible records:

| Feature | Type | Missing Count (%) | Unique Values (Eligible) | Prediction-Time Availability & Leakage Assessment |
| :--- | :---: | :---: | :---: | :--- |
| `ACTUAL_AREA` | Numeric | `0` (`0.00%`) | `24,593` | Safe physical property area known prior to sale. |
| `PROCEDURE_AREA` | Numeric | `2` (`0.00%`) | `24,759` | **Watch item:** Legal registered procedure area (highly collinear with `ACTUAL_AREA`); generally known at contract/title stage, though 2 records are null. |
| `PROCEDURE_EN` | Categorical | `0` (`0.00%`) | `9` | **Suspicious / Watch item:** Represents the specific DLD registration/payment procedure (e.g., `Sale On Payment Plan`, `Delayed Sell`, `Sell - Pre registration`). At pre-listing valuation time (before a buyer agrees to a payment plan or deferred transfer), the exact registration subtype may not be finalized or could encode financing terms tied to price. |
| `IS_OFFPLAN_EN` | Categorical | `0` (`0.00%`) | `2` | Safe (Off-Plan vs. Ready status known prior to transaction). |
| `IS_FREE_HOLD_EN` | Categorical | `0` (`0.00%`) | `2` | Safe (Free Hold vs. Non Free Hold legal status). |
| `USAGE_EN` | Categorical | `0` (`0.00%`) | `2` | Safe (Residential vs. Commercial zoning/usage). |
| `AREA_EN` | Categorical | `0` (`0.00%`) | `253` | Safe (Official Dubai district/community). |
| `PROP_TYPE_EN` | Categorical | `0` (`0.00%`) | `3` | Safe (`Unit`, `Building`, `Land`). |
| `PROP_SB_TYPE_EN` | Categorical | `1,590` (`1.21%`) | `30` | Safe (Architectural subtype, e.g., `Flat`, `Villa`). |
| `ROOMS_EN` | Categorical | `14,618` (`11.13%`) | `11` | Safe (Bedroom configuration; missing mainly on `Land`/`Building`). |
| `NEAREST_METRO_EN` | Categorical | `72,422` (`55.16%`) | `54` | Safe spatial proxy, though high missingness (`55.16%`) causes mode imputation to bias missing rows toward the most frequent station. |
| `NEAREST_MALL_EN` | Categorical | `74,134` (`56.47%`) | `5` | Safe spatial proxy; high missingness (`56.47%`) similarly collapses to modal mall. |
| `NEAREST_LANDMARK_EN` | Categorical | `56,317` (`42.90%`) | `13` | Safe spatial proxy; moderate-high missingness (`42.90%`). |

*Summary:* No direct target or post-hoc identifier leakage exists in `ALL_FEATURES`. For downstream production APIs (such as `POST /api/estimate` where a user may not specify `PROCEDURE_EN` or `PROCEDURE_AREA` separately), `PROCEDURE_EN` should be noted as potentially unavailable prior to transaction structuring. (In Day 16, we strictly retain the approved 13-feature schema to ensure apples-to-apples comparison with Week 2.)

---

## 8. Held-Out Split Verification

### 8.1 Modeling Split (`baseline_model.ipynb`, `candidate_model.ipynb`, `model_improvement.ipynb`)
Verified programmatically against `sales_df` (`131,283` rows sorted by `pd.to_datetime(INSTANCE_DATE)`):
- **Split Type:** **Chronological** (`iloc[:split_idx]` / `iloc[split_idx:]` with `split_idx = int(len(sales_df) * 0.80)`), **not random**.
- **Training Partition (`80%`):** `105,026` records (`2026-01-01 16:21:33` to `2026-08-18 14:17:11`).
- **Held-Out Test Partition (`20%`):** `26,257` records (`2026-08-18 14:17:25` to `2026-10-29 13:59:21`).
- **Boundary Separation:** `max(train_date) < min(test_date)` (`14` seconds gap, zero timestamp ties or overlap).
- **Test Isolation:** Neither `baseline_model.ipynb`, `candidate_model.ipynb`, nor `model_improvement.ipynb` used `test_df` for preprocessor fitting or hyperparameter selection.
- **Note on `preprocess.py` `main()`:** The standalone `__main__` demonstration inside `preprocess.py` illustrates a `70% / 15% / 15%` chronological split, whereas all Week 2 modeling notebooks and `metrics.json` use the canonical `80% / 20%` chronological split. Day 16 will preserve the exact `80% / 20%` canonical split (`105,026` / `26,257`).

### 8.2 Week 2 Validation Split (`model_improvement.ipynb`)
- **Validation Strategy:** Single internal chronological split on `train_df` (`80%` sub-train = `84,020` rows [`2026-01-01` to `2026-06-30`]; `20%` validation = `21,006` rows [`2026-06-30` to `2026-08-18`]).
- **Gap Identified:** Tuning relied on a single 21k-row validation window rather than multi-fold cross-validation, leaving hyperparameter selection sensitive to summer-period market mix shifts.

---

## 9. Model Limitations

1. **Right-Tail Luxury & Extreme Outlier Compression:** Decision tree leaf averaging under-predicts trophy estates (`> 20M AED`) and extreme commercial sales (up to `3.13B AED` in train / `919.79M AED` in test), keeping overall Test RMSE near `8.5M–8.7M AED` and $R^2$ around `0.20–0.24`.
2. **Segment Heterogeneity (`Land` vs. `Unit`):** Per `week02/error_analysis.md`, `Unit` (`84.03%` of test) achieves `MAE = AED 838.6k`, whereas `Land` (`9.35%`) exhibits `MAE = AED 6.92M` due to missing zoning/FAR/GFA attributes.
3. **High Missingness in Proximity Features:** `NEAREST_METRO_EN` (`55.16%`), `NEAREST_MALL_EN` (`56.47%`), and `NEAREST_LANDMARK_EN` (`42.90%`) are imputed via global mode (`most_frequent`), injecting artificial homogeneity into developing districts.
4. **Week 2 Documentation / Artifact Sync Gaps:**
   - `modeling_scope.md` is empty (`0` bytes).
   - `models/candidate_pipeline.joblib` stores Day 11 (`max_depth=12`), whereas `WEEK2_AI_ML_REPORT.md` highlights Day 12 (`max_depth=16`) as the champion.
   - `model_card.md` reports stale unique category counts and omits Day 12 metrics.
5. **Single-Split Tuning Variance:** Day 12 hyperparameters were chosen from one chronological holdout inside `train_df` rather than cross-validation across multiple temporal folds.

---

## 10. Recommendations for Day 16

1. **Preserve the Exact Canonical Split & Feature Schema:** Reuse `week02/model_dataset.py` and `week02/preprocess.py` (`get_candidate_sales`, `prepare_features`, `build_preprocessor`, `ALL_FEATURES`) and the exact `105,026` / `26,257` chronological split verified against `week02/metrics.json`. Keep `test_df` untouched until final evaluation.
2. **Use Training-Only Chronological Cross-Validation (`TimeSeriesSplit`):** Replace the single Day 12 internal validation split with `TimeSeriesSplit(n_splits=5)` strictly inside the chronologically ordered `train_df` (`105,026` rows), measuring **mean and standard deviation** of CV MAE and RMSE across folds.
3. **Fit Preprocessing Strictly Inside Every Fold via `Pipeline`:** Construct `Pipeline([("preprocessor", build_preprocessor(sparse_output=True)), ("regressor", ...)])` inside CV so imputers, `StandardScaler`, and `OneHotEncoder` never see validation-fold statistics or categories.
4. **Evaluate a Focused, Computationally Reasonable Grid:** Search a small grid centered around Week 2's `RandomForestRegressor` (`n_estimators=100`, `max_depth=12/16`, `min_samples_leaf=5`, `max_features="sqrt"`), exploring `max_depth` (e.g., `[12, 16, 20]`), `min_samples_leaf` (e.g., `[5, 10]`), and `max_features` / `n_estimators` cleanly while guarding against low-leaf (`min_samples_leaf < 4`) RMSE spikes.
5. **Compare Against Consistent Baselines on Identical Folds:** Evaluate `DummyRegressor(strategy="median")` and the existing Week 2 baseline candidate (`max_depth=12, min_samples_leaf=5, max_features="sqrt", n_estimators=100`) on the exact same 5 CV folds before selecting the winner and running **one** final held-out evaluation on `test_df`.
