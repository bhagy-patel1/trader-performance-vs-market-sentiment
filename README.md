# Trader Performance vs Market Sentiment Analysis

## 🚀 Quick Start

```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies (if needed)
pip install -r requirements.txt

# Run the interactive dashboard
streamlit run dashboard.py
```

The dashboard will open at `http://localhost:8501` with interactive filters, KPI metrics, and real-time analysis.

---

## Overview

This project analyzes the relationship between Bitcoin market sentiment and trader performance using Hyperliquid historical trade data and the Bitcoin Fear & Greed Index.

The goal is to understand how market sentiment influences trader profitability, trading behavior, and decision-making, and to derive actionable trading insights.

**Dataset:** 174,327 trades across 5 sentiment classifications  
**Key Finding:** Trade direction (70.78%) is 10x more predictive than sentiment (0.69%)

---

## Datasets

### Bitcoin Fear & Greed Index

Contains daily market sentiment classifications:

- Extreme Fear
- Fear
- Neutral
- Greed
- Extreme Greed

Columns:

- `date`
- `classification`
- `value`

### Hyperliquid Historical Trader Data

Contains trade-level information including:

- `Account`
- `Coin`
- `Execution Price`
- `Size USD`
- `Side`
- `Direction`
- `Closed PnL`
- `Timestamp`

---

## Project Workflow

### Data Preparation

- Loaded and inspected both datasets
- Checked missing values and duplicates
- Converted timestamps to daily dates
- Merged trader data with sentiment data using date
- Created profitability indicator (`win`)

### Analyses Performed

1. **Profitability by Market Sentiment**
   - Average PnL
   - Median PnL
   - Total PnL

2. **Win Rate by Market Sentiment**
   - Win Rate (%)

3. **Trading Activity Analysis**
   - Number of Trades
   - Trading Volume (USD)

4. **Long vs Short Bias Analysis**
   - Long Trade Count
   - Short Trade Count
   - Long Position Ratio (%)

5. **Position Size Analysis**
   - Average Position Size
   - Median Position Size
   - Total Position Size

6. **Trader Segmentation**
   - Large vs Small Position Traders
   - Frequent vs Infrequent Traders
   - Top vs Bottom Traders

7. **Predictive Modeling (Bonus)**
   - Random Forest classifier to predict trade profitability
   - Features: sentiment, index value, direction, position size
   - Target: `win`
   - Evaluation: accuracy, classification report, feature importance

---

## Key Findings

1. **Extreme Greed Drives Profitability** — Extreme Greed sentiment shows the highest win rate (46.49%), indicating traders are most successful during peak bullish conditions.

2. **Fear Conditions Generate Maximum Activity** — Fear periods dominate trading activity with 61,837 trades and $483.3M volume—significantly higher than other sentiments.

3. **Position Sizing Inversely Correlates with Sentiment** — Fear periods see the largest average positions ($7,816), while Extreme Greed sees the smallest ($3,112). Risk appetite decreases as confidence increases.

4. **Directional Bias Varies by Sentiment** — Extreme Fear shows the strongest long bias (51.81%), while Extreme Greed shows short bias (46.29%). Traders show contrarian behavior.

5. **Top Traders Outperform Consistently** — Top 20 traders generated $10.2M PnL with 42.81% win rate vs. bottom 20 traders' $1.1M and 36.73%. This 9.5x performance gap shows skill matters.

6. **Position Size is the Key Profitability Driver** — Large position traders earn ~21x more ($93.12 vs $4.38 per trade) despite similar win rates. Size management is critical for absolute returns.

7. **Trade Direction Dominates Profitability Prediction** — The Random Forest model shows trade direction (70.78% importance) is by far the most predictive feature. Getting direction right matters more than sentiment timing.

---

## 💡 Strategy Recommendations

### Strategy 1: Trend-Following During Extreme Greed
Trade trend-following strategies during Extreme Greed periods (46.49% win rate). Use larger positions to capture peak market momentum when confidence is highest.

### Strategy 2: Volatility Trading During Fear
Execute mean-reversion and volatility strategies during Fear conditions. High trading volume ($483.3M) and activity create opportunities, but apply stricter risk management as fear periods show lower win rates (42.08%).

### Strategy 3: Position Sizing Based on Sentiment
Scale position size inversely with greed sentiment. Increase size during fear/extreme fear, decrease during greed/extreme greed. This matches successful trader behavior observed in the data.

### Strategy 4: Directional Accuracy Focus
Prioritize directional accuracy over sentiment timing. Since direction has 70.78% predictive importance, a 55% directional win rate will outperform most sentiment-based strategies.

### Strategy 5: Emulate Top Trader Behavior
Top traders maintain 42.81% win rates across all sentiments. Focus on consistent, disciplined execution rather than sentiment-dependent tactics. Emotional markets favor prepared traders.

---

## Technologies Used

- Python 3.11
- Pandas (data manipulation)
- NumPy (numerical computing)
- Matplotlib (visualization)
- Seaborn (styled plots)
- Scikit-Learn (Random Forest modeling)
- Streamlit (interactive dashboard)
- Jupyter Notebook (exploratory analysis)

---

## 📊 Dashboard Features

The interactive Streamlit dashboard includes:

- **Sentiment Filter** — Select one or multiple sentiment classifications to analyze
- **Date Range Picker** — Filter trades by custom date range
- **Direction Filter** — Analyze Long, Short, or all trades
- **KPI Metrics** — 6 key cards: Total Trades, Total PnL, Win Rate %, Unique Traders, Avg Trade Size, Avg PnL/Trade
- **Sentiment Summary Table** — Aggregated metrics by classification
- **4-Chart Grid** — Avg PnL by sentiment, Win Rate by sentiment, Trade Count, Position Size distribution
- **Trade Direction Analysis** — Stacked bar chart showing Long vs Short mix by sentiment
- **Top vs Bottom Traders** — Performance comparison of top 10 and bottom 10 traders
- **Raw Data Explorer** — Browse filtered trade-level details (first 200 rows)

---

## 📈 Output Files & Reports

All analysis results are saved in the `reports/` folder:

- **`sentiment_analysis_summary.csv`** — Performance metrics by sentiment classification
- **`trader_segmentation.csv`** — Large vs small trader performance comparison
- **`top_vs_bottom_traders.csv`** — Top 20 vs bottom 20 trader profitability
- **`model_feature_importance.csv`** — Feature importance scores from Random Forest model
- **`analysis_report.html`** — Professional HTML report with tables, findings, and recommendations (open in browser)

---

## Repository Structure

```text
prime-Trade-analysis/
├── .venv/
├── dashboard.py
├── data/
│   ├── fear_greed_index.csv
│   └── historical_data.csv
├── notebook/
│   └── 1.ipynb
├── reports/
├── requirements.txt
└── README.md
```

---

## How to Run

### Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Run the Streamlit Dashboard

```powershell
streamlit run dashboard.py
```

### Launch the Notebook

```powershell
jupyter notebook
```

Then open `notebook/1.ipynb`.

---

## 🔄 Git & Version Control

### Initialize Git Repository

```powershell
cd d:\prime-Trade-analysis

# Initialize git
git init

# Configure user
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Add all files
git add .

# Initial commit
git commit -m "Initial commit: Project structure and dependencies"
```

### Phase-Wise Commits

Follow this commit strategy to track project development stages:

#### **Phase 1: Infrastructure Setup** ✅
```powershell
git add requirements.txt .venv/
git commit -m "Phase 1: Setup Python environment with 45 packages (Streamlit, Pandas, NumPy, etc.)"
```

#### **Phase 2: Data Pipeline & Path Resolution** ✅
```powershell
git add data/ dashboard.py
git commit -m "Phase 2: Fix file paths with pathlib, load and merge fear_greed_index.csv + historical_data.csv"
```

#### **Phase 3: Dashboard Development** ✅
```powershell
git add dashboard.py
git commit -m "Phase 3: Build interactive dashboard with filters, 6 KPI metrics, charts, and trader analysis"
```

#### **Phase 4: Documentation** ✅
```powershell
git add README.md
git commit -m "Phase 4: Add comprehensive project documentation with setup guide and analysis descriptions"
```

#### **Phase 5: Report Generation** ✅
```powershell
git add reports/
git commit -m "Phase 5: Generate analysis reports - CSV summaries (sentiment, traders, features) + HTML report"
```

#### **Phase 6: Final Enhancements** ✅
```powershell
git add README.md
git commit -m "Phase 6: Final touches - update README, add git workflow, troubleshooting guide"
```

### View Commit History

```powershell
# View all commits
git log --oneline

# View detailed commits with authors
git log --oneline --decorate

# View last 10 commits
git log --oneline -n 10

# View changes in specific commit
git show <commit-hash>
```

### Create Release Tag

```powershell
# Tag current version
git tag -a v1.0 -m "Release v1.0: Trader Performance vs Market Sentiment Analysis Dashboard"

# View all tags
git tag -l

# Push tags to remote
git push origin --tags
```

### .gitignore Setup

Create `.gitignore` in project root:

```powershell
# Create .gitignore file
$content = @"
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
*.egg-info/
dist/
build/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Streamlit
.streamlit/
*.streamlit.run

# OS
.DS_Store
Thumbs.db

# Temp & Cache
*.tmp
.cache/
*.log
"@

$content | Out-File -Encoding UTF8 .gitignore
git add .gitignore
git commit -m "Add .gitignore file"
```

### Push to GitHub/GitLab

```powershell
# Create repository on GitHub first, then:

# Add remote
git remote add origin https://github.com/yourusername/prime-Trade-analysis.git

# Verify remote added
git remote -v

# Push main branch
git branch -M main
git push -u origin main

# Push all commits and tags
git push origin main --tags
```

### Useful Git Commands

```powershell
# Check status
git status

# View branch information
git branch -a

# Create new branch for feature
git checkout -b feature/new-feature

# Switch between branches
git checkout main

# Merge branch to main
git merge feature/new-feature

# Delete branch after merge
git branch -d feature/new-feature

# Amend last commit
git commit --amend -m "Updated message"

# View diff between commits
git diff <commit1> <commit2>
```

---

## Author

**Bhagy Tholiya**

Data Science / Analytics Intern Assignment – Primetrade.ai
