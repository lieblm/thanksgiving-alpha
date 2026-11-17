# Thanksgiving-Alpha: US Holiday Seasonality Quantitative Research

Quantitative research pipeline for analyzing US equity seasonality around three recurring market holiday windows across 26 years (**2000–2025**): **Traditional Thanksgiving / Black Friday**, **Extended Cyber Monday**, and the **Santa Claus Rally**.

> ⚠️ **Research & Educational Tool Only** — This repository provides empirical statistical analysis and reproducible market-calendar utilities. Historical seasonality does not guarantee future performance and does not constitute investment advice.

---

## 🎯 Overview & Three Analyzed Windows

1. **Thanksgiving Rally (`holiday: "US_THANKSGIVING"`, `days_before=3, days_after=1`):**
   - **Window:** Monday Open → Black Friday Close (1:00 PM ET half-day session; NYSE closed Thursday).
   - **Empirical finding (2000–2025):** Broad equal-weighted (EW) portfolio seasonality is statistically significant across all 3 indices (**DJIA `p=0.0110`**, **NASDAQ-100 `p=0.0279`**, **S&P 500 `p=0.0279`**), with **86–91%** of stocks carrying positive medians; 0 individual stocks survive Benjamini-Hochberg FDR ($q < 0.05$), showing the edge is predominantly market/basket-wide.

2. **Cyber Monday Window (`holiday: "US_THANKSGIVING"`, `days_before=3, days_after=2`):**
   - **Window:** Monday Open → Cyber Monday Close (4:00 PM ET; `days_after` counts NYSE **trading days**, so Friday Black Friday is `+1` and Monday Cyber Monday is `+2`).
   - **Empirical finding (2000–2025):** Broad market returns peak on Black Friday and partially mean-revert by Cyber Monday (`^DJI` median `+0.72% → +0.25%`, `^NDX` `+1.12% → +0.47%`, `^GSPC` `+0.71% → +0.31%`). Only **2 unique stocks** remain statistically significant after BH correction ($q < 0.05$): **`AMZN`** (DJIA `q=0.0086`, NASDAQ-100 `q=0.0239`; `80.8%` win rate, `+1.72%` median) and **`MNST`** (NASDAQ-100 `q=0.0488`; `80.8%` win rate, `+1.68%` median).

3. **Santa Claus Rally (`holiday: "SANTA_CLAUS_RALLY"`, `days_before=5, days_after=2`):**
   - **Window:** Last 5 trading days of year $Y$ (Open) → First 2 trading days of year $Y+1$ (Close), incorporating NYSE Rule 7.2 (`sunday_to_monday` so Dec 31 remains a trading day when Jan 1 falls on Saturday).
   - **Empirical finding (2000–2025):** Strongest single-stock significance: **7 of 29 ranked DJIA stocks (`24.1%`)** pass BH FDR ($q < 0.05$): **`DIS`**, **`JPM`**, **`V`**, **`CVX`**, **`VZ`**, **`MRK`**, and **`WMT`**, while the DJIA EW basket wins **`80.8%`** of years (`p=0.0088`) and outperforms `^DJI` in `73.1%` of years (`p=0.0006`).

---

## 📊 Key Empirical Results (2000–2025, 26 Years)

Coverage spans **297 unique defined tickers** across DJIA (30), NASDAQ-100 (98), and S&P 500 (269): **262 unique ranked stocks** (8,730 stock-year observations) in Thanksgiving & Cyber Monday, and **244 unique ranked stocks** (8,742 observations) in Santa Claus Rally.

| Window | Index | Ranked / Universe | Pos. Medians (%) | EW Portfolio Med / Mean | EW Win Rate (`p_wilcox`) | BH Sig. ($q < 0.05$) | Cap-Weighted Benchmark Med (`p`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Thanksgiving** | DJIA | 29 / 30 | 25 (86.2%) | **+0.79%** / +0.86% | 73.1% (**0.0110**) | 0 | `^DJI` +0.72% (`0.0907`) |
| **Thanksgiving** | NASDAQ-100 | 81 / 98 | 73 (90.1%) | **+1.28%** / +1.01% | 73.1% (**0.0279**) | 0 | `^NDX` +1.12% (**0.0334**) |
| **Thanksgiving** | S&P 500 | 242 / 269 | 219 (90.5%) | **+0.73%** / +0.99% | 73.1% (**0.0279**) | 0 | `^GSPC` +0.71% (`0.0714`) |
| **Cyber Monday** | DJIA | 29 / 30 | 19 (65.5%) | +0.53% / +0.45% | 61.5% (`0.0582`) | **1 (`AMZN`)** | `^DJI` +0.25% (`0.3355`) |
| **Cyber Monday** | NASDAQ-100 | 81 / 98 | 59 (72.8%) | **+0.70%** / +0.72% | 69.2% (**0.0279**) | **2 (`AMZN, MNST`)** | `^NDX` +0.47% (`0.1236`) |
| **Cyber Monday** | S&P 500 | 242 / 269 | 151 (62.4%) | +0.40% / +0.39% | 61.5% (`0.0750`) | 0 | `^GSPC` +0.31% (`0.2496`) |
| **Santa Rally** | DJIA | 29 / 30 | 23 (79.3%) | **+0.90%** / +1.10% | **80.8%** (**0.0088**) | **7 (24.1%)** | `^DJI` +0.97% (**0.0179**) |
| **Santa Rally** | NASDAQ-100 | 72 / 98 | 50 (69.4%) | +0.79% / +1.09% | 73.1% (`0.0553`) | 0 | `^NDX` +0.76% (`0.1135`) |
| **Santa Rally** | S&P 500 | 227 / 269 | 169 (74.4%) | **+0.87%** / +0.93% | **80.8%** (**0.0167**) | 0 | `^GSPC` +0.94% (**0.0355**) |

### 2025 Standalone Out-of-Sample & 2026 Calendar
- **2025 Out-of-Sample Highlights:** Thanksgiving 2025 posted top-3 historical gains (EW mean: DJIA **+3.20%**, NASDAQ-100 **+3.41%**, S&P 500 **+2.61%**; 86–90% win rates). On Cyber Monday 2025, `AMZN` (`+5.09%`) and `MNST` (`+5.19%`) beat broad indices. In Santa Rally 2025, all **7/7 BH-significant DJIA stocks** finished positive (mean `+2.40%` vs `SPY -0.03%`).
- **Upcoming Thanksgiving 2026 Schedule (Thu Nov 26, 2026):**
  - **Thanksgiving:** Enter **Mon Nov 23, 2026 (Open)** → Exit **Fri Nov 27, 2026 (1:00 PM ET Close)**
  - **Cyber Monday:** Enter **Mon Nov 23, 2026 (Open)** → Exit **Mon Nov 30, 2026 (4:00 PM ET Close)**
  - **Santa Claus Rally:** Enter **Thu Dec 24, 2026 (Open, 1:00 PM ET half-day)** → Exit **Tue Jan 5, 2027 (Close)**

---

## 🛠️ Installation & Quick Start

Requires Python 3.11+ (managed via Poetry or `.venv`).

```bash
# Clone repository
git clone https://github.com/lieblm/thanksgiving-alpha.git
cd thanksgiving-alpha

# Install dependencies with Poetry
poetry install

# Run quick test suite & quality checks
make test
make lint

# Run DJIA 26-year (2000-2025) Thanksgiving analysis
poetry run python -m tgalpha.cli configs/djia_25years.yaml --top=10
```

You can also run any preset configuration via `python -m tgalpha.cli <config.yaml>`:
- Thanksgiving (`2000–2025`): `configs/djia_25years.yaml`, `configs/nasdaq100_25years.yaml`, `configs/sp500_25years.yaml`
- Cyber Monday (`2000–2025`): `configs/djia_cyber_monday.yaml`, `configs/nasdaq100_cyber_monday.yaml`, `configs/sp500_cyber_monday.yaml`
- Santa Claus Rally (`2000–2025`): `configs/djia_santa_rally.yaml`, `configs/nasdaq100_santa_rally.yaml`, `configs/sp500_santa_rally.yaml`
- Long-history example (`1990–2025`): `make run` (`configs/example_djia.yaml --top=20`)

---

## 💻 Example CLI Output (`configs/djia_25years.yaml --top=10`)

```text
Analyzing 30 symbols from 2000 to 2025...
Collected 749 return observations across 30 symbols
Universe contained 30 symbols; 0 had no data, 1 excluded (< 15 observations); 29 ranked

Top 10 symbols by median return:
symbol  n  median_return  win_rate  p_value_corrected sig   sharpe
  AAPL 26       0.022681  0.692308           0.057060     0.453459
  AMZN 26       0.017835  0.769231           0.057060     0.489676
    HD 26       0.013793  0.769231           0.057060     0.417203
   UNH 26       0.013054  0.730769           0.069207     0.379838
   NKE 26       0.011569  0.769231           0.057060     0.386307
     V 18       0.011418  0.611111           0.143436     0.281745
    VZ 26       0.010190  0.615385           0.084614     0.404589
   HON 26       0.009546  0.692308           0.179266     0.231948
    BA 26       0.009518  0.692308           0.143436     0.210179
   MCD 26       0.008895  0.730769           0.057060     0.444209

*** = Statistically significant after Benjamini-Hochberg correction (FDR < 0.05)

Full results saved to data/outputs/

Statistical Summary:
  - 0 of 29 stocks show statistically significant positive returns
  - 0.0% pass significance test (Wilcoxon + BH correction)

Portfolio / Index-Level Seasonality (Equal-Weighted Across Years):
  - Years: 26 | Median: +0.79% | Mean: +0.86% | Win Rate: 73.1% | Wilcoxon p: 0.0110 | t-test p: 0.0513

Benchmark Comparison:
  - ^DJI (n=26): Median: +0.72% | Mean: +0.57% | Win Rate: 65.4% | Wilcoxon p: 0.0907
  - SPY (n=26): Median: +0.62% | Mean: +0.64% | Win Rate: 69.2% | Wilcoxon p: 0.0679
  - Equal-Weighted Alpha vs ^DJI (n=26): Median: +0.14% | Mean: +0.29% | Beat Rate: 69.2% | Wilcoxon p: 0.0167
```

---

## 📁 Project Structure

```text
thanksgiving-alpha/
├── src/tgalpha/
│   ├── calendar_utils.py         # NYSE calendar, Rule 7.2 New Year's Day & special closures
│   ├── cli.py                    # Single-fetch analysis runner, portfolio & benchmark tests
│   ├── config.py                 # Pydantic configuration schema
│   ├── coverage.py               # Annual coverage completeness vs configured universe size
│   ├── holidays.py               # US Thanksgiving rule & date helper
│   ├── ranking.py                # Per-symbol statistics, (symbol, year) dedup & custom sort
│   ├── report.py                 # Parquet / CSV / HTML report export
│   ├── stats.py                  # Window date resolution & Open-to-Close return computation
│   ├── stats_tests.py            # Wilcoxon, t-test, BH FDR, bootstrap CI, Sharpe (rf=0.0004) vs effect size
│   ├── universe.py               # Deduplicated DJIA (30), NASDAQ-100 (98), S&P 500 (269) universes
│   └── data_providers/
│       ├── base.py               # Abstract PriceProvider interface
│       └── yahoo.py              # Yahoo Finance fetcher + local Parquet covering cache
├── configs/                      # YAML presets (25years, cyber_monday, santa_rally, example, test_small)
├── tests/                        # 47 pytest unit tests across calendar, coverage, holidays, ranking, stats, universe
├── _thanks/                      # Detailed Thanksgiving 26-year index reports & comparison
├── _cyberm/                      # Comprehensive Cyber Monday analysis (2000-2025)
├── _santa/                       # Santa Claus Rally comparison & summary logs
├── EXECUTIVE_SUMMARY.md          # Main English executive summary (2000-2025 + 2025 + 2026)
├── EXECUTIVE_SUMMARY_CS.md       # Main Czech executive summary (2000-2025 + 2025 + 2026)
├── EXECUTIVE_SUMMARY_SANTA_RALLY.md / _CS.md
├── STATISTICAL_RESULTS_SUMMARY.md
└── REFERENCES.md
```

---

## 🔬 Methodology & Verification

- **Return Formula:** Raw percentage return from window entry Open (`P_open`) to window exit Close (`P_close`): `(P_close / P_open) - 1.0`, validated for finiteness and positive entry price.
- **Hypothesis Testing:** One-sided Wilcoxon signed-rank test ($H_1: \text{median} > 0$), one-sided Student's t-test, and Benjamini-Hochberg FDR control ($q < 0.05$) separately within each index, plus equal-weighted portfolio seasonality and paired alpha vs cap-weighted indices (`^DJI`, `^NDX`, `^GSPC`) and ETFs (`SPY`, `QQQ`).
- **Sharpe vs. Effect Size:** `effect_size` measures $\mu / \sigma$, while `sharpe` subtracts a prorated ~2.5% annualized risk-free benchmark (`rf = 0.0004` per window).
- **Quality Suite:** Verified with **47 unit tests** (`pytest`), `ruff`, `black`, and `mypy`.

---

## 📚 Documentation Index

- **Executive Summaries:** [`EXECUTIVE_SUMMARY.md`](EXECUTIVE_SUMMARY.md) (EN) | [`EXECUTIVE_SUMMARY_CS.md`](EXECUTIVE_SUMMARY_CS.md) (CS)
- **Santa Claus Rally Summaries:** [`EXECUTIVE_SUMMARY_SANTA_RALLY.md`](EXECUTIVE_SUMMARY_SANTA_RALLY.md) (EN) | [`EXECUTIVE_SUMMARY_SANTA_RALLY_CS.md`](EXECUTIVE_SUMMARY_SANTA_RALLY_CS.md) (CS)
- **Statistical Reference:** [`STATISTICAL_RESULTS_SUMMARY.md`](STATISTICAL_RESULTS_SUMMARY.md) | [`REFERENCES.md`](REFERENCES.md)
- **Thanksgiving Reports:** [`_thanks/ANALYSIS_25YEARS.md`](_thanks/ANALYSIS_25YEARS.md) | [`_thanks/ANALYSIS_NASDAQ100_25YEARS.md`](_thanks/ANALYSIS_NASDAQ100_25YEARS.md) | [`_thanks/ANALYSIS_SP500_25YEARS.md`](_thanks/ANALYSIS_SP500_25YEARS.md)
- **Cyber Monday & Comparisons:** [`_cyberm/COMPREHENSIVE_CYBER_MONDAY_ANALYSIS.md`](_cyberm/COMPREHENSIVE_CYBER_MONDAY_ANALYSIS.md) | [`_thanks/COMPARISON_CYBER_MONDAY_VS_THANKSGIVING.md`](_thanks/COMPARISON_CYBER_MONDAY_VS_THANKSGIVING.md) | [`_santa/ANALYSIS_SANTA_RALLY_COMPARISON.md`](_santa/ANALYSIS_SANTA_RALLY_COMPARISON.md)

---

## 📄 License

MIT License — see [`LICENSE`](LICENSE). Citation metadata in [`CITATION.cff`](CITATION.cff).
