# Thanksgiving-Alpha: US Holiday Seasonality Quantitative Research

Quantitative research pipeline for analyzing US equity seasonality around three recurring market holiday windows: **Traditional Thanksgiving / Black Friday** (**2000–2026**, 27 years), **Extended Cyber Monday** (**2000–2026**, 27 years), and the **Santa Claus Rally** (**2000–2025**, 26 years, upcoming 2026–2027 window Dec 24 – Jan 5).

> ⚠️ **Research & Educational Tool Only** — This repository provides empirical statistical analysis and reproducible market-calendar utilities. Historical seasonality does not guarantee future performance and does not constitute investment advice.

---

## 🎯 Overview & Three Analyzed Windows

1. **Thanksgiving Rally (`holiday: "US_THANKSGIVING"`, `days_before=3, days_after=1`, 2000–2026):**
   - **Window:** Monday Open → Black Friday Close (1:00 PM ET half-day session; NYSE closed Thursday).
   - **Empirical finding (27 years):** Equal-weighted (EW) portfolio seasonality is statistically significant across all 3 indices (**DJIA `p=0.0065`**, **NASDAQ-100 `p=0.0205`**, **S&P 500 `p=0.0181`**), with **87.7%–91.4%** of ranked stocks carrying positive medians. In **DJIA**, **6 of 29 stocks (`20.7%`) pass Benjamini-Hochberg FDR ($q < 0.05$)**: **`AAPL`**, **`HD`**, **`NKE`**, **`MCD`**, **`WMT`**, and **`UNH`**.

2. **Cyber Monday Window (`holiday: "US_THANKSGIVING"`, `days_before=3, days_after=2`, 2000–2026):**
   - **Window:** Monday Open → Cyber Monday Close (4:00 PM ET; `days_after` counts NYSE **trading days**, so Friday Black Friday is `+1` and Monday Cyber Monday is `+2`).
   - **Empirical finding (27 years):** Broad index medians still pull back relative to Friday (`^DJI` +0.80% → +0.26%, `^NDX` +1.11% → +0.60%, `^GSPC` +0.76% → +0.43%), though after adding 2026's strong Cyber Monday session, **all 3 EW index baskets achieve `p < 0.05`** (`p=0.0346` DJIA, `p=0.0170` NDX, `p=0.0477` S&P 500). At the individual stock level under BH FDR ($q < 0.05$), **`AMZN`** stands alone as statistically significant across both **DJIA (`q=0.0133`)** and **NASDAQ-100 (`q=0.0373`)** (`77.8%` win rate, `+3.54%` mean).

3. **Santa Claus Rally (`holiday: "SANTA_CLAUS_RALLY"`, `days_before=5, days_after=2`, 2000–2025):**
   - **Window:** Last 5 trading days of year $Y$ (Open) → First 2 trading days of year $Y+1$ (Close), incorporating NYSE Rule 7.2 (`sunday_to_monday` so Dec 31 remains a trading day when Jan 1 falls on Saturday).
   - **Empirical finding (26 years):** Strongest individual blue-chip hit rate: **7 of 29 ranked DJIA stocks (`24.1%`)** pass BH FDR ($q < 0.05$): **`DIS`**, **`JPM`**, **`V`**, **`CVX`**, **`VZ`**, **`MRK`**, and **`WMT`**, while the DJIA EW basket wins **`80.8%`** of years (`p=0.0088`) and outperforms `^DJI` in `73.1%` of years (`p=0.0006`).

---

## 📊 Key Empirical Results (2000–2026 Thanksgiving/Cyber Monday; 2000–2025 Santa Rally)

Thanksgiving & Cyber Monday cover **297 unique defined tickers** across DJIA (30), NASDAQ-100 (98), and S&P 500 (269): **264 unique ranked stocks** across **354 index evaluations** (**9,116** stock-year observations). Santa Claus Rally covers **244 unique ranked stocks** (8,742 observations).

| Window | Index | Ranked / Universe | Pos. Medians (%) | EW Portfolio Med / Mean | EW Win Rate (`p_wilcox`) | BH Sig. ($q < 0.05$) | Cap-Weighted Benchmark Med (`p`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Thanksgiving (27y)** | DJIA | 29 / 30 | 26 (89.7%) | **+0.80%** / +0.97% | **74.1%** (**0.0065**) | **6 (`AAPL,HD,NKE,MCD,WMT,UNH`)** | `^DJI` +0.80% (`0.0613`) |
| **Thanksgiving (27y)** | NASDAQ-100 | 81 / 98 | 71 (87.7%) | **+1.29%** / +1.04% | **74.1%** (**0.0205**) | 0 | `^NDX` +1.11% (**0.0366**) |
| **Thanksgiving (27y)** | S&P 500 | 244 / 269 | 223 (91.4%) | **+0.76%** / +1.06% | **74.1%** (**0.0181**) | 0 | `^GSPC` +0.76% (`0.0555`) |
| **Cyber Monday (27y)** | DJIA | 29 / 30 | 21 (72.4%) | **+0.60%** / +0.57% | 63.0% (**0.0346**) | **1 (`AMZN`)** | `^DJI` +0.26% (`0.2423`) |
| **Cyber Monday (27y)** | NASDAQ-100 | 81 / 98 | 62 (76.5%) | **+0.71%** / +0.76% | 70.4% (**0.0170**) | **1 (`AMZN`)** | `^NDX` +0.60% (`0.1054`) |
| **Cyber Monday (27y)** | S&P 500 | 244 / 269 | 171 (70.1%) | **+0.65%** / +0.48% | 63.0% (**0.0477**) | 0 | `^GSPC` +0.43% (`0.1868`) |
| **Santa Rally (26y)** | DJIA | 29 / 30 | 23 (79.3%) | **+0.90%** / +1.10% | **80.8%** (**0.0088**) | **7 (`DIS,JPM,V,CVX,VZ,MRK,WMT`)** | `^DJI` +0.97% (**0.0179**) |
| **Santa Rally (26y)** | NASDAQ-100 | 72 / 98 | 50 (69.4%) | +0.79% / +1.09% | 73.1% (`0.0553`) | 0 | `^NDX` +0.76% (`0.1135`) |
| **Santa Rally (26y)** | S&P 500 | 227 / 269 | 169 (74.4%) | **+0.87%** / +0.93% | **80.8%** (**0.0167**) | 0 | `^GSPC` +0.94% (**0.0355**) |

### 2026 Standalone Out-of-Sample & Upcoming Dates
- **2026 Thanksgiving (`2026-11-23 → 2026-11-27`):** Historic breadth/value outperformance over mega-cap tech: **DJIA EW +3.71%** (`86.7%` WR, 2nd best since 2000; `^DJI +3.12%`), **S&P 500 EW +2.78%** (`84.2%` WR, 2nd best since 2000; `^GSPC +0.97%`, `SPY +0.55%`), and **NASDAQ-100 EW +1.81%** (`66.7%` WR) even though cap-weighted `^NDX` (`-0.61%`) and `QQQ` (`-0.76%`) slipped on semiconductor weakness (`NVDA -9.91%`, `LRCX -11.27%`, `AMD -10.98%`).
- **2026 Cyber Monday (`2026-11-23 → 2026-11-30`):** Broad markets held/extended strength on Monday: **DJIA EW +3.44%** (`90.0%` WR — #1 best DJIA Cyber Monday since 2000), **S&P 500 EW +2.62%** (`85.4%` WR, `^GSPC +1.62%`), and **NASDAQ-100 EW +1.86%** (`^NDX` reversed to `+0.66%`).
- **Upcoming Seasonal Windows:**
  - **2026–2027 Santa Claus Rally:** Enter **Thu Dec 24, 2026 (9:30 AM ET Open, 1:00 PM half-day)** → Exit **Tue Jan 5, 2027 (4:00 PM ET Close)** *(NYSE closed Fri Jan 1, 2027)*.
  - **2027 Thanksgiving / Cyber Monday (Thu Nov 25, 2027):** Enter **Mon Nov 22, 2027 (Open)** → Exit **Fri Nov 26, 2027 (1:00 PM ET)** or **Mon Nov 29, 2027 (4:00 PM ET)**.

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

# Run DJIA 27-year (2000-2026) Thanksgiving analysis
poetry run python -m tgalpha.cli configs/djia_25years.yaml --top=10
```

You can also run any preset configuration via `python -m tgalpha.cli <config.yaml>`:
- Thanksgiving (`2000–2026`): `configs/djia_25years.yaml`, `configs/nasdaq100_25years.yaml`, `configs/sp500_25years.yaml`
- Cyber Monday (`2000–2026`): `configs/djia_cyber_monday.yaml`, `configs/nasdaq100_cyber_monday.yaml`, `configs/sp500_cyber_monday.yaml`
- Santa Claus Rally (`2000–2025`): `configs/djia_santa_rally.yaml`, `configs/nasdaq100_santa_rally.yaml`, `configs/sp500_santa_rally.yaml`
- Long-history example (`1990–2026`): `make run` (`configs/example_djia.yaml --top=20`)

---

## 💻 Example CLI Output (`configs/djia_25years.yaml`)

```text
Analyzing 30 symbols from 2000 to 2026...
Collected 779 return observations across 30 symbols
Universe contained 30 symbols; 0 had no data, 1 excluded (< 15 observations); 29 ranked

Top 30 symbols by median return:
symbol  n  median_return  win_rate  p_value_corrected sig    sharpe
  AAPL 27       0.025361  0.703704           0.040617 ***  0.473324
  AMZN 27       0.016909  0.740741           0.051388      0.451366
    HD 27       0.014978  0.777778           0.040617 ***  0.454852
   UNH 27       0.013981  0.740741           0.045083 ***  0.428259
     V 19       0.012510  0.631579           0.087380      0.354970
   NKE 27       0.011769  0.777778           0.040617 ***  0.431468
   HON 27       0.011260  0.703704           0.118449      0.271983
    BA 27       0.010951  0.703704           0.093314      0.249612
    VZ 27       0.010881  0.629630           0.051388      0.427383
   MMM 27       0.009787  0.666667           0.051388      0.353369
   ...
   MCD 27       0.009159  0.740741           0.040617 ***  0.489544
   WMT 27       0.008421  0.666667           0.040617 ***  0.366656

*** = Statistically significant after Benjamini-Hochberg correction (FDR < 0.05)

Statistical Summary:
  - 6 of 29 stocks show statistically significant positive returns
  - 20.7% pass significance test (Wilcoxon + BH correction)

Portfolio / Index-Level Seasonality (Equal-Weighted Across Years):
  - Years: 27 | Median: +0.80% | Mean: +0.97% | Win Rate: 74.1% | Wilcoxon p: 0.0065 | t-test p: 0.0322

Benchmark Comparison:
  - ^DJI (n=27): Median: +0.80% | Mean: +0.67% | Win Rate: 66.7% | Wilcoxon p: 0.0613
  - SPY (n=27): Median: +0.59% | Mean: +0.63% | Win Rate: 70.4% | Wilcoxon p: 0.0583
  - Equal-Weighted Alpha vs ^DJI (n=27): Median: +0.17% | Mean: +0.30% | Beat Rate: 70.4% | Wilcoxon p: 0.0093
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
│   ├── ranking.py               # Per-symbol statistics, (symbol, year) dedup & custom sort
│   ├── report.py                 # Parquet / CSV / HTML report export
│   ├── stats.py                  # Window date resolution & Open-to-Close return computation
│   ├── stats_tests.py            # Wilcoxon, t-test, BH FDR, bootstrap CI, Sharpe (rf=0.0004) vs effect size
│   ├── universe.py               # Deduplicated DJIA (30), NASDAQ-100 (98), S&P 500 (269) universes
│   └── data_providers/
│       ├── base.py               # Abstract PriceProvider interface
│       └── yahoo.py              # Yahoo Finance fetcher + local Parquet covering cache
├── configs/                      # YAML presets (25years, cyber_monday, santa_rally, example, test_small)
├── tests/                        # 47 pytest unit tests across calendar, coverage, holidays, ranking, stats, universe
├── _thanks/                      # Detailed Thanksgiving 27-year index reports & comparison
├── _cyberm/                      # Comprehensive Cyber Monday analysis (2000-2026)
├── _santa/                       # Santa Claus Rally comparison & summary logs (2000-2025)
├── EXECUTIVE_SUMMARY.md          # Main English executive summary (2000-2026 + 2026 recap + Santa 2026)
├── EXECUTIVE_SUMMARY_CS.md       # Main Czech executive summary (2000-2026 + 2026 recap + Santa 2026)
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
