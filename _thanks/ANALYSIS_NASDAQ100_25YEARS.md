# NASDAQ-100: 26-Year Thanksgiving Seasonality Analysis (2000–2025)

**Index:** NASDAQ-100 (`^NDX` / `QQQ` / 98 Unique Symbols)  
**Period:** 2000–2025 (26 years, including 2025 standalone evaluation)  
**Window:** `days_before = 3`, `days_after = 1` (Monday Open → Black Friday Close at 1:00 PM ET)  
**Minimum Trades Filter:** `min_trades = 10` (`81` ranked; `3` no data; `14` `< 10` observations)  
**Total Stock-Year Observations:** 1,957 across 95 observed symbols

---

## 🎯 Executive Summary

- **Broadest Positive Skew Among Major Indices:** **73 of 81 ranked NASDAQ-100 stocks (90.1%)** exhibit a positive historical median return over 2000–2025, with **71 of 81 (87.7%)** showing a positive mean return.
- **Strongest Benchmark & Portfolio Signal:** Unlike DJIA and S&P 500 (where only the equal-weighted portfolios reach `p < 0.05`), **both** the NASDAQ-100 Equal-Weighted (EW) portfolio AND the cap-weighted benchmarks (`^NDX`, `QQQ`) are statistically significant over 26 years:
  - **NASDAQ-100 EW Portfolio:** Median **`+1.28%`**, Mean **`+1.01%`**, Win Rate **`73.1%`**, Wilcoxon **`p = 0.0279`**, t-test **`p = 0.0394`**.
  - **Benchmark `^NDX`:** Median **`+1.12%`**, Mean `+0.73%`, Win Rate `65.4%`, Wilcoxon **`p = 0.0334`**.
  - **Benchmark `QQQ`:** Median **`+1.06%`**, Mean `+0.70%`, Win Rate `61.5%`, Wilcoxon **`p = 0.0376`**.
- **Individual BH-FDR Correction:** `0 of 81` individual stocks pass $q < 0.05$ after Benjamini-Hochberg penalty across 81 tests (lowest: `MNST` at $q = 0.1078$ with `84.6%` win rate), underscoring that NASDAQ-100 Thanksgiving exposure works best via an equal-weighted growth/consumer basket or `QQQ`.
- **Universe Audit Fix:** Duplicate `"MELI"` entry in `NASDAQ100_DEFAULT` was removed (`98` unique symbols instead of `99`), preventing inflated observation counts and coverage double-counting.

---

## 📊 Portfolio, Benchmarks & Coverage Trajectory (2000–2025)

| Series / Metric | `n` Years | Median Return | Mean Return | Win Rate | Wilcoxon `p` | t-test `p` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **NASDAQ-100 EW Portfolio** | 26 | **+1.28%** | **+1.01%** | **73.1%** | **0.0279** | **0.0394** |
| **Benchmark `^NDX`** | 26 | +1.12% | +0.73% | 65.4% | **0.0334** | — |
| **Benchmark `QQQ`** | 26 | +1.06% | +0.70% | 61.5% | **0.0376** | — |
| **EW Alpha vs `^NDX`** | 26 | +0.16% | +0.28% | 61.5% | 0.0825 | — |

### Data Coverage & Exclusions (`universe_size = 98`)
- **Average Completeness:** **76.8%** (`54` stocks with full 26-year history).
- **Milestones:** `2000`: 54/98 (**55.1%**), `2005`: 62/98 (**63.3%**), `2010`: 72/98 (**73.5%**), `2015`: 79/98 (**80.6%**), `2020`: 90/98 (**91.8%**), `2024–2025`: 95/98 (**96.9%**).
- **Excluded — No Yahoo Finance History (`3`):** `SGEN`, `EA`, `ANSS`.
- **Excluded — `< 10` Observations (`14`):** `CRWD, ARM, DDOG, ZS, SNOW, PLTR, MNDY, PDD, DASH, ABNB, MRNA, GEHC, ZM, LCID`.

### Extreme & Recent Years (NASDAQ-100 EW Portfolio)
- **Top 3 Years:** `2008` (`+10.55%`), `2003` (`+3.47%`), **`2025` (`+3.41%`)**
- **Bottom 3 Years:** `2011` (`-3.91%`), `2021` (`-3.79%`, Omicron shock), `2018` (`-3.56%`)
- **Recent 6-Year Trajectory (2020–2025):**
  - `2020`: Mean `+3.14%` (Med `+2.21%`, WR `75.6%`)
  - `2021`: Mean `-3.79%` (Med `-3.87%`, WR `8.6%`)
  - `2022`: Mean `+1.29%` (Med `+1.51%`, WR `72.0%`)
  - `2023`: Mean `+1.41%` (Med `+1.22%`, WR `80.0%`)
  - `2024`: Mean `-0.41%` (Med `+0.02%`, WR `50.5%`)
  - `2025`: Mean **`+3.41%`** (Med **`+2.71%`**, WR **`86.3%`**)

---

## 🏆 Top 15 & Bottom 5 NASDAQ-100 Stocks (2000–2025, `min_trades=10`)

### Top 15 by Median Return
| Rank | Symbol | `n` | Median | Mean | Std Dev | Win Rate | Wilcoxon `p` | BH $q$-val | Effect Size | Sharpe (`rf=0.0004`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `ENPH` | 14 | **+3.62%** | +3.60% | 9.07% | 71.4% | 0.1629 | 0.3016 | +0.396 | +0.392 |
| 2 | `PANW` | 14 | **+2.80%** | +1.99% | 6.54% | 71.4% | 0.0765 | 0.2138 | +0.304 | +0.298 |
| 3 | `AVGO` | 17 | **+2.49%** | +2.24% | 4.63% | 70.6% | 0.0319 | 0.1426 | +0.484 | +0.475 |
| 4 | `AMAT` | 26 | **+2.31%** | +2.64% | 5.11% | 69.2% | 0.0036 | 0.1182 | +0.516 | +0.508 |
| 5 | `AAPL` | 26 | **+2.27%** | +1.83% | 3.96% | 69.2% | 0.0076 | 0.1182 | +0.464 | +0.453 |
| 6 | `MNST` | 26 | **+2.24%** | +2.47% | 4.59% | **84.6%** | **0.0013** | **0.1078** | **+0.538** | **+0.529** |
| 7 | `KLAC` | 26 | +2.11% | +1.84% | 4.34% | 65.4% | 0.0179 | 0.1315 | +0.425 | +0.416 |
| 8 | `DXCM` | 21 | +2.08% | +1.93% | 7.08% | 61.9% | 0.1439 | 0.2923 | +0.273 | +0.267 |
| 9 | `ILMN` | 26 | +2.07% | +1.71% | 5.60% | 65.4% | 0.0376 | 0.1449 | +0.306 | +0.299 |
| 10 | `LULU` | 19 | +1.86% | +1.78% | 4.99% | 73.7% | 0.0437 | 0.1609 | +0.356 | +0.348 |
| 11 | `AMZN` | 26 | +1.78% | +2.22% | 4.44% | 76.9% | 0.0095 | 0.1182 | +0.499 | +0.490 |
| 12 | `ROST` | 26 | +1.78% | +1.37% | 4.55% | 76.9% | 0.0060 | 0.1182 | +0.301 | +0.292 |
| 13 | `MELI` | 19 | +1.75% | +1.86% | 9.70% | 63.2% | 0.2090 | 0.3572 | +0.192 | +0.188 |
| 14 | `ALNY` | 22 | +1.70% | +2.22% | 5.24% | 68.2% | 0.0164 | 0.1315 | +0.424 | +0.416 |
| 15 | `ON` | 26 | +1.68% | +2.00% | 7.36% | 57.7% | 0.1039 | 0.2631 | +0.271 | +0.266 |

### Highest Consistency & Sharpe Leaders (`min_trades=10`)
- **Top 5 by Win Rate:** `MNST` (**84.6%**, `n=26`), `GOOGL` (**81.8%**, `n=22`, +1.52% med), `ASML` (**80.8%**, `n=26`, +1.62% med), `GOOG` (**77.3%**, `n=22`, +1.41% med), `AMZN` & `ROST` (**76.9%**, `n=26`).
- **Top 5 by Sharpe (`rf=0.0004`):** `MNST` (**0.529**), `AMAT` (**0.508**), `AMZN` (**0.490**), `AVGO` (**0.475**), `GOOGL` (**0.470**).

### Bottom 5 by Median Return
| Rank | Symbol | `n` | Median | Mean | Std Dev | Win Rate | Wilcoxon `p` | BH $q$-val | Sharpe |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 77 | `CHTR` | 16 | -0.31% | -0.00% | 2.92% | 37.5% | 0.6657 | 0.6826 | -0.014 |
| 78 | `CRM` | 22 | -0.33% | +0.90% | 7.05% | 40.9% | 0.5506 | 0.5869 | +0.122 |
| 79 | `CMCSA` | 26 | -0.53% | +0.65% | 5.32% | 46.2% | 0.5986 | 0.6297 | +0.115 |
| 80 | `JD` | 12 | -0.59% | -1.25% | 5.69% | 33.3% | 0.7651 | 0.7747 | -0.227 |
| 81 | `INTU` | 26 | **-0.80%** | **-1.54%** | 5.30% | 46.2% | 0.8914 | 0.8914 | -0.298 |

---

## 📈 2025 Standalone Results & 2026 NASDAQ-100 Outlook

- **2025 Thanksgiving (`2025-11-24 → 2025-11-28`, 95 stocks):**
  - EW Mean **`+3.41%`**, EW Median **`+2.71%`**, Win Rate **`86.3%`** (`82/95` positive). Cap-weighted `^NDX` gained **`+3.97%`**, `QQQ` gained **`+4.03%`**.
  - **2025 Top 10:** `INTC` +15.99%, `AVGO` +15.88%, `MRVL` +13.90%, `ADI` +13.56%, `AMAT` +13.19%, `MU` +10.81%, `LCID` +9.65%, `LULU` +9.42%, `MRNA` +9.34%, `ASML` +8.43%.
  - **2025 Bottom 5:** `ZS` -9.86%, `INTU` -4.70%, `WDAY` -4.48%, `CPRT` -4.04%, `MNDY` -2.42%.
  - **Prior Leaders in 2025:** `ENPH +7.45%`, `AMZN +4.79%`, `MNST +3.86%`, `GOOG +2.93%`, `GOOGL +2.91%`, `PANW +2.54%`, `ROST +1.72%`.
- **2026 Schedule (`Mon Nov 23, 2026 Open → Fri Nov 27, 2026 1:00 PM ET Close`):**
  - For broad tech/semiconductor exposure, `QQQ` (`p=0.0376`) and an equal-weighted basket (`p=0.0279`) carry verified 26-year portfolio significance. Single-name standouts combining full 26-year history, high win rate, and top Sharpe are `MNST`, `AMAT`, `AMZN`, `ASML`, `AAPL`, and `GOOGL`. Avoid `INTU` (`-0.80%` med, `-4.70%` in 2025).
