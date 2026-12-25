# Intelligent Inventory & Demand Forecasting System

An end-to-end data science and supply chain analytics project
that combines machine learning, time-series forecasting,
inventory planning, and interactive business intelligence.

**Developed by Mohammed Asrih**
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-XGBoost-orange)
![Data Analytics](https://img.shields.io/badge/Data_Analytics-Pandas-150458)
![Testing](https://img.shields.io/badge/Testing-Pytest-green)
![Project](https://img.shields.io/badge/Project-Supply_Chain-blue)
## Live Application

[![Launch Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://intelligent-inventory-asreh.streamlit.app/)

Explore the interactive forecasting dashboard,
ABC inventory analysis, replenishment recommendations,
and what-if inventory simulator directly in your browser.
## Project Overview

This system analyzes historical retail transactions to forecast
product demand, classify inventory, calculate safety stock,
identify inventory risks, and recommend replenishment quantities.

An interactive Streamlit dashboard allows users to explore
forecasting results and simulate changes in business conditions.

## Business Objectives

- Forecast daily and seven-day product demand.
- Identify high-value products using ABC classification.
- Calculate safety stock and inventory reorder points.
- Identify stockouts and potential excess inventory.
- Generate product-level replenishment recommendations.
- Evaluate alternative inventory planning scenarios.
- Compare machine learning and traditional forecasting models.

## Dataset

The project uses the Online Retail dataset from the UCI
Machine Learning Repository.

| Dataset Characteristic | Value |
|---|---:|
| Original transactions | 541,909 |
| Cleaned transactions | 522,538 |
| Unique products | 3,907 |
| Gross sales revenue | £10,001,566.12 |
| Units sold | 5,406,177 |
| Products selected for forecasting | 10 |
| Daily product demand records | 3,730 |

Historical warehouse inventory quantities are not available in
the dataset. Inventory stock levels are simulated for this
portfolio demonstration.

## System Architecture

```mermaid
flowchart TD
    A[Raw Retail Dataset] --> B[Data Preprocessing]
    B --> C[Exploratory Data Analysis]
    C --> D[ABC Inventory Classification]
    C --> E[Feature Engineering]
    E --> F[Demand Forecasting]
    F --> G[Model Evaluation]
    G --> H[Inventory Planning]
    H --> I[Safety Stock and Reorder Points]
    I --> J[Replenishment Recommendations]
    D --> K[Processed Data and Reports]
    G --> K
    J --> K
    K --> L[Streamlit Dashboard]
    L --> M[What-If Simulator]
    K --> N[Automated Testing]
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn, XGBoost |
| Time-Series Forecasting | Statsmodels, SARIMA |
| Hyperparameter Optimization | RandomizedSearchCV |
| Dashboard | Streamlit |
| Data Storage | Parquet, CSV, JSON |
| Model Serialization | Joblib |
| Automated Testing | Pytest, Streamlit AppTest |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## Project Workflow

### 1. Data Exploration

- Dataset structure and quality assessment.
- Missing value identification.
- Duplicate transaction analysis.
- Product and transaction profiling.

### 2. Data Preprocessing

- Data cleaning and duplicate handling.
- Returns and cancellation identification.
- Invalid transaction filtering.
- Revenue calculation.
- Processed dataset validation.

### 3. Exploratory Data Analysis

- Sales and revenue trends.
- Product demand variability.
- Weekly seasonality.
- Revenue concentration.
- ABC inventory classification and Pareto analysis.

### 4. Feature Engineering

- Calendar features.
- Historical demand lag features.
- Rolling averages and standard deviations.
- Chronological training, validation, and test datasets.

### 5. Demand Forecasting

The forecasting experiments include:

- Naive Forecast
- Seasonal Naive Forecast
- Moving Average
- SARIMA
- Random Forest
- XGBoost
- Tuned XGBoost
- Poisson XGBoost
- Hybrid Ensemble
- Four-Week Average

Models were evaluated using chronological data splits and
date-based cross-validation.

### 6. Inventory Planning

- Seven-day lead-time demand forecasting.
- Empirical safety stock estimation.
- Reorder point calculations.
- Order-up-to inventory policies.
- Stockout risk classification.
- Replenishment recommendations.
- Potential excess inventory identification.

## Key Business Findings

### ABC Inventory Classification

| Class | Products | Product Share | Revenue Share |
|---|---:|---:|---:|
| A | 841 | 21.53% | 80.01% |
| B | 977 | 25.01% | 14.99% |
| C | 2,089 | 53.47% | 4.99% |

Approximately 21.53% of all products generate 80% of gross
sales revenue, demonstrating the importance of inventory
prioritization.

### Daily Demand Forecasting Results

| Model | Test MAE | Test RMSE | Test WAPE |
|---|---:|---:|---:|
| Tuned XGBoost | 98.87 | 265.79 | 72.83% |
| 7-Day Moving Average | 120.90 | 247.11 | 89.05% |

Tuned XGBoost reduced test WAPE by approximately 18.21%
relative to the moving average baseline.

However, significant underforecasting bias limits its
suitability for inventory replenishment.

### Seven-Day Inventory Forecasting Results

| Model | Test MAE | Test RMSE | Test WAPE |
|---|---:|---:|---:|
| Four-Week Average | 400.01 | 619.45 | 42.09% |
| Weekly Naive | 462.05 | 772.19 | 48.62% |
| XGBoost Poisson | 683.24 | 918.32 | 71.89% |

The Four-Week Average was selected for inventory planning
based on validation results and business-oriented error
considerations.

It achieved a 13.43% relative reduction in test WAPE
compared with the Weekly Naive baseline.

Daily and seven-day forecasting metrics represent different
prediction horizons and are not directly comparable.

### Inventory Planning Results

| Metric | Result |
|---|---:|
| Products monitored | 10 |
| Simulated current stock | 23,950 units |
| Products requiring replenishment | 5 |
| Recommended order quantity | 16,731 units |
| Total safety stock | 12,900 units |
| Potential excess inventory | 2,767 units |

## Interactive Dashboard

The Streamlit application includes six modules:

1. **Executive Overview** — Business KPIs and inventory alerts.
2. **Demand Forecasting** — Product-level historical demand
   and forecast comparisons.
3. **ABC Inventory Analysis** — Product classification and
   revenue concentration.
4. **Inventory Optimization** — Reorder points, inventory
   coverage, and purchase order recommendations.
5. **What-If Simulator** — Interactive scenario analysis.
6. **Model Performance** — Forecast errors, bias analysis,
   and model selection methodology.

## Project Structure
## Dashboard Screenshots

### Executive Overview

![Executive Overview](docs/screenshots/executive_overview.png)

### Demand Forecasting

![Demand Forecasting](docs/screenshots/demand_forecasting.png)

### ABC Inventory Analysis

![ABC Analysis](docs/screenshots/abc_analysis.png)

### Inventory Optimization

![Inventory Optimization](docs/screenshots/inventory_optimization.png)

### What-If Simulator

![What-If Simulator](docs/screenshots/what_if_simulator.png)

### Model Performance

![Model Performance](docs/screenshots/model_performance.png)

```text
intelligent-inventory-demand-forecasting/
├── configs/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── docs/
├── models/
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_exploratory_data_analysis.ipynb
│   ├── 04_feature_engineering.ipynb
│   ├── 05_demand_forecasting.ipynb
│   └── 06_inventory_optimization.ipynb
├── reports/
├── src/
├── tests/
│   ├── test_project_integrity.py
│   └── test_dashboard.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install project dependencies:

```bash
python -m pip install -r requirements.txt
```

If processed datasets and reports are unavailable, obtain
the original Online Retail dataset, save it under
`data/raw/online_retail.xlsx`, and execute the six notebooks
in numerical order.

Dataset source: UCI Machine Learning Repository — Online Retail.

## Running the Dashboard

From the project root directory:

```bash
python -m streamlit run dashboard/app.py
```

Open the application at:

```text
http://localhost:8501
```

## Automated Testing

Run the project integrity and dashboard test suites:

```bash
python -m pytest tests/ -v
```

The test suite includes 18 automated tests covering:

- Dataset integrity.
- Chronological data splitting.
- ABC classification.
- Inventory calculations.
- Replenishment policy consistency.
- Forecast metric consistency.
- Dashboard navigation.
- Interactive scenario calculations.

## Project Limitations

- Recorded sales are used as a proxy for actual demand.
- Warehouse inventory quantities are simulated.
- Historical demand contains irregular large orders.
- Forecast errors and biases remain substantial.
- Supplier lead time and inventory coverage are assumptions.
- Safety stock does not guarantee a target service level.
- Inventory policies have not been independently validated
  in real warehouse operations.
- Ordering costs and warehouse capacity constraints are
  not included.

This project is a historical decision-support prototype,
not a production inventory management system.

## Future Improvements

- Integration with live ERP and warehouse management systems.
- Automated data pipelines.
- Supplier lead-time variability modeling.
- Inventory cost optimization.
- Probabilistic demand forecasting.
- Inventory policy backtesting.
- Cloud database integration.
- Automated model retraining and monitoring.

## Data Source and Attribution

Chen, D. (2015). Online Retail [Dataset].
UCI Machine Learning Repository.

- DOI: https://doi.org/10.24432/C5BW33
- Dataset License: CC BY 4.0
- License: https://creativecommons.org/licenses/by/4.0/

The original dataset was cleaned, filtered, aggregated,
and transformed for forecasting and inventory analysis.

Inventory stock levels were simulated for demonstration.

The dataset license is separate from the license
covering the project's original source code.

## Author

**Mohammed Asrih**

Data Science | Machine Learning | Business Analytics |
Supply Chain Analytics | Cloud Computing

LinkedIn: https://www.linkedin.com/in/mohammed-asrih