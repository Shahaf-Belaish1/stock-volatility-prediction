
# Stock Volatility Prediction and Portfolio Allocation

**Technion Data Science – Final Project**

## Project Overview

This project investigates whether machine learning can improve stock volatility forecasting and whether improved forecasts can translate into better risk-adjusted portfolio performance.

The objective is to predict the realized volatility of individual stocks over the next 20 trading days and use these predictions to construct and evaluate volatility-based portfolio allocation strategies.

### Research Questions

1. Can machine learning outperform traditional volatility forecasting baselines?
2. Can predicted volatility improve portfolio allocation compared with historical volatility and equal weighting?
3. Does improved predictive accuracy translate into superior risk-adjusted portfolio performance?

## Dataset

The dataset was obtained from Kaggle:

[S&P 500 Stocks – 25 Years of Data, Updated Daily](https://www.kaggle.com/datasets/darkmatternet/s-and-p-500-stocks-25-years-of-data-updated-daily)

- Dataset publisher: DarkMatterNet
- Dataset version: 244
- Declared license: CC0 1.0
- Original dataset: approximately 2.97 million observations
- Selected stock universe: 100 stocks
- Sector coverage: 11 sectors
- Selected date range: 2015–2025
- Selected dataset size: 270,061 observations before feature engineering and target construction
- Sampling method: sector-based sampling
- Random seed: 42

### Data Files

| File | Description |
|---|---|
| `data/stocks.csv` | Daily stock prices and trading volume |
| `data/companies.csv` | Company metadata and sector classifications |

The dataset contains daily Open, High, Low, Close, and Volume (OHLCV) observations.

## Methodology

### Target Variable

The regression target is the future realized volatility of each stock over the following 20 trading days, calculated from daily log returns.

### Feature Engineering

The extended feature set contains 11 predictive features:

| Feature | Description |
|---|---|
| `historical_vol_5d` | Historical 5-day volatility |
| `historical_vol_20d` | Historical 20-day volatility |
| `historical_vol_60d` | Historical 60-day volatility |
| `return_1d` | One-day return |
| `return_5d` | Five-day return |
| `return_20d` | Twenty-day return |
| `price_to_sma_20` | Price relative to the 20-day moving average |
| `price_to_sma_60` | Price relative to the 60-day moving average |
| `daily_range` | Normalized daily price range |
| `intraday_return` | Open-to-close return |
| `relative_volume` | Trading volume relative to its rolling average |

Features were constructed using information available at or before the prediction date.

### Chronological Data Split

| Dataset | Period | Purpose |
|---|---|---|
| Training | 2015–2021 | Model training |
| Validation | 2022–2023 | Model selection and optimization |
| Test | 2024–2025 | Final evaluation and portfolio backtesting |

To reduce data leakage:

- Observations were split chronologically without random shuffling.
- Target windows crossing dataset boundaries were excluded.
- Preprocessing parameters were fitted using training data during model selection.
- Hyperparameter optimization was performed using the validation set.
- The test set was reserved for final evaluation.
- The final selected model was refitted using training and validation data.

## Machine Learning Models

### Baseline Models

- Dummy Regressor using the median target value
- Historical 20-day volatility

### Predictive Models

- Ridge Regression
- LightGBM Regressor

Both predictive models were evaluated using an initial three-feature dataset and an extended eleven-feature dataset.

### Hyperparameter Optimization

Optuna was used to investigate hyperparameter configurations for Ridge Regression and LightGBM, minimizing validation Mean Absolute Error (MAE).

Ridge Regression with the extended feature set was selected as the final predictive model.

### Model Explainability

SHAP was used to investigate feature contributions and improve the interpretability of the final Ridge Regression model.

## Model Evaluation

The predictive models were evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Coefficient of Determination (R²)

### Final Test Set Results

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Dummy Baseline | 0.006339 | 0.010286 | -0.085057 |
| Historical Volatility | 0.006466 | 0.009901 | -0.005394 |
| **Ridge Regression (11 Features)** | **0.005234** | **0.008079** | **0.330657** |

The final Ridge model reduced test MAE by approximately:

- 17.4% compared with the Dummy Baseline.
- 19.1% compared with the Historical Volatility Baseline.

These results demonstrate improved volatility forecasting accuracy on the held-out test dataset.

## Portfolio Backtesting

Three portfolio allocation strategies were evaluated over the 2024–2025 test period.

### Allocation Strategies

**Equal Weight**

Capital is distributed equally across all eligible stocks.

**Inverse Historical Volatility**

Portfolio weights are proportional to the inverse of each stock's historical 20-day volatility.

**Inverse Predicted Volatility**

Portfolio weights are proportional to the inverse of each stock's predicted future volatility, generated by the final Ridge model.

### Backtesting Methodology

- Portfolio rebalancing every 20 trading days.
- Portfolio weights determined after market close on each signal date.
- Positions opened at the following trading day's opening price.
- Positions closed at the opening price following the holding period.
- Buy-and-hold management between rebalancing events.
- Individual stock weights allowed to drift with market performance.
- Allocation eligibility and realized holding-period returns handled separately.
- Entry-day intraday returns, intermediate close-to-close returns, and exit-day overnight returns used.
- 25 complete holding periods.
- 501 daily portfolio return observations.
- Consistency checks between daily and holding-period cumulative returns.
- Transaction costs and execution slippage excluded.

### Portfolio Performance

| Strategy | Total Return | CAGR | Annualized Volatility | Sharpe Ratio | Maximum Drawdown |
|---|---:|---:|---:|---:|---:|
| Equal Weight | **40.01%** | **18.45%** | 13.96% | **1.283** | -16.94% |
| Inverse Historical Volatility | 34.71% | 16.17% | **12.51%** | 1.261 | **-15.16%** |
| Inverse Predicted Volatility | 34.91% | 16.26% | 12.85% | 1.236 | -15.60% |

The Sharpe ratio was calculated assuming a zero risk-free rate. Annualized metrics assume 252 trading days per year.

### Portfolio Wealth Comparison

The following figure illustrates the cumulative portfolio performance of the three allocation strategies during the 2024–2025 test period, assuming an initial portfolio value of 1.

![Portfolio Wealth Comparison](figures/portfolio_wealth_comparison.png)

## Key Findings

- Ridge Regression outperformed both volatility forecasting baselines on the test dataset.
- Equal Weight achieved the highest cumulative return and Sharpe ratio.
- Inverse Historical Volatility achieved the lowest annualized volatility and the smallest maximum drawdown in magnitude.
- Inverse Predicted Volatility achieved a slightly higher cumulative return than Inverse Historical Volatility, but exhibited higher annualized volatility and a lower Sharpe ratio.
- Both volatility-based allocation strategies reduced portfolio risk relative to Equal Weight.

### Assessment of Success Criteria

The predictive objective was achieved: the final machine learning model outperformed both volatility forecasting baselines.

However, the portfolio-level business objective was not achieved, as the machine learning-based allocation strategy did not outperform both baseline allocation strategies in terms of Sharpe ratio.

The results highlight an important distinction between predictive accuracy and practical business value. Improved volatility forecasts do not necessarily guarantee superior risk-adjusted portfolio performance.

## Limitations

- **Survivorship Bias:** The dataset is based on current S&P 500 constituents rather than historical index membership.
- **Stock Universe:** The analysis covers a sample of 100 stocks rather than the entire index.
- **Limited Test Period:** Results are based on the 2024–2025 market period.
- **Transaction Costs:** Trading commissions and execution slippage were not included.
- **Price Adjustments:** The treatment of dividends and corporate actions was not fully verified.
- **Portfolio Construction:** Inverse-volatility weighting does not explicitly account for correlations between stocks.
- **Statistical Significance:** Differences in portfolio performance were not formally tested for statistical significance.

## Future Work

- Evaluate model performance across additional market periods.
- Incorporate historical S&P 500 membership data.
- Include transaction costs and portfolio turnover.
- Explore market-wide volatility and macroeconomic features.
- Investigate correlation-aware portfolio allocation methods.
- Evaluate periodic model retraining using walk-forward validation.

## Technologies

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- LightGBM
- Optuna
- SHAP
- Jupyter Notebook
- Git and GitHub
- uv

## Project Structure

```text
stock-volatility-prediction/
├── data/
│   ├── companies.csv
│   └── stocks.csv
├── docs/
│   └── project_proposal_rtl.docx
├── figures/
│   └── portfolio_wealth_comparison.png
├── notebooks/
│   └── stock_volatility_ml.ipynb
├── src/
│   ├── __init__.py
│   ├── features.py
│   └── evaluation.py
├── Stock_Volatility_Project_Report.pdf
├── Stock_Volatility_Final_Presentation.pptx
├── .gitignore
├── README.md
└── requirements.txt
```

### Source Code Modules

Reusable project logic is organized into Python modules
under the `src/` directory:

- `features.py` — Historical volatility feature engineering
  using the custom `StockFeatureEngineer` transformer.
- `evaluation.py` — Reusable regression evaluation function
  for calculating MAE, RMSE, and R².
- `__init__.py` — Initializes the `src` Python package.

This modular structure improves code readability,
maintainability, and reusability while reducing duplication
within the main notebook.

## Installation and Reproduction

### Prerequisites

- Python 3.12
- Git
- uv
- A Jupyter-compatible editor, such as VS Code or Cursor

The project was developed using Python 3.12.13.

### 1. Clone the Repository

```bash
git clone https://github.com/Shahaf-Belaish1/stock-volatility-prediction.git
cd stock-volatility-prediction
```

Access to the repository is required while it remains private.

### 2. Create a Virtual Environment

```bash
uv venv --python 3.12
```

Activate the environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

Verify dependency compatibility:

```bash
uv pip check
```

### 4. Run the Notebook

Open:

```text
notebooks/stock_volatility_ml.ipynb
```

Select the Python interpreter from the `.venv` environment and execute all notebook cells sequentially.

The datasets required for the analysis are included in the `data/` directory.

## Data Licensing

The source dataset is published on Kaggle under a declared CC0 1.0 license.

The original dataset publisher is DarkMatterNet. This repository contains a selected subset of the original dataset for academic research purposes.

The underlying financial data provider's redistribution terms and price adjustment methodology have not been independently verified.

The declared dataset license does not automatically apply to the project source code.

## Authors

- Shahaf Belaish
- Yael Cohen

Developed as a final project for the Technion Data Science course.

## Disclaimer

This project was developed for academic and educational purposes. Historical backtesting results do not guarantee future performance. The project does not constitute financial or investment advice.

## AI Assistance

ChatGPT was used as an AI-assisted development and
learning tool throughout this project.

Its use included:

- Clarifying machine learning and financial concepts.
- Assisting with code development and debugging.
- Reviewing methodology and data leakage risks.
- Supporting result interpretation and documentation.

The authors are responsible for reviewing the code,
validating the results, understanding the methodology,
and explaining the project's implementation and conclusions.