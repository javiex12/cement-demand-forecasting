# Cement Demand Forecasting with Macroeconomic Indicators

Regression analysis to forecast annual cement dispatch growth rates using macroeconomic variables. Built as a statistical support for an economics thesis, covering exploratory analysis, significance testing, and OLS linear regression with a 10-year projection horizon (2025–2035).

---

## Results at a Glance

| Metric | Value |
|:---|:---:|
| R² | **0.824** |
| Adjusted R² | 0.804 |
| Key predictor | PBI Construction (r = 0.88) |
| Projection horizon | 2025 – 2035 |
| Historical data points | 20 years |

**Formula:**
$$\Delta\text{Dispatches} \approx 0.94 \times \Delta\text{PBI\_Construction}$$

---

## Project Structure

```
cement-demand-forecasting/
│
├── EDA.py                    # Exploratory data analysis & visualizations
├── pvalue.py                 # Pearson correlation & significance testing
├── regression_lineal.py      # OLS model training & forecasting
│
├── Analisis_Regresion_Despachos.ipynb   # Full analysis notebook (Colab-ready)
│
├── ANALISIS.md               # Detailed findings & interpretation
├── DBCPAC_v2.xlsx            # Dataset (historical + projection years)
│
├── correlation_heatmap.png
├── scatter_plots_vs_target.png
├── time_series_evolution.png
└── proyeccion_despachos.png
```

---

## Methodology

### Phase 1 — Exploratory Data Analysis
- Time series visualization of dispatches vs. macroeconomic indicators
- Correlation heatmap across all variables
- Scatter plots with regression lines per predictor

### Phase 2 — Significance Testing
- Pearson correlation test with p-values for each candidate variable
- Multi-variable OLS model to detect **multicollinearity** and isolate true predictors

**Results:**

| Variable | Correlation (r) | p-value | Result |
|:---|:---:|:---:|:---:|
| PBIConsVar (Construction GDP) | 0.876 | 0.0000004 | Significant |
| PBIVar (Total GDP) | 0.687 | 0.0008 | Significant |
| ConsPrivVar (Private Consumption) | 0.674 | 0.0011 | Significant |
| Dummy (COVID shock) | 0.355 | 0.1249 | Borderline |
| ConsPubVar (Public Spending) | 0.132 | 0.5801 | Not significant |

`PBIVar` and `ConsPrivVar` were discarded due to near-perfect collinearity with `PBIConsVar` (r ≈ 0.98). Including redundant variables adds noise without new information.

### Phase 3 — OLS Regression & Forecasting

Final model trained on `PBIConsVar` + `Dummy`:

```
OLS Regression Results
==============================================================================
Dep. Variable:       DespachosVar   R-squared:                       0.824
No. Observations:              20   Adj. R-squared:                  0.804
F-statistic p-value:     3.82e-07
------------------------------------------------------------------------------
PBIConsVar    coef: 0.9395   p: 0.000   ← core driver
Dummy         coef: 9.5064   p: 0.032   ← COVID resilience effect
const         coef: -0.085   p: 0.954   ← not significant (expected)
==============================================================================
```

Key findings:
- **Near 1-to-1 elasticity (0.94):** Dispatches mirror the construction sector almost perfectly with no significant lag.
- **Resilience effect (+9.5 pp):** During the COVID years, cement dispatches outperformed what construction GDP predicted, likely driven by residential self-construction.
- **No inertial growth:** The non-significant constant confirms that dispatch growth is entirely dependent on external economic dynamics.
- **Mild autocorrelation (Durbin-Watson = 1.3):** Suggests momentum in residuals — a good year tends to be followed by another good year beyond what GDP captures.

---

## Visualizations

| Time Series | Correlation Heatmap |
|:---:|:---:|
| ![](time_series_evolution.png) | ![](correlation_heatmap.png) |

| Scatter Plots | Projection 2025–2035 |
|:---:|:---:|
| ![](scatter_plots_vs_target.png) | ![](proyeccion_despachos.png) |

---

## Run in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/cement-demand-forecasting/blob/main/Analisis_Regresion_Despachos.ipynb)

1. Open the notebook link above
2. Upload `DBCPAC_v2.xlsx` when prompted
3. Run all cells (`Runtime → Run all`)

> Replace `YOUR_USERNAME` with your GitHub username to activate the Colab badge.

---

## Tech Stack

- **Python 3.x**
- `pandas` — data manipulation
- `statsmodels` — OLS regression & diagnostics
- `scipy` — Pearson correlation & p-values
- `seaborn` / `matplotlib` — visualizations

---

## Key Takeaways

> This project demonstrates that a parsimonious 2-variable model can explain **82% of variance** in an industry outcome when the right economic predictor is identified. Variable selection based on domain knowledge + statistical testing outperforms brute-force inclusion.
