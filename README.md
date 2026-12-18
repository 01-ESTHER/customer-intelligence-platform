# Customer Intelligence Platform
An end-to-end data science and business intelligence project using the Brazilian Olist e-commerce dataset to investigate customer purchasing behaviour, measure genuine 60-day customer retention, evaluate repeat-purchase propensity, analyse historical merchandise value, and support evidence-based business decisions.

The platform integrates **SQL, PostgreSQL, Python, machine learning, automated testing, and Power BI** through 13 numbered analytical Jupyter notebooks, reproducible feature-engineering and customer-scoring scripts, saved machine learning models, and six interactive Power BI dashboard pages.

The project covers the full analytical workflow: data exploration, feature engineering, predictive modelling, model evaluation and explainability, customer segmentation, historical value analysis, retention diagnostics, business recommendations, and reproducible batch scoring.

> **Project status — December 2026:** Historical customer intelligence analysis, strict-retention modelling, six Power BI dashboard pages, standalone customer scoring, and initial automated scoring tests are complete. The platform is a validated historical analytical prototype, not a production-deployed customer targeting system. Prospective model validation, live data integration, and controlled experimentation are required before operational use.


> **Project status:** Historical customer intelligence analysis complete. The platform is an analytical and decision-support prototype, **not** a production-ready automated targeting system. Prospective model validation and evidence of incremental commercial impact are still required.

## 1. Project Overview

### Business problem

Customers differ in their initial purchasing value and likelihood of buying again. A business needs to understand those differences without assuming that high spending implies loyalty, that predicted repeat-purchase propensity represents monetary value, or that a customer segment will respond positively to a marketing intervention.

This project addresses five questions:

1. What is the historical baseline for customer purchasing and 60-day repeat purchasing?
2. How do repeat-purchase behaviour and observed merchandise value differ across customer groups?
3. What can be learned by considering initial purchase value and repeat-purchase propensity together?
4. Which business recommendations are supported by the available evidence?
5. What additional validation and experiments are needed before operational deployment?


### Results at a glance

| Historical reporting metric | Result |
|---|---:|
| Eligible customers analysed | 78,100 |
| Initially identified 60-day repeat purchasers | 1,589 |
| Initial repeat-purchase rate | 2.03% |
| Same-timestamp cases reclassified | 211 |
| Confirmed strict 60-day repeat purchasers | 1,378 |
| Refined 60-day repeat-purchase rate | 1.76% |
| Customers without a confirmed strict repeat purchase | 76,722 |

**Retention definition:** A genuine repeat purchase requires a subsequent order placed at a strictly later timestamp than the customer's first purchase, within 60 days, with a delivered order status.

**Key finding:** The original retention definition counted 211 customers whose qualifying orders shared the same purchase timestamp. These cases did not establish that customers returned for a separate purchasing occasion. Reclassifying them reduced the measured repeat-purchase rate from 2.03% to 1.76%.

**Business interpretation:** Genuine repeat purchasing is uncommon in the historical dataset. This creates a reason to investigate retention opportunities, but does not establish that any particular intervention will increase repeat purchases.

**Analytical limitation:** These are historical observations from the Olist dataset. They do not establish causal relationships, incremental campaign revenue, profitability, or customer lifetime value.


### Strict 60-Day Repeat-Purchase Model

Following the retention-definition audit, a separate Logistic Regression model was trained using the corrected `repeat_purchase_60d_strict` target.

The model estimates the probability that a customer will make a confirmed subsequent purchase within 60 days of their first purchase.

#### Model design

- **Algorithm:** Logistic Regression
- **Input features:** 9 customer and first-purchase attributes
- **Preprocessing:** Median imputation, missingness indicators, standardisation, categorical imputation, and one-hot encoding
- **Training approach:** Chronological training and validation split
- **Target:** `repeat_purchase_60d_strict`
- **Saved model:** `models/repeat_purchase_logistic_regression_strict.joblib`

#### Validation results

| Metric | Result |
|---|---:|
| Training customers | 14,554 |
| Training repeat purchasers | 280 |
| Validation customers | 17,257 |
| Validation repeat purchasers | 282 |
| Validation repeat-purchase rate | 1.63% |
| ROC-AUC | 0.6202 |
| PR-AUC | 0.0337 |
| No-skill PR-AUC baseline | 0.0163 |

The model achieved a PR-AUC approximately **2.07 times the no-skill baseline**, indicating some ability to distinguish repeat purchasers from non-repeat purchasers in a highly imbalanced dataset.

However, the ROC-AUC of 0.6202 indicates modest discrimination. The model should be treated as an initial targeting and analytical baseline rather than a production-ready retention prediction system.

#### Propensity ranking

Customers in the highest predicted-propensity quintile had an observed repeat-purchase rate of approximately **2.78%**, compared with **0.72%** in the lowest quintile.

This demonstrates useful ranking separation in the historical validation sample, although predicted probabilities require further calibration assessment before being used as precise individual risk estimates.

#### Model limitations

- Repeat purchases are rare, making predictive performance difficult to evaluate using accuracy alone.
- The model uses a limited set of first-purchase and customer attributes.
- Results are based on historical data and a single chronological validation period.
- Prospective validation, calibration assessment, monitoring, and controlled business experiments are needed before operational deployment.


## Project Delivery Status

**Last updated:** December 2026

The Customer Intelligence Platform has completed its historical analytical development and initial technical validation. It is a working analytical prototype, not a production-deployed system.

| Component | Status | Deliverable |
|---|---|---|
| Data exploration and preparation | Complete | Olist data exploration and validation |
| Customer feature engineering | Complete | Customer-level modelling features |
| Original predictive modelling | Complete | Baseline and improved models |
| Strict retention definition | Complete | Corrected 60-day repeat-purchase target |
| Strict retention modelling | Complete | Trained and validated Logistic Regression pipeline |
| Model explainability | Complete for original workflow | Existing explainability notebook |
| Customer segmentation | Complete for historical analysis | Customer propensity and value segments |
| Historical customer value analysis | Complete | Customer value analysis and reporting |
| Business recommendations | Complete | Retention opportunities and proposed controlled pilot |
| Power BI reporting | Complete | Six dashboard pages |
| Standalone strict customer scoring | Complete | `scripts/score_customers_strict.py` |
| Strict scoring export | Complete | 78,100 customer predictions |
| Automated scoring tests | Passed | Four successful tests |
| GitHub publication | Pending verification | Final repository review and commit |
| Production deployment | Not implemented | Requires live integration and operational validation |
| Controlled retention experiment | Proposed | Not yet executed |

### Technical validation summary

- **78,100** unique customers scored successfully.
- **Zero** missing or invalid strict-model probabilities.
- Saved model predictions reproduced successfully after reloading.
- Exported customer scores matched independently recomputed predictions.
- **Four automated tests passed** using Python's `unittest` framework.
- Corrected model achieved **0.6202 ROC-AUC** and **0.0337 PR-AUC** on the chronological validation dataset.

### Future Enhancements

The Customer Intelligence Platform demonstrates an end-to-end analytical workflow, including customer feature engineering, repeat-purchase prediction, customer segmentation, retention diagnostics, and business intelligence reporting.

Potential future enhancements include:

- **Production deployment:** Automating model execution and integrating customer scores into operational workflows.
- **Model monitoring:** Tracking prediction quality, feature drift, and changes in customer purchasing behavior.
- **Experimentation:** Conducting randomized retention experiments to evaluate the impact of targeted customer engagement strategies.
- **Continuous improvement:** Exploring additional customer behavior features and alternative modeling approaches.


### Reproducible Strict-Retention Scoring

The project includes a standalone Python script for generating customer-level repeat-purchase probabilities using the saved strict-retention model.

**Required artifacts:**

- `models/repeat_purchase_logistic_regression_strict.joblib`
- `data/processed/customer_features_built.pkl`

**Run from the project root:**

```powershell
python scripts/score_customers_strict.py
```

The script loads the fitted preprocessing and classification pipeline, validates customer identifiers and required features, and generates repeat-purchase probabilities.

The pipeline includes missing-value imputation, allowing all 78,100 historical customers to be scored, including 1,903 customers with incomplete model inputs.

**Output:**

`data/processed/customer_scoring_output_strict.pkl`

The output contains:

- `customer_unique_id`
- `order_id`
- `repeat_purchase_propensity_strict`

The corrected scoring workflow is separate from the original scoring script and does not overwrite `data/processed/customer_scoring_output.pkl`.

### Automated Testing

The strict-retention scoring workflow includes four automated tests implemented using Python's built-in `unittest` framework.

**Test file:** `tests/test_strict_scoring.py`

**Run from the project root:**

```powershell
python tests/test_strict_scoring.py
```

The tests verify:

1. All nine required model features are available.
2. The scoring output covers all 78,100 customers with unique identifiers.
3. Exported probabilities are finite and fall between 0 and 1.
4. The saved model reproduces the exported probabilities within numerical tolerance.

**Last verified result:** 4 tests passed.

These tests verify the saved model and batch-scoring artifacts. They do not constitute production integration testing or guarantee future model performance.


## 2. Project Architecture and Repository Structure

The platform follows an end-to-end analytical workflow:

**Olist transaction data → SQL and Python data preparation → customer-level feature engineering → retention target validation → predictive modelling and evaluation → reproducible customer scoring → customer intelligence reporting → Power BI dashboards → business recommendations.**

The project separates exploratory analysis, reusable Python scripts, saved model artifacts, reporting outputs, and automated tests.

```text
customer-intelligence-platform/
├── data/
│   ├── processed/
│   │   ├── customer_features_built.pkl
│   │   ├── customer_intelligence_historical.csv
│   │   ├── customer_intelligence_reporting.parquet
│   │   ├── customer_scoring_output.pkl
│   │   ├── customer_scoring_output_strict.pkl
│   │   └── strict_retention_targets.csv
│   └── scoring/
│       └── sample_customers.csv
├── images/
│   ├── customer_overview.jpg
│   ├── customer_behaviour_retention.jpg
│   ├── repeat_purchase_intelligence.jpg
│   └── Customer Value & Decision Intelligence.jpg
├── models/
│   ├── repeat_purchase_logistic_regression.joblib
│   └── repeat_purchase_logistic_regression_strict.joblib
├── notebooks/
│   └── [13 analytical Jupyter notebooks]
├── powerbi/
│   ├── powerbi.pbix
│   └── Customer_Intelligence_Platform_v2.pbix
├── scripts/
│   ├── build_customer_features.py
│   ├── load_customer_intelligence.py
│   ├── load_customer_reporting_to_postgres.py
│   ├── score_customers.py
│   └── score_customers_strict.py
├── sql/
│   ├── 01_create_customer_table.sql
│   ├── 02_create_remaining_tables.sql
│   ├── 03_customer_spending.sql
│   ├── 04_customer_segmentation.sql
│   ├── 05_data_validation.sql
│   └── 06_second_purchase_analysis.sql
├── tests/
│   └── test_strict_scoring.py
├── .gitignore
├── README.md
└── requirements.txt
```

### Component responsibilities

| Directory | Purpose |
|---|---|
| `data/` | Raw Olist datasets, engineered customer features, retention targets, and reporting outputs |
| `notebooks/` | Exploratory analysis, feature engineering, predictive modelling, validation, and business analysis |
| `scripts/` | Reusable data preparation, PostgreSQL loading, and customer-scoring workflows |
| `models/` | Serialized machine learning pipelines |
| `sql/` | Database creation, data validation, and analytical SQL queries |
| `powerbi/` | Interactive Power BI reports containing six dashboard pages |
| `images/` | Selected dashboard screenshots for documentation |
| `tests/` | Automated validation of the strict-retention scoring workflow |

### Reproducibility and repository scope

The repository structure illustrates the main project components rather than every dataset, model artifact, or notebook filename.

Some processed datasets and trained model artifacts may be excluded from version control because of file size or repository hygiene requirements. These files must be generated or supplied before running workflows that depend on them.

The original and strict-retention scoring pipelines are maintained separately to preserve the analytical history and make the corrected retention methodology reproducible.

The platform currently supports historical batch analysis and customer scoring. It does not include a live production inference API or an automated marketing activation system.



## 3. Analytical Workflow

The project was developed across **13 analytical Jupyter notebooks**, progressing from exploratory analysis and customer feature engineering to predictive modelling, retention validation, historical customer intelligence, and evidence-based business recommendations.

| Notebook | Analytical stage | Purpose |
|---|---|---|
| 01 | Exploratory Data Analysis | Investigate transactions, purchasing patterns, and data quality. |
| 02 | Customer Feature Engineering | Build customer-level features and define the initial 60-day repeat-purchase target. |
| 03 | Repeat-Purchase Modelling | Develop predictive models using chronological training, validation, and test populations. |
| 04 | Model Evaluation and Insights | Evaluate discrimination, probability reliability, and performance against baselines. |
| 05 | Model Explainability | Examine model drivers and their relationship with predictions. |
| 06 | Model Improvement | Investigate alternative modelling approaches and performance improvements. |
| 07 | Customer Scoring and Segmentation | Generate propensity groups and examine historical repeat-purchase behaviour. |
| 08 | Model Reliability and Validation | Investigate temporal stability, evaluation populations, and reliability limitations. |
| 09 | Historical Customer Value Analysis | Measure observed initial and subsequent merchandise value. |
| 10 | Predictive Customer Value | Explore experimental approaches to monetary-value prediction. |
| 11 | Customer Value Integration | Integrate customer outcomes, propensity segments, and historical merchandise value. |
| 12 | Business Insights and Recommendations | Develop business hypotheses, experiment feasibility assessments, and decisions. |
| 13 | Strict Retention Validation and Modelling | Audit the original repeat-purchase definition, correct same-timestamp classification, establish the strict 60-day retention target, train and evaluate the corrected model, and validate reproducible customer scoring. |

### Retention Definition Refinement

The initial modelling workflow identified **1,589 repeat purchasers**, representing **2.03%** of the 78,100 eligible customers.

A subsequent retention audit identified **211 customers** whose qualifying orders shared the same purchase timestamp. Because these cases did not demonstrate a separate purchasing occasion, they were excluded from the corrected repeat-purchase target.

The refined definition requires:

- A subsequent purchase timestamp strictly later than the initial purchase.
- A subsequent purchase occurring within 60 days.
- A delivered subsequent order.

This produced **1,378 confirmed repeat purchasers**, corresponding to a strict 60-day repeat-purchase rate of **1.76%**.

The corrected target was used to train a separate Logistic Regression model, preserving the original modelling workflow for comparison and methodological transparency.

### Analytical Outcome

The project delivers a reproducible foundation for historical customer intelligence, repeat-purchase propensity analysis, customer segmentation, historical merchandise-value reporting, and evidence-based retention planning.

The strict-retention scoring pipeline successfully generated predictions for all **78,100 customers**, with four automated tests passing.

Predictive models still require genuinely prospective validation before operational use. Experimental monetary-value predictions remain outside approved production reporting, and proposed retention interventions have not yet been tested through randomized experiments.


## 4. Technical Implementation and Reproducibility

### 4.1 Data engineering and SQL

- Established the repository, Git version control, and PostgreSQL data environment.
- Imported and validated the Olist e-commerce dataset.
- Developed SQL analyses of customer spending, segmentation, purchasing frequency, repeat-purchase behaviour, and second-purchase timing.
- Preserved the existing Olist database tables during customer intelligence integration.

### 4.2 Customer feature engineering

The feature-engineering workflow uses historical transactions to derive first-order spending, product-category, basket, payment, freight, purchase-timing, and geographic features. It defines a 60-day repeat-purchase target with an observation window and eligibility rules, including a 30-day delivery buffer to avoid uncertain negative labels.

The standalone script is [`scripts/build_customer_features.py`](scripts/build_customer_features.py).

**Build mode:** Generate customer features from the original Olist inputs without requiring the saved reference dataset.

```powershell
python scripts/build_customer_features.py --mode build
```

Output: `data/processed/customer_features_built.pkl`

**Verify mode:** Reconstruct customer features and compare identifiers, columns, and values with the validated reference dataset before exporting the verified result.

```powershell
python scripts/build_customer_features.py --mode verify
```

Output: `data/processed/customer_features_rebuilt.pkl`

Verify mode requires `data/processed/customer_features_reference.pkl`. If no mode is specified, the script defaults to `verify`.

**Inputs and dependencies:** Original Olist CSV files in `data/`, plus the Python packages in [`requirements.txt`](requirements.txt). The saved reference dataset is additionally required for **verify mode** and must be supplied separately if absent from the repository.

**Recorded verification results:**

| Validation metric | Result |
|---|---:|
| Customer records | 78,100 |
| Dataset columns | 29 |
| Confirmed repeat purchasers | 1,589 |
| Duplicate customers | 0 |
| Missing or extra customers | 0 |
| Columns with value differences | 0 |

The comparison aligns customers by identifier and uses a numerical tolerance for floating-point fields. The original validated feature dataset is not overwritten.

### 4.3 Predictive modelling and reliability

- Developed a logistic regression baseline for 60-day repeat-purchase prediction.
- Explored Random Forest and XGBoost alternatives.
- Evaluated ROC-AUC, average precision, Brier score, and log loss using chronological validation and holdout analysis.
- Examined model drivers, missing-value handling, regularisation, temporal stability, and probability calibration.
- Identified calibration and generalisation limitations that prevent an operational targeting recommendation at this stage.

Historical development and evaluation populations have been examined during the project. They are **not** a substitute for a genuinely new prospective evaluation.

### 4.4 Historical customer scoring and segmentation

The historical reporting dataset includes **78,100 customers**. A separate reproducible scoring pipeline, [`scripts/score_customers.py`](scripts/score_customers.py), uses a saved fitted logistic regression pipeline and its expected nine model features to generate historical 60-day repeat-purchase propensity scores.

From the project root:

```powershell
python scripts/build_customer_features.py --mode build
python scripts/score_customers.py
```

**Required scoring inputs:** `data/processed/customer_features_built.pkl`, `models/repeat_purchase_logistic_regression.joblib`, and the dependencies in `requirements.txt`.

| Reproducible scoring metric | Result |
|---|---:|
| Historical customers | 78,100 |
| Successfully scored | 76,197 |
| Unscored because model inputs were missing | 1,903 |
| Missing probabilities among scored customers | 0 |
| Duplicate customer identifiers | 0 |

Output: `data/processed/customer_scoring_output.pkl`, containing `customer_unique_id`, `order_id`, `repeat_purchase_propensity`, and `scoring_status`.

Customers with incomplete model inputs are retained with an explicit unscored status; no default propensity is assigned. The script checks scoring coverage, identifier uniqueness, probability ranges, and saved output integrity.

**Important distinction:** The existing Power BI propensity dashboard reports a **historical segmentation population of 78,100 customers**, including **15,620** in its high-propensity group. The separate reproducible pipeline scores **76,197 customers**, with **15,240** classified as high propensity in that output. These are different historical analytical outputs and must not be presented as the same scoring run. Re-running the scoring script does not retrain or independently validate the model.

### 4.5 Customer value integration and PostgreSQL

- Combined initial purchase value and propensity into seven customer profiles, including an **Unknown Initial Value** group.
- Integrated observed initial and subsequent 60-day merchandise value with historical customer behaviour and propensity segments.
- Exported customer intelligence datasets in CSV and Parquet formats.
- Loaded **78,100** customer records into the PostgreSQL table `customer_intelligence_v2` and checked record counts, uniqueness, and segmentation metrics.

**Value definitions matter:** Recorded first-order basket value, initial **delivered** merchandise value, subsequent 60-day merchandise value, and predicted repeat-purchase propensity measure different things. Observed merchandise value is not profit, contribution margin, or customer lifetime value. Experimental predicted monetary value is not included as an approved operational measure.


### 4.6 Strict-retention modelling and reproducible scoring

Following the retention-definition audit, the project introduced a corrected 60-day repeat-purchase target and a separate Logistic Regression model.

The corrected target requires a subsequent delivered order with a purchase timestamp strictly later than the customer's initial purchase and within the 60-day observation window.

This reduced the confirmed repeat-purchase population from **1,589 (2.03%)** to **1,378 (1.76%)** across 78,100 eligible customers.

**Strict-retention model evaluation:**

| Evaluation metric | Result |
|---|---:|
| Validation customers | 17,257 |
| Validation repeat purchasers | 282 |
| ROC-AUC | 0.6202 |
| PR-AUC | 0.0337 |
| No-skill PR-AUC baseline | 0.0163 |

The model provides modest historical ranking separation but requires further calibration assessment and prospective validation before operational use.

**Standalone scoring:**

The corrected model is applied using `scripts/score_customers_strict.py`.

From the project root:

```powershell
python scripts/score_customers_strict.py
```

The script generates:

`data/processed/customer_scoring_output_strict.pkl`

The exported dataset contains:

- `customer_unique_id`
- `order_id`
- `repeat_purchase_propensity_strict`

**Recorded strict-scoring results:**

| Validation metric | Result |
|---|---:|
| Eligible customers | 78,100 |
| Successfully scored | 78,100 |
| Unique customer identifiers | 78,100 |
| Missing predictions | 0 |
| Invalid probability values | 0 |
| Mean predicted probability | 1.96% |
| Maximum absolute difference in reproducibility check | 0.0 |

Unlike the original scoring workflow, the strict-retention pipeline uses fitted preprocessing that supports scoring customers with incomplete model inputs.

**Automated testing:**

The scoring workflow includes automated tests in `tests/test_strict_scoring.py`.

```powershell
python tests/test_strict_scoring.py
```

The latest recorded execution completed successfully with **four passing tests**.

These checks support reproducibility and scoring integrity. They do not demonstrate production readiness, prospective predictive performance, or incremental business impact.

**Historical comparison:** The original and strict-retention models are maintained as separate analytical workflows. Their scores, evaluation results, and customer populations should not be treated as interchangeable.


## 5. Power BI Dashboards

The Customer Intelligence Platform includes **six interactive Power BI dashboard pages**, designed to translate historical customer behaviour, predictive modelling, and retention analysis into actionable business intelligence.

The updated report is available at:

[`powerbi/Customer_Intelligence_Platform_v2.pbix`](powerbi/Customer_Intelligence_Platform_v2.pbix)

The original report, `powerbi/powerbi.pbix`, is retained as an earlier development version.

The dashboards progress from understanding the customer base to identifying retention opportunities and recommending evidence-based business actions.

### 5.1 Customer Overview

![Customer Overview Dashboard](images/customer_overview.jpg)

**Purpose:** Provide a high-level understanding of the customer population, purchasing activity, spending patterns, and geographic distribution.

**Key visuals:**
- Customer and purchasing KPI cards.
- Customer distribution by segment.
- Total and average spending by customer group.
- Top 10 states by customer population.

**Business value:** Establishes the customer baseline and highlights differences between customer volume and spending contribution.

### 5.2 Customer Behaviour & Retention

![Customer Behaviour and Retention Dashboard](images/customer_behaviour_retention.jpg)

**Purpose:** Investigate historical purchasing patterns, one-time versus repeat customers, and the timing of subsequent purchases.

**Business value:** Helps identify customer behaviours and purchasing patterns that warrant further retention investigation.

**Interpretation:** Historical retention differences are descriptive and should not be interpreted as evidence that a marketing intervention will change customer behaviour.

### 5.3 Repeat-Purchase Intelligence

![Repeat-Purchase Intelligence Dashboard](images/repeat_purchase_intelligence.jpg)

**Purpose:** Explore predicted repeat-purchase propensity, customer segments, and observed historical retention behaviour.

**Historical reporting results:**

| Metric | Result |
|---|---:|
| Historical customers | 78,100 |
| High-propensity customers | 15,620 |
| Original observed 60-day repeat rate | 2.03% |
| High-propensity segment repeat rate | 3.58% |
| Medium-propensity segment repeat rate | 2.11% |
| Low-propensity segment repeat rate | 1.37% |

**Key visuals:**
- Propensity distribution.
- Repeat-purchase rates by propensity segment.
- Customer profile heatmap.
- Customer distribution by profile.

**Important distinction:** These metrics describe the original historical propensity analysis. The corrected strict-retention definition produces an overall repeat-purchase rate of **1.76%**. The original dashboard's segment statistics should not be interpreted as results from the separately trained strict-retention model.

**Business value:** Supports exploratory customer prioritisation and highlights where further model validation and controlled experiments may be useful.

### 5.4 Customer Value & Decision Intelligence

![Customer Value and Decision Intelligence Dashboard](images/Customer%20Value%20%26%20Decision%20Intelligence.jpg)

**Purpose:** Integrate historical purchasing behaviour, initial customer value, repeat-purchase propensity, and observed merchandise value.

**Key analytical questions:**
- Which customer groups contribute the most observed merchandise value?
- Does a higher initial purchase value correspond to a higher repeat-purchase rate?
- Which customer profiles warrant additional investigation?
- How should observed customer value be distinguished from predicted future value?

**Business value:** Supports customer profiling and helps decision-makers evaluate retention opportunities using both purchasing value and propensity information.

**Important limitation:** Observed merchandise value is not equivalent to profit, contribution margin, or customer lifetime value.

### 5.5 Retention Drivers & Opportunities

**Purpose:** Investigate potential relationships between first-purchase characteristics and confirmed repeat-purchase behaviour under the corrected strict-retention definition.

**Analytical focus:**
- Strict 60-day repeat-purchase performance.
- Repeat-purchase differences across product categories.
- First-order merchandise value and subsequent purchasing.
- Delivery experience and observed retention.
- Customer groups with relatively low historical repeat rates.

**Selected historical findings:**
- The corrected overall repeat-purchase rate is **1.76%**.
- Bed & Bath customers recorded a strict repeat-purchase rate of approximately **3.16%**.
- Electronics customers recorded approximately **0.86%**.
- Customers in the highest initial item-value group recorded approximately **1.49%**, compared with **1.93%** in the lowest group.

**Business value:** Identifies hypotheses for further investigation and helps prioritise potential retention experiments.

**Important limitation:** These are observational relationships. They do not establish that product category, spending level, or delivery experience causes repeat purchasing.

### 5.6 Retention Strategy & Recommendations

**Purpose:** Translate customer intelligence findings into practical, evidence-based retention recommendations.

**Strategic focus:**
- Prioritising customer groups for further investigation.
- Identifying potential opportunities for targeted retention campaigns.
- Using category-level purchasing patterns to inform experiment design.
- Distinguishing analytical findings from untested commercial hypotheses.
- Defining success measures for future retention experiments.

**Recommended next step:** Design a controlled, category-aware retention pilot with clearly defined eligibility criteria, randomised treatment and control groups, measurable outcomes, and appropriate cost considerations.

**Business value:** Provides a decision-support framework for moving from descriptive analysis to experimentally validated business actions.

**Important limitation:** The proposed retention strategy has not been deployed or experimentally validated. No incremental revenue, profit, or retention uplift is claimed.

### Dashboard Interpretation and Limitations

The six dashboard pages support three distinct levels of business intelligence:

1. **Descriptive intelligence:** Understanding historical customer behaviour, retention, and merchandise value.
2. **Predictive intelligence:** Evaluating estimated repeat-purchase propensity and customer segmentation.
3. **Decision intelligence:** Identifying business hypotheses, prioritising investigations, and designing controlled experiments.

The platform is a historical analytical prototype. Its findings should not be interpreted as evidence of production model performance or realised commercial impact.


## 6. Key Business Findings

### 6.1 Genuine repeat purchasing is limited

The original analysis identified **1,589 repeat purchasers (2.03%)** among 78,100 eligible customers.

A subsequent retention-definition audit identified 211 customers whose qualifying orders shared the same purchase timestamp. These cases were excluded because they did not establish a separate purchasing occasion.

Under the corrected strict-retention definition:

| Retention metric | Result |
|---|---:|
| Eligible customers | 78,100 |
| Original repeat purchasers | 1,589 |
| Original repeat-purchase rate | 2.03% |
| Reclassified same-timestamp cases | 211 |
| Confirmed strict repeat purchasers | 1,378 |
| Strict 60-day repeat-purchase rate | 1.76% |

**Business implication:** Confirmed repeat purchasing is uncommon. Understanding why customers do not return is an important analytical opportunity, but the historical data cannot establish the causes of non-retention.

### 6.2 Higher initial spending does not guarantee repeat purchasing

The original **Higher Value | Low Propensity** historical segment contains **20,931 customers (26.80%)**, with a **1.19%** observed repeat-purchase rate and **R$264.28** average observed merchandise value per customer.

This segment demonstrates that higher initial spending does not necessarily correspond to higher repeat-purchase propensity.

The corrected strict-retention investigation also identified a more narrowly defined cohort of **9,402 customers** with first-order basket value at or above the 80th percentile (R$202.51) and relatively low original predicted propensity.

This cohort recorded a strict 60-day repeat-purchase rate of approximately **1.13%**.

**Business implication:** High initial spending alone is insufficient to justify retention targeting. Customer eligibility, category context, predicted propensity, intervention costs, and potential incremental response should be evaluated before campaign deployment.

**Important distinction:** The 20,931-customer historical profile and the 9,402-customer strict-retention investigation cohort use different selection criteria and must not be treated as the same segment.

### 6.3 Propensity and observed merchandise value are distinct

The original **Higher Value | High Propensity** profile contains **7,287 customers**, with a **3.55%** observed repeat-purchase rate, **R$175.70** average observed merchandise value, and **R$5.58** average subsequent 60-day merchandise value per customer.

These figures describe the original historical segmentation analysis and have not been recalculated using the strict-retention model.

Predicted repeat-purchase propensity estimates the likelihood of a defined purchasing event. Observed merchandise value measures historical sales value.

Neither measure independently establishes future customer lifetime value, profitability, or incremental response to marketing.

### 6.4 Repeat-purchase behaviour varies across product categories

The strict-retention investigation found meaningful descriptive differences across first-purchase product categories.

| Product category | Strict 60-day repeat rate |
|---|---:|
| Bed & Bath | 3.16% |
| Furniture & Decor | 2.66% |
| Sports & Leisure | 2.21% |
| Health & Beauty | 1.66% |
| Electronics | 0.86% |
| Cool Stuff | 0.77% |

These differences suggest that purchasing context may be relevant when designing retention strategies.

**Business implication:** A single retention strategy may not be appropriate for every product category. Category-aware customer research and controlled experiments could help determine whether differentiated interventions are commercially worthwhile.

**Limitation:** Category-level differences are observational. They do not establish that purchasing a particular category causes customers to return.

### 6.5 Higher initial item value does not necessarily indicate greater retention

The strict-retention analysis compared customers across initial item-value groups.

| Initial item-value group | Strict repeat rate |
|---|---:|
| Low | 1.93% |
| Medium | 1.84% |
| High | 1.49% |

The highest initial item-value group recorded a lower historical repeat-purchase rate than the lowest group.

**Business implication:** Initial purchase value and customer retention should be evaluated separately rather than assuming that higher-spending customers are automatically more loyal.

These findings are descriptive and may reflect differences in product categories, purchasing needs, or other customer characteristics.

### 6.6 Observed merchandise value is not profitability

The original historical reporting population recorded:

| Historical merchandise-value metric | Amount |
|---|---:|
| Initial delivered merchandise value | R$10,395,105.68 |
| Subsequent 60-day merchandise value | R$211,295.19 |
| Combined observed merchandise value | R$10,606,400.87 |

Subsequent merchandise value represented approximately **1.99%** of the combined historical amount.

These figures come from the original historical value-reporting workflow and should not be interpreted as monetary results recalculated under the corrected strict-retention target.

Observed merchandise value is not equivalent to profit, contribution margin, or customer lifetime value.

### 6.7 Detecting modest retention improvements may require large experiments

The original experiment-feasibility analysis used the **1.19%** historical repeat-purchase baseline for the Higher Value | Low Propensity profile.

Assuming a two-sided test with **5% significance**, **80% statistical power**, and equal treatment/control allocation:

| Assumed relative improvement | Total customers required |
|---|---:|
| 10% | 273,492 |
| 20% | 71,480 |
| 30% | 33,120 |
| 50% | 12,870 |

These are illustrative sample-size calculations, not predictions of achievable campaign uplift.

The historical segment contains 20,931 customers, fewer than the estimated sample sizes for 10%, 20%, and 30% relative improvements.

**Important distinction:** These calculations use the original historical segment baseline. They have not been recalculated for the strict-retention cohort.

**Business implication:** Before approving a retention experiment, establish prospective customer eligibility, recruitment volume, minimum commercially meaningful effect, intervention cost, contribution margin, and measurement readiness.

A smaller operational pilot may help assess campaign delivery and customer experience, but an underpowered pilot cannot reliably establish incremental retention impact.

### 6.8 Strategic recommendation

The strongest immediate opportunity is not automatic customer targeting. It is to use the historical analysis to design a measurable, category-aware retention experiment.

A future pilot should:

- Define a clear eligible customer population.
- Prioritise a commercially meaningful customer problem.
- Randomly allocate eligible customers to treatment and control groups.
- Measure confirmed repeat purchases using the strict-retention definition.
- Track intervention costs and appropriate commercial outcomes.
- Evaluate incremental effects before recommending wider deployment.

**Final business conclusion:** The platform identifies where retention opportunities may exist, provides a reproducible analytical foundation, and supports more disciplined business decision-making. It does not yet demonstrate that a particular retention intervention produces incremental revenue or profit.



## 7. Business Recommendations and Decision Framework

The Customer Intelligence Platform translates historical customer behaviour, predictive modelling, and strict-retention analysis into evidence-based business recommendations.

Recommendations are classified according to whether the available evidence supports immediate action, further investigation, controlled experimentation, or additional technical validation.

| Proposed action | Decision | Evidence or action required next |
|---|---|---|
| Establish a consistent customer performance scorecard | **Proceed** | Reporting quality assurance, consistent retention definitions, and stakeholder sign-off |
| Investigate higher-value, low-propensity customers | **Prioritise discovery** | Behavioural analysis, category context, and customer-experience evidence |
| Explore category-aware retention strategies | **Prioritise discovery** | Confirm segment eligibility, customer needs, and commercial relevance |
| Test whether targeted engagement creates incremental value | **Conditional** | Eligible recruitment, commercial assumptions, and sufficient statistical power |
| Deploy automated propensity-based targeting | **Not yet approved** | Prospective model validation, calibration, feature availability, and operational readiness |
| Deploy predicted monetary customer value | **Not yet approved** | Independent predictive and commercial validation |
| Preserve transparent customer and merchandise-value definitions | **Proceed** | Ongoing data-quality monitoring and documented metric definitions |

### Recommended Experiment: Category-Aware Retention Pilot

**Business hypothesis:** Timely, relevant post-purchase engagement may increase the proportion of eligible customers making a confirmed second delivered purchase within 60 days.

**Target population:** A prospectively defined customer cohort selected using first-purchase characteristics, relevant product-category information, and other features available before intervention.

The historical high-value, low-propensity findings provide a starting point for investigation, but final experiment eligibility must be established separately.

**Experimental design:**

- Randomise eligible customers at the customer level.
- Assign customers to either a retention engagement treatment or the existing customer experience.
- Use only information available before treatment assignment for eligibility and segmentation.
- Apply the same strict-retention outcome definition to both groups.
- Follow customers for the full 60-day measurement period, allowing sufficient time to confirm delivery outcomes.
- Analyse outcomes according to original treatment assignment.

**Primary outcome:** Incremental strict 60-day repeat-purchase rate, measured as the difference between treatment and control groups.

**Commercial measures:**

- Incremental subsequent merchandise value per assigned customer.
- Incremental contribution margin after intervention costs.
- Cost per incremental repeat purchaser.
- Campaign delivery and operational costs.

**Guardrail measures:**

- Customer unsubscribes and complaints.
- Communication frequency and customer experience.
- Refunds, returns, and promotional costs.
- Data completeness and outcome-measurement reliability.

### Experiment Feasibility and Approval

Before launching an effectiveness experiment, the business should establish:

1. A sufficiently large and prospectively eligible customer population.
2. A minimum commercially meaningful retention improvement.
3. An appropriate sample-size and statistical-power assessment.
4. Reliable treatment assignment and outcome tracking.
5. Commercial assumptions covering intervention cost and contribution margin.
6. Operational readiness and stakeholder approval.

The historical analysis suggests that detecting small improvements may require substantial recruitment volumes.

A smaller operational pilot may be appropriate for assessing implementation feasibility and customer experience, but should not be presented as evidence of incremental retention impact if it lacks sufficient statistical power.

### Final Business Decision

**Proceed with historical customer reporting, strict-retention measurement, and focused customer investigation. Prioritise the design of a commercially justified, category-aware retention experiment.**

Do not proceed directly to large-scale automated propensity targeting or deployment of experimental monetary-value predictions.

The current evidence supports identifying retention opportunities and designing controlled experiments. It does not demonstrate that any proposed intervention generates incremental repeat purchases, revenue, or profit.



## 8. Limitations and Operational Readiness

The Customer Intelligence Platform has completed its historical analytical development, corrected retention modelling, and initial technical validation. However, several limitations must be addressed before operational deployment.

### 8.1 Analytical and modelling limitations

- **Historical rather than prospective evidence:** Some customers in the integrated reporting and segmentation analysis were also used during model development and evaluation. Historical segment differences should not be interpreted as independent predictive validation.

- **Model discrimination:** The strict-retention Logistic Regression model achieved a validation ROC-AUC of 0.6202 and PR-AUC of 0.0337. These results demonstrate modest predictive separation, not production-level predictive reliability.

- **Probability calibration:** Predicted probabilities require further calibration assessment before being used as precise estimates of individual repeat-purchase likelihood.

- **Temporal generalisation:** Model performance and stability must be evaluated on genuinely future customer cohorts.

- **Decision-time feature availability:** All model inputs must be confirmed as available before a retention intervention to prevent information leakage.

- **Observational relationships:** Differences in retention across product categories, spending groups, and customer segments do not establish causal relationships.

### 8.2 Scoring coverage and reproducibility

The project maintains two separate customer-scoring workflows.

| Scoring metric | Original model | Strict-retention model |
|---|---:|---:|
| Historical customer population | 78,100 | 78,100 |
| Customers successfully scored | 76,197 | 78,100 |
| Customers without predictions | 1,903 | 0 |
| Automated scoring tests | Not established in this workflow | 4 passed |

The original standalone scoring workflow leaves 1,903 customers explicitly unscored because of incomplete model inputs.

The strict-retention pipeline uses fitted preprocessing that supports missing input values and successfully generated probabilities for all 78,100 historical customers.

**Important:** Complete scoring coverage demonstrates technical execution, not predictive accuracy or operational suitability.

The original Power BI propensity segmentation, original standalone scoring output, and strict-retention scoring output represent different analytical workflows. Their customer segments and model predictions should not be treated as interchangeable.

### 8.3 Commercial and experimental limitations

- **Observed value versus profitability:** Merchandise value excludes contribution margin, customer acquisition costs, and retention intervention costs.

- **No demonstrated incremental impact:** The project has not conducted a randomized retention experiment. Historical findings cannot establish whether proposed campaigns increase repeat purchases or commercial value.

- **Experiment feasibility:** The low baseline repeat-purchase rate may require large treatment and control populations to detect modest improvements.

- **Customer eligibility:** Historical segment sizes do not establish the number of customers who would be eligible for a future retention intervention.

- **Commercial validation:** Future experiments must assess incremental contribution margin and intervention costs alongside retention outcomes.

### 8.4 Operational readiness assessment

| Capability | Current status |
|---|---|
| Historical customer intelligence reporting | Complete |
| Strict-retention definition and analysis | Complete |
| Strict-retention model development | Complete |
| Standalone historical batch scoring | Complete |
| Automated strict-scoring validation | 4 tests passed |
| Six Power BI dashboard pages | Complete |
| Prospective model validation | Required |
| Live feature and data integration | Not implemented |
| Production model monitoring | Not implemented |
| Automated marketing activation | Not implemented |
| Randomized retention experiment | Not conducted |

**Overall readiness assessment:** The Customer Intelligence Platform is complete as a historical analytical portfolio and decision-support prototype, with reproducible strict-retention batch scoring and initial automated validation.

It is **not yet suitable for automated operational targeting, live production inference, or deployment of experimental monetary-value predictions**.

Further prospective validation, production data integration, monitoring, commercial evaluation, and controlled experimentation are required before operational use.


## 9. Future Validation and Production Roadmap

The Customer Intelligence Platform provides a completed historical analytical foundation. Future development should focus on validating predictive performance, demonstrating measurable business impact, and improving operational reliability.

### 9.1 Predictive model validation

- Evaluate the strict-retention model on genuinely new customer cohorts that were not used during model development.
- Assess ROC-AUC, PR-AUC, probability calibration, and ranking performance across different time periods.
- Monitor performance across relevant customer segments and product categories.
- Confirm that all predictive features are available at the intended decision point to prevent data leakage.
- Compare the strict-retention model against simple business rules and appropriate predictive baselines.
- Investigate whether additional customer-behaviour and purchasing-context features improve predictive performance.

**Expected outcome:** Evidence of whether the strict-retention model generalises reliably enough to support future operational decisions.

### 9.2 Monetary value and commercial validation

- Independently validate experimental monetary-value predictions against future observed outcomes.
- Establish reliable contribution-margin, acquisition-cost, and retention intervention-cost measures.
- Investigate whether combining repeat-purchase propensity with commercial value improves customer prioritisation.
- Distinguish observed merchandise value, predicted future value, contribution margin, and customer lifetime value.
- Introduce predicted monetary value into operational reporting only after independent validation and stakeholder approval.

**Expected outcome:** A commercially defensible framework for evaluating customer value and retention investment decisions.

### 9.3 Retention experiments and reporting

- Investigate the reasons for low repeat purchasing among high-initial-value and relevant product-category groups.
- Estimate the prospective flow of eligible customers and establish commercially meaningful retention improvements.
- Design a category-aware retention pilot with randomized treatment and control groups.
- Measure incremental strict 60-day repeat purchases using consistent outcome definitions.
- Evaluate incremental merchandise value, contribution margin, intervention costs, and customer-experience guardrails.
- Improve navigation and usability across the six Power BI dashboard pages.
- Introduce validated longitudinal customer and retention metrics when suitable future data becomes available.

**Expected outcome:** Evidence of whether specific retention interventions generate measurable incremental customer and commercial outcomes.

### 9.4 Platform engineering and automation

- Expand automated testing beyond the existing strict-retention scoring checks.
- Introduce additional data-quality and schema-validation checks.
- Improve dependency management and reproducibility across development environments.
- Explore Docker containerisation for consistent execution.
- Introduce GitHub Actions for automated testing and validation.
- Develop scheduled batch-scoring workflows when reliable refreshed customer data becomes available.
- Establish model monitoring for input quality, prediction distributions, data drift, and performance.
- Evaluate production integration requirements before introducing live inference or automated customer targeting.

**Expected outcome:** A more reliable, maintainable, and operationally scalable customer intelligence platform.

### 9.5 Recommended implementation priorities

| Priority | Initiative | Rationale |
|---|---|---|
| 1 | Prospective strict-retention model validation | Establish predictive reliability on unseen future customers |
| 2 | Customer and commercial data readiness | Confirm feature availability, outcome quality, and business metrics |
| 3 | Retention experiment feasibility | Determine whether meaningful incremental effects can be measured |
| 4 | Expanded automated testing and CI | Improve reproducibility and reduce regression risk |
| 5 | Containerisation and scheduled scoring | Prepare for consistent and repeatable execution |
| 6 | Production integration and monitoring | Support operational deployment only after validation and approval |

**Roadmap principle:** Technical deployment should follow demonstrated analytical reliability and commercial justification, rather than being treated as evidence of business value on its own.



## 10. Technologies Used

| Area | Technologies |
|---|---|
| Programming and analysis | Python, Pandas, NumPy, SQL |
| Database and data engineering | PostgreSQL 17, SQLAlchemy, psycopg2, Parquet, CSV |
| Machine learning | Scikit-learn, XGBoost, Joblib |
| Visualisation and reporting | Power BI Desktop, Matplotlib, Seaborn |
| Development environment | Visual Studio Code, Jupyter Notebooks |
| Version control | Git, GitHub |
| Automated testing | Python unittest |
| Future development | Docker, GitHub Actions, model monitoring |

### Technology Integration

The project combines SQL-based data analysis, Python feature engineering, machine learning, and Power BI reporting into an end-to-end customer intelligence workflow.

PostgreSQL supports structured data storage and analytical queries. Python and Scikit-learn support feature engineering, predictive modelling, model evaluation, and reproducible customer scoring.

Power BI translates historical customer intelligence into six interactive dashboard pages.

Git and GitHub support version control, while Python's `unittest` framework provides initial automated validation of the strict-retention scoring workflow.

Docker containerisation, GitHub Actions, and production model monitoring remain future development opportunities rather than completed implementations.


## Author

**Esther A**
