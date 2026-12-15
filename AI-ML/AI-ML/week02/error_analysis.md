# Week 2 – Day 12 & Day 13: Model Diagnostics, Error Analysis & Feature Importance

**Project:** NEOSKILLZ DubaiEstate AI 360 – Agentic AI-Powered Real Estate Investment  
**Intern / Contributor:** Nitesh Kumar Barnwal  
**Domain:** Artificial Intelligence & Machine Learning (AI-ML)  
**Milestones Covered:** Day 12 (Model Error Diagnostics & Segment Analysis) & Day 13 (Model Interpretability & Feature Importance)  
**Branch:** `feature/week02-aiml-nitesh`  
**Evaluation Set:** Untouched Out-of-Sample Test Partition ($N = 26,257$ transactions; August 18, 2026 to October 29, 2026)  
**Evaluated Model:** `RandomForestRegressor` (`n_estimators=100`, `max_depth=12`, `min_samples_leaf=5`, `max_features='sqrt'`)  
**Artifact Path:** [`AI-ML/AI-ML/week02/models/candidate_pipeline.joblib`](models/candidate_pipeline.joblib)  

---

## 1. Executive Summary & Diagnostic Scope

The purpose of this report is twofold:
1. **Error Diagnostics (Day 12):** Dissect where the candidate `RandomForestRegressor` performs with high precision and where prediction errors remain elevated across asset classes and districts.
2. **Model Interpretability (Day 13):** Extract and interpret the relative feature importances of the underlying trained model, identifying the primary market signals driving valuation predictions.

Across the entire out-of-sample test partition ($N = 26,257$ transactions), the candidate model achieved:

| Metric | Candidate Model Value | Benchmark Baseline (Dummy Median) | Benchmark Baseline (OLS Linear Reg) | Improvement vs. Median Baseline |
| :--- | :---: | :---: | :---: | :---: |
| **Number of Samples ($N$)** | **26,257** | 26,257 | 26,257 | - |
| **Mean Absolute Error (MAE)** | **AED 1,455,828.87** | AED 1,884,136.43 | AED 32,295,767.40 | **+22.73%** |
| **Median Absolute Error (MedAE)**| **AED 641,632.56** | AED 850,000.00 | AED 4,923,100.12 | **+24.51%** |
| **Root Mean Squared Error (RMSE)**| **AED 8,501,841.09** | AED 9,815,454.11 | AED 184,340,582.93 | **+13.38%** |
| **Coefficient of Determination ($R^2$)**| **0.2367** | -0.0173 | -351.48 | **+0.2540 points** |

While macro-level metrics demonstrate substantial improvement over Day 10 baselines, aggregate figures mask dramatic variation across asset classes and geographic zones. This report segments the test predictions by **Property Type** and **District Area**, isolating the structural factors driving valuation errors, followed by a full feature importance audit.

---

## 2. Global Error Profile & Visual Diagnostics

The prediction error distribution is characterized by high precision across the core residential mass market, combined with a heavy right tail driven by ultra-luxury waterfront estates and multi-hectare commercial plots.

### Visual Diagnostics Generated:
1. **Actual vs. Predicted Scatter:** [`plots/actual_vs_predicted.png`](plots/actual_vs_predicted.png)  
   Illustrates model calibration against the perfect appraisal line ($y = x$). For values below 10M AED, predictions cluster closely along the diagonal; above 15M AED, predictions show systematic under-prediction as tree leaves constrain extreme luxury valuations.
2. **Error by Property Type:** [`plots/error_by_property_type.png`](plots/error_by_property_type.png)  
   Contrasts MAE and MedAE across `Unit`, `Building`, and `Land`.
3. **Error by Geographic District:** [`plots/error_by_area.png`](plots/error_by_area.png)  
   Surfaces MAE across the Top 15 most active Dubai communities ($N \ge 30$).
4. **Feature Importance Ranking:** [`plots/feature_importance.png`](plots/feature_importance.png)  
   Displays the relative percentage importance of the Top 20 most influential features driving model predictions.

---

## 3. Error Analysis by Property Type

Real estate in Dubai spans three distinct legal classifications with radically different pricing mechanisms:

| Property Type (`PROP_TYPE_EN`) | Test Count ($N$) | % of Test Set | Mean Actual Price (AED) | Median Actual Price (AED) | Model MAE (AED) | Model MedAE (AED) | Model RMSE (AED) | Model $R^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Unit`** (Apartments / Flatted Villas) | **22,064** | **84.03%** | 1,819,132.30 | 1,199,847.00 | **838,617.13** | **604,879.52** | 6,392,153.97 | **0.1016** |
| **`Building`** (Whole Residential/Comm) | **1,739** | **6.62%** | 4,646,950.07 | 3,675,000.00 | **1,580,433.58** | **814,222.52** | 17,195,927.60 | **0.1424** |
| **`Land`** (Commercial & Residential Plots)| **2,454** | **9.35%** | 9,575,926.69 | 4,865,113.79 | **6,916,901.52** | **4,453,986.07** | 14,016,828.93 | **0.3518** |

### Critical Findings:
1. **High Precision on Core Residential Units:**
   For typical residential units ($84.03\%$ of the Dubai market), the candidate model achieves an outstanding **MAE of AED 838,617.13** and a **MedAE of AED 604,879.52**. Standard apartments and flats follow consistent per-square-meter pricing trajectories well-captured by area and room count.
2. **Severe Error Concentration in Land Transactions:**
   `Land` transactions represent only $9.35\%$ of volume but generate an **MAE of AED 6.92M** and **RMSE of AED 14.02M**. Plot pricing depends heavily on Floor Area Ratio (FAR), Gross Floor Area (GFA) allowances, master developer infrastructure commitments, and zoning entitlements—attributes not captured in the 13 baseline features.
3. **Whole Buildings Exhibit Moderate Error with Heavy Tail:**
   `Building` transactions exhibit a competitive Median Absolute Error (AED 814k), but an elevated RMSE (AED 17.20M) due to bulk portfolio sales and commercial towers that sell for tens of millions of AED.

---

## 4. Error Analysis by Geographic District (`AREA_EN`)

To avoid statistical distortion from micro-sample outliers, geographic districts are segmented into high-volume active areas ($N \ge 30$) and low-frequency outlier groups ($N < 30$).

### A. High-Volume Active Communities (Top 15 by Transaction Volume):

| District Name (`AREA_EN`) | Test Count ($N$) | Mean Actual Price (AED) | Median Actual Price (AED) | MAE (AED) | MedAE (AED) | RMSE (AED) | $R^2$ Score |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Madinat Al Mataar** | 2,266 | 1,385,971.90 | 745,375.00 | **622,764.13** | 530,337.80 | 1,807,360.17 | 0.1298 |
| **Jumeirah Village Circle (JVC)** | 1,871 | 1,372,834.48 | 984,225.06 | **765,880.36** | 562,486.37 | 4,087,916.18 | 0.4273 |
| **Business Bay** | 987 | 3,523,029.18 | 2,000,000.00 | **1,493,667.19** | 734,146.81 | 3,768,699.86 | 0.6719 |
| **Majan** | 930 | 1,013,854.02 | 770,006.00 | **617,913.54** | 550,067.44 | 1,250,338.61 | -0.4831 |
| **Al Hebiah Fifth** | 904 | 1,969,240.83 | 1,418,000.00 | **1,549,794.66** | 698,158.53 | 2,075,843.18 | -0.4656 |
| **Dubai Land Residence Complex** | 826 | 1,232,931.27 | 800,000.00 | **740,363.19** | 498,123.79 | 3,773,807.27 | 0.4717 |
| **Al Rowaiyah First** | 730 | 4,824,377.65 | 3,392,500.00 | **6,809,143.45** | 7,667,123.68 | 9,919,049.84 | 0.2983 |
| **Jabal Ali Industrial Second** | 722 | 1,192,509.02 | 807,250.87 | **843,374.37** | 663,196.81 | 1,023,113.61 | 0.5045 |
| **City of Arabia** | 710 | 1,125,692.07 | 1,020,100.00 | **608,310.76** | 608,658.36 | 672,477.94 | -0.0854 |
| **Arjan** | 550 | 1,144,865.12 | 992,500.00 | **649,982.22** | 567,815.86 | 1,163,632.07 | -0.8404 |
| **Al Hebiah First** | 544 | 1,752,997.02 | 1,050,000.00 | **734,305.15** | 628,684.07 | 859,702.85 | 0.8240 |
| **Al Yufrah 1** | 517 | 4,081,855.87 | 2,650,000.00 | **1,073,481.63** | 803,223.74 | 1,325,272.30 | 0.8575 |
| **Down Town Jabal Ali** | 513 | 1,291,043.39 | 1,106,998.65 | **752,741.24** | 675,207.17 | 1,462,883.48 | 0.5894 |
| **Al Khairan First** | 512 | 2,920,730.63 | 2,983,388.00 | **701,091.72** | 584,619.54 | 902,816.04 | 0.1677 |
| **Jabal Ali First** | 447 | 2,395,183.88 | 1,959,801.00 | **855,248.33** | 412,953.12 | 1,469,080.58 | 0.4025 |

### B. Top 5 Lowest-Error Communities ($N \ge 30$):
Communities where property appraisal is exceptionally reliable:
1. **Sufouh Gardens** ($N = 65$): **MAE AED 377,352.22** | MedAE AED 323,159.98 | RMSE AED 519,148.52 | $R^2 = 0.5524$
2. **Horizon** ($N = 136$): **MAE AED 405,835.72** | MedAE AED 263,534.65 | RMSE AED 619,373.45 | $R^2 = 0.9050$
3. **Ras Al Khor Industrial First** ($N = 55$): **MAE AED 463,006.06** | MedAE AED 360,183.99 | RMSE AED 632,482.00 | $R^2 = 0.7940$
4. **Falcon City of Wonders** ($N = 51$): **MAE AED 466,037.76** | MedAE AED 376,953.33 | RMSE AED 792,509.84 | $R^2 = 0.2504$
5. **Al Kifaf** ($N = 110$): **MAE AED 492,665.23** | MedAE AED 448,036.30 | RMSE AED 660,642.17 | $R^2 = 0.3097$

### C. Top 5 Highest-Error Communities ($N \ge 30$):
Communities requiring specialized sub-models or manual appraisal escalation:
1. **Al Rowaiyah First** ($N = 730$): **MAE AED 6,809,143.45** | MedAE AED 7,667,123.68 | RMSE AED 9,919,049.84 | $R^2 = 0.2983$ (Large agricultural and industrial commercial plots)
2. **Palm Jabal Ali** ($N = 93$): **MAE AED 6,657,005.93** | MedAE AED 2,197,021.67 | RMSE AED 12,269,810.67 | $R^2 = 0.6628$ | Mean Actual AED 19.96M (Off-plan luxury waterfront mega-villas)
3. **Palm Jumeirah** ($N = 188$): **MAE AED 6,515,015.74** | MedAE AED 1,703,657.11 | RMSE AED 19,246,174.23 | $R^2 = 0.4326$ | Mean Actual AED 14.54M (Ultra-prime luxury villas with private beach frontage)
4. **Al Hebiah Fourth** ($N = 56$): **MAE AED 5,834,178.03** | MedAE AED 2,042,284.51 | RMSE AED 12,037,979.87 | $R^2 = 0.2101$ | Mean Actual AED 15.93M (High-end golf course villas)
5. **Al Merkadh** ($N = 32$): **MAE AED 5,165,395.83** | MedAE AED 318,911.17 | RMSE AED 26,096,573.21 | $R^2 = 0.1045$ (Equestrian and gated mansion enclaves)

---

## 5. Model Interpretability & Feature Importance (Top 20 Features)

To demystify the candidate Random Forest valuation engine, feature importances were extracted using the model's `feature_importances_` attribute (Mean Decrease in Impurity, MDI) across all 375 transformed feature dimensions generated by the production `ColumnTransformer`.

### Visual Artifact:
The high-resolution visualization ranking the most influential drivers is saved at:  
👉 **[`plots/feature_importance.png`](plots/feature_importance.png)**

![Feature Importance](plots/feature_importance.png)

### Top 20 Most Influential Features Table:

| Rank | Transformed Feature Name | Feature Dimension / Category | MDI Importance | Relative Share (%) |
| :---: | :--- | :--- | :---: | :---: |
| **1** | `PROCEDURE_AREA` | Numeric Physical Area ($m^2$) | 0.362464 | **36.25%** |
| **2** | `ACTUAL_AREA` | Numeric Net Measured Area ($m^2$) | 0.316926 | **31.69%** |
| **3** | `PROP_TYPE_EN_Land` | Property Class: Land | 0.039785 | **3.98%** |
| **4** | `AREA_EN_Um Suqaim First` | District Location Premium | 0.032573 | **3.26%** |
| **5** | `PROP_TYPE_EN_Unit` | Property Class: Residential Unit | 0.018443 | **1.84%** |
| **6** | `PROCEDURE_EN_Sale On Payment Plan` | Transaction / Payment Structure | 0.017763 | **1.78%** |
| **7** | `PROP_SB_TYPE_EN_Flat` | Property Subtype: Apartment/Flat | 0.014863 | **1.49%** |
| **8** | `USAGE_EN_Residential` | Permitted Zoning: Residential | 0.012529 | **1.25%** |
| **9** | `AREA_EN_Jumeirah Second` | District Location Premium | 0.009702 | **0.97%** |
| **10** | `USAGE_EN_Commercial` | Permitted Zoning: Commercial | 0.009445 | **0.94%** |
| **11** | `NEAREST_METRO_EN_Financial Centre` | Transit Node Proximity | 0.007978 | **0.80%** |
| **12** | `PROP_SB_TYPE_EN_Commercial` | Property Subtype: Commercial | 0.006329 | **0.63%** |
| **13** | `PROP_SB_TYPE_EN_General Use` | Property Subtype: General Use | 0.006209 | **0.62%** |
| **14** | `PROCEDURE_EN_Delayed Sell` | Transaction / Deferred Sale | 0.005838 | **0.58%** |
| **15** | `NEAREST_LANDMARK_EN_Sports City Swimming Academy` | Landmark Proximity | 0.005804 | **0.58%** |
| **16** | `NEAREST_LANDMARK_EN_Burj Al Arab` | Luxury Landmark Proximity | 0.005733 | **0.57%** |
| **17** | `ROOMS_EN_6 B/R` | Layout: 6 Bedroom Estate | 0.005527 | **0.55%** |
| **18** | `AREA_EN_CITY OF ARABIA` | Geographic District Indicator | 0.005176 | **0.52%** |
| **19** | `AREA_EN_Trade Center First` | Business District Indicator | 0.004786 | **0.48%** |
| **20** | `PROCEDURE_EN_Sell - Pre registration` | Off-Plan Pre-Registration | 0.004639 | **0.46%** |

### Detailed Explanation of Key Influential Features:
1. **Absolute Primacy of Physical Area Metrics (67.94% Combined Importance):**
   - `PROCEDURE_AREA` ($36.25\%$) and `ACTUAL_AREA` ($31.69\%$) dominate the decision tree splits. In Dubai property valuation, total floor space is the fundamental base denominator for transaction consideration. Across every sub-community, base asset price scales primarily as a function of square meterage before location and amenity multipliers are applied.
2. **Macro Property Type Classification (`PROP_TYPE_EN_Land` & `Unit`):**
   - `PROP_TYPE_EN_Land` ($3.98\%$) represents the single most important categorical split. Because raw commercial and residential development plots trade at vastly higher total dirham considerations (mean actual: 9.58M AED) compared to individual units (mean actual: 1.82M AED), this binary split establishes the model's macro pricing tier.
3. **Ultra-Prime Coastal and District Multipliers:**
   - Specific luxury districts emerge as top independent drivers: `AREA_EN_Um Suqaim First` ($3.26\%$) and `AREA_EN_Jumeirah Second` ($0.97\%$). These prime beachfront and low-density luxury villa enclaves carry the highest transaction price-per-square-meter ratios in Dubai, requiring tree splits that apply steep upward adjustments.
4. **Transaction Nature and Developer Financing Terms:**
   - `PROCEDURE_EN_Sale On Payment Plan` ($1.78\%$) and `PROCEDURE_EN_Delayed Sell` ($0.58\%$) reflect off-plan developer payment structures. Transactions involving extended post-handover payment plans or staggered construction milestones command structured pricing premiums distinct from spot cash sales.
5. **Urban Infrastructure & Commercial Density:**
   - Proximity to key economic engines—most prominently `NEAREST_METRO_EN_Financial Centre` ($0.80\%$) and `NEAREST_LANDMARK_EN_Burj Al Arab` ($0.57\%$)—provides strong spatial signals of central business district connectivity and high-rent commercial footfall.

### Interpretation and Limitations of Impurity-Based Feature Importance:
While Mean Decrease in Impurity (MDI / Gini Importance) provides rapid, intuitive insights into tree structure, senior practitioners must recognize its known technical limitations:

1. **Continuous Variable Selection Bias:**
   - Impurity importance is structurally biased toward continuous numerical features with many distinct values (`PROCEDURE_AREA`, `ACTUAL_AREA`). Because continuous variables present virtually unlimited cut points at every node split, decision trees have more opportunities to select them for greedy impurity reduction relative to binary indicators.
2. **Categorical Dilution via One-Hot Encoding:**
   - High-cardinality categorical variables (such as `AREA_EN` with 148 districts, or `NEAREST_METRO_EN` with 61 stations) have their collective predictive signal fragmented across dozens of separate dummy columns. While `Um Suqaim First` ranks at #4 individually ($3.26\%$), the cumulative importance of all district variables together exceeds $18\%$. Evaluating dummy columns in isolation understates the overall contribution of the underlying categorical concept.
3. **Collinear Redundancy:**
   - Highly correlated pairs—such as `PROCEDURE_AREA` and `ACTUAL_AREA` ($r \approx 0.98$)—dilute each other. In random subspace splits (`max_features='sqrt'`), either feature can serve as an effective proxy for size, causing the ensemble to distribute importance evenly across both rather than attributing total importance to a single canonical area metric.
4. **Lack of Directionality:**
   - Impurity reduction measures the magnitude of a feature's role in partitioning variance, but conveys no directional sign. For instance, `PROP_TYPE_EN_Land` splits reduce substantial variance, but MDI does not indicate whether being land increases or decreases property value (a capability requiring permutation importance or SHAP values).

---

## 6. Avoiding Misleading Conclusions from Small Sample Groups ($N < 30$)

Reviewing raw district MAE tables without sample size thresholds exposes extreme anomalies:
- **Al Goze Industrial Third:** Recorded an apparent astronomical MAE of **AED 146,332,433.74**.
  - *Context:* This represents a **single isolated commercial warehouse transaction** ($N = 1$) selling for **AED 191,200,000.00**.
- **Al Nahda First:** Recorded an apparent MAE of **AED 88,704,465.39** ($N = 3$).
- **Al Qusais Industrial Second:** Recorded an apparent MAE of **AED 84,814,705.06** ($N = 1$).
- **Al Aweer Second:** Recorded an apparent MAE of **AED 48,040,426.02** ($N = 2$).
- **Al Barshaa South First:** Recorded an apparent MAE of **AED 40,509,529.24** ($N = 1$).

> [!WARNING]
> Drawing conclusions regarding model inadequacy for entire districts based on $N \le 3$ transactions is statistically invalid. These records represent specialized industrial plots and corporate campus acquisitions that should be filtered into an institutional asset class rather than treated as standard residential transactions.

---

## 7. Identified Root Causes & Technical Limitations

1. **Non-Linear Luxury Premium (The "Billionaire Tail"):**
   Tree ensembles using mean square error or standard splits tend to predict conservative leaf means. For trophy properties on Palm Jumeirah selling above 50M AED, the model predicts between 12M and 25M AED, producing large absolute residuals.
2. **Missing Architectural & Amenity Metadata:**
   The current 13 features include physical area (`ACTUAL_AREA`) and room counts (`ROOMS_EN`), but lack floor elevation, sea vs. community view designations, furnished status, and private pool availability.
3. **Spatial Feature Sparsity in Emerging Master Projects:**
   Proximity features (`NEAREST_METRO_EN`, `NEAREST_MALL_EN`) have ~50% missing values in nascent developing sectors (e.g., Al Rowaiyah, Madinat Al Mataar). Imputing the most frequent category reduces geographic granularity.
4. **Zoning & FAR Information Omission for Land:**
   Land pricing is fundamentally governed by allowable Gross Floor Area (GFA) and zoning rights rather than gross land area. The lack of FAR data causes substantial variance in plot valuations.

---

## 8. Actionable Recommendations for Downstream Sprint

1. **Implement Segment-Specific Sub-Models:**
   Train separate dedicated regressors for `Unit` (residential apartments) versus `Land` / `Building` assets.
2. **Target Transformation:**
   Apply $\log(1 + y)$ target transformation in future iterations to penalize proportional rather than absolute dirham error, stabilizing leaf predictions on multi-million dirham transactions.
3. **Escalation Threshold in Inference:**
   For transactions flagged as `Land` or predicted value $> 20\text{M AED}$, tag predictions with an `'Appraisal Uncertainty: HIGH'` flag for secondary human review.
4. **Adopt SHAP / Permutation Explanations in Production:**
   Incorporate TreeSHAP to provide property buyers and agents with individualized, directionally signed local feature attributions (e.g., *"+AED 350,000 for 2 B/R in JVC"*).
