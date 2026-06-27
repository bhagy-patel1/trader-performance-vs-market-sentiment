<div align="center">

# 📈 Trader Performance vs Market Sentiment

**Analyzing 174,327 crypto trades against the Bitcoin Fear & Greed Index**

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

*Exploratory Data Analysis · Machine Learning · Interactive Dashboard · Bitcoin Market Intelligence*

</div>

---

## Overview

This project studies the relationship between Bitcoin market sentiment and trader profitability. By merging Hyperliquid historical trade data with the Bitcoin Fear & Greed Index, it surfaces actionable patterns through EDA, a Random Forest classifier, and an interactive Streamlit dashboard.

| Metric | Value |
|---|---|
| Total Trades Analyzed | 174,327 |
| Sentiment Classes | 5 |
| ML Algorithm | Random Forest |
| Most Important Feature | Trade Direction (70.78%) |
| Best Win Rate | 46.49% |

---

## Table of Contents

- [Features](#features)
- [Dashboard Preview](#dashboard-preview)
- [Project Workflow](#project-workflow)
- [Key Findings](#key-findings)
- [Machine Learning](#machine-learning)
- [Tech Stack](#tech-stack)
- [Repository Structure](#repository-structure)
- [Quick Start](#quick-start)
- [Generated Reports](#generated-reports)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Features

| Feature | Description |
|---|---|
| 📊 Interactive Dashboard | Built with Streamlit for real-time exploration |
| 🎯 KPI Metrics | At-a-glance summary cards |
| 📈 Sentiment Analysis | Visualize profitability across Fear & Greed states |
| 🤖 ML Prediction | Random Forest win/loss classifier |
| 💹 Trader Segmentation | Top vs. bottom performer breakdown |
| 📋 CSV Reports | Automated export of key analysis outputs |
| 🌐 HTML Report | Full analysis report in a shareable format |
| 🔍 Trade Explorer | Filter and explore individual trade records |

---

## Dashboard Preview

> Replace placeholders below with actual screenshots.

```
assets/
├── dashboard.png   ← Full dashboard overview
├── charts.png      ← Sentiment vs profitability charts
├── kpi.png         ← KPI metrics panel
└── traders.png     ← Trader segmentation view
```

---

## Project Workflow

```
Raw Data (Hyperliquid + Fear & Greed Index)
        │
        ▼
   Data Cleaning
        │
        ▼
 Feature Engineering
        │
        ▼
  Merge on Date (Sentiment Join)
        │
        ▼
 Exploratory Data Analysis (EDA)
        │
        ▼
  Machine Learning (Random Forest)
        │
        ▼
  Interactive Streamlit Dashboard
```

### Analysis Performed

- Profitability Analysis across sentiment classes
- Win Rate Analysis by market condition
- Trading Activity patterns (volume, frequency)
- Position Size impact on returns
- Long vs Short directional bias
- Trader Segmentation (top vs bottom performers)
- Random Forest Classification & Feature Importance

---

## Key Findings

| Finding | Insight |
|---|---|
| 🚀 Extreme Greed | Highest average profitability |
| 📉 Fear | Highest trading activity |
| 💰 Large Positions | ~21× higher profits vs small trades |
| 🎯 Trade Direction | 70.78% of ML prediction importance |
| 🧠 Top Traders | Consistently outperform across sentiment states |

### Trading Recommendations

1. **Follow momentum** — scale into positions during Extreme Greed phases.
2. **Trade volatility** — increase activity during Fear markets.
3. **Size by sentiment** — adjust position size to match prevailing conditions.
4. **Prioritize direction** — getting the long/short call right matters most.
5. **Study top traders** — analyze the habits of consistently profitable accounts.

---

## Machine Learning

**Model:** Random Forest Classifier

| Component | Detail |
|---|---|
| Features | Sentiment class, Fear & Greed value, Trade direction, Position size |
| Target | Win / Loss |
| Key Result | Trade Direction dominates with **70.78% feature importance** — far outweighing sentiment alone |

> **Insight:** Directional accuracy is the single strongest predictor of trade outcome in this dataset, suggesting that entry timing matters more than market sentiment for short-term trades.

---

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python 3.11 |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib |
| Machine Learning | scikit-learn |
| Dashboard | Streamlit |
| Notebook | Jupyter |

---

## Repository Structure

```
prime-Trade-analysis/
│
├── data/
│   ├── fear_greed_index.csv      ← Bitcoin Fear & Greed Index
│   └── historical_data.csv       ← Hyperliquid trade records
│
├── notebook/
│   └── 1.ipynb                   ← Full EDA + ML notebook
│
├── reports/                      ← Auto-generated analysis outputs
│
├── assets/                       ← Dashboard screenshots
│
├── dashboard.py                  ← Streamlit app
├── requirements.txt
└── README.md
```

---

## Quick Start

**1. Clone the repository**

```bash
git clone https://github.com/bhagy-patel1/prime-Trade-analysis.git
cd prime-Trade-analysis
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Launch the dashboard**

```bash
streamlit run dashboard.py
```

Open your browser at `http://localhost:8501`

---

## Generated Reports

After running the notebook or dashboard, the following files are exported to `reports/`:

| File | Contents |
|---|---|
| `sentiment_analysis_summary.csv` | Profitability stats by sentiment class |
| `trader_segmentation.csv` | Top vs bottom trader breakdown |
| `top_vs_bottom_traders.csv` | Head-to-head performance comparison |
| `model_feature_importance.csv` | ML feature importance scores |
| `analysis_report.html` | Full shareable HTML report |

---

## Future Improvements

- [ ] Time-series forecasting (LSTM / ARIMA)
- [ ] XGBoost & LightGBM model comparison
- [ ] Live crypto API integration (real-time sentiment feed)
- [ ] Docker deployment
- [ ] Cloud hosting (Streamlit Cloud / HuggingFace Spaces)
- [ ] LLM-powered trading insights via Claude API

---

## Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to your branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Author

<div align="center">

**Bhagy Tholiya**

*Computer Science Student · Data Science & Machine Learning*

[![GitHub](https://img.shields.io/badge/GitHub-bhagy--patel1-181717?style=flat-square&logo=github)](https://github.com/bhagy-patel1)

---

⭐ If this project was useful, consider giving it a star!

*Made with ❤️ by Bhagy Tholiya*

</div>
