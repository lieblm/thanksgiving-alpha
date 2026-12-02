# NASDAQ-100: 27-Year Thanksgiving Seasonality Analysis (2000–2026)

**Index:** NASDAQ-100 (`^NDX` / `QQQ` / 98 Unique Symbols)  
**Period:** 2000–2026 (27 years, including 2026 standalone evaluation)  
**Window:** `days_before = 3`, `days_after = 1` (Monday Open → Black Friday Close at 1:00 PM ET)  
**Minimum Trades Filter:** `min_trades = 10` (`81` ranked; `2` no data; `15` `< 10` observations)  
**Total Stock-Year Observations:** 2,053 across 96 observed symbols

---

## 🎯 Executive Summary

- **Broad Positive Skew:** **71 of 81 ranked NASDAQ-100 stocks (87.7%)** exhibit a positive historical median return over 2000–2026, and **76 of 81 (93.8%)** post a positive mean return.
- **Both EW Portfolio & Benchmarks Statistically Significant:**
  - **NASDAQ-100 EW Portfolio:** Median **`+1.29%`**, Mean **`+1.04%`**, Win Rate **`74.1%`**, Wilcoxon **`p = 0.0205`**, t-test **`p = 0.0306`**.
  - **Benchmark `^NDX`:** Median `+1.11%`, Mean `+0.69%`, Win Rate `63.0%`, Wilcoxon **`p = 0.0366`**.
  - **Benchmark `QQQ`:** Median `+1.01%`, Mean `+0.64%`, Win Rate `59.3%`, Wilcoxon **`p = 0.0407`**.
- **2026 Cap-Weight vs. Equal-Weight Divergence:** In Thanksgiving 2026, cap-weighted `^NDX` (`-0.61%`) and `QQQ` (`-0.76%`) slipped negative due to sharp pullbacks in large semiconductors (`NVDA -9.91%`, `LRCX -11.27%`, `AMD -10.98%`, `ADI -10.34%`, `AMAT -8.49%`), whereas the **Equal-Weighted 96-stock NASDAQ-100 basket gained `+1.81%` mean (`+2.69%` median, `66.7%` win rate)**, pushing EW alpha vs `^NDX` to `+0.36%` mean (`p = 0.0502`).
- **Individual BH-FDR Correction:** `0 of 81` individual stocks pass $q < 0.05$ (`MNST`, `AAPL`, and `ROST` lead at `q = 0.0973`).

---

## 📊 Portfolio, Benchmarks & Coverage Trajectory (2000–2026)

| Series / Metric | `n` Years | Median Return | Mean Return | Win Rate | Wilcoxon `p` | t-test `p` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **NASDAQ-100 EW Portfolio** | 27 | **+1.29%** | **+1.04%** | **74.1%** (20/27) | **0.0205** | **0.0306** |
| **Benchmark `^NDX`** | 27 | +1.11% | +0.69% | 63.0% (17/27) | **0.0366** | — |
| **Benchmark `QQQ`** | 27 | +1.01% | +0.64% | 59.3% (16/27) | **0.0407** | — |
| **EW Alpha vs `^NDX`** | 27 | +0.17% | +0.36% | 63.0% (17/27) | 0.0502 | — |

### Data Coverage & Exclusions (`universe_size = 98`)
- **Average Completeness:** **77.6%** (`54` stocks with full 27-year history).
- **Milestones:** `2000`: 54/98 (**55.1%**), `2005`: 62/98 (**63.3%**), `2010`: 72/98 (**73.5%**), `2015`: 79/98 (**80.6%**), `2020`: 90/98 (**91.8%**), `2025`: 95/98 (**96.9%**), `2026`: 96/98 (**98.0%**).
- **Excluded — No Yahoo Finance Data (`2`):** `SGEN`, `EA`.
- **Excluded — `< 10` Observations (`15`):** `CRWD, ARM, DDOG, ZS, SNOW, PLTR, MNDY, PDD, DASH, ABNB, MRNA, ANSS, GEHC, ZM, LCID`.

### Extreme & Recent Years (NASDAQ-100 EW Portfolio)
- **Top 3 Years:** `2008` (`+10.55%`), `2003` (`+3.47%`), `2025` (`+3.41%`)
- **Bottom 3 Years:** `2011` (`-3.91%`), `2021` (`-3.79%`), `2018` (`-3.56%`)
- **Recent 7-Year Trajectory (2020–2026):**
  - `2020`: `+3.14%` (Med `+2.21%`, WR `75.6%`) | `2021`: `-3.79%` (WR `8.6%`) | `2022`: `+1.29%` (WR `72.0%`) | `2023`: `+1.41%` (WR `80.0%`) | `2024`: `-0.41%` (WR `50.5%`) | `2025`: `+3.41%` (WR `86.3%`) | **`2026`: `+1.81%` (Med `+2.69%`, WR `66.7%`)**

---

## 🏆 Top 15 & Bottom 5 NASDAQ-100 Stocks (2000–2026, `min_trades=10`)

### Top 15 by Median Return
| Rank | Symbol | `n` | Median | Mean | Std Dev | Win Rate | Wilcoxon `p` | BH $q$-val | Effect Size | Sharpe (`rf=0.0004`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `ENPH` | 15 | **+3.61%** | +3.43% | 8.76% | 73.3% | 0.1384 | 0.2616 | +0.391 | +0.386 |
| 2 | `PANW` | 15 | **+2.54%** | +1.95% | 6.31% | 73.3% | 0.0603 | 0.1772 | +0.308 | +0.302 |
| 3 | `AAPL` | 27 | **+2.54%** | +1.88% | 3.89% | 70.4% | 0.0048 | **0.0973** | +0.484 | +0.473 |
| 4 | `AVGO` | 18 | **+2.27%** | +1.97% | 4.63% | 66.7% | 0.0542 | 0.1688 | +0.424 | +0.416 |
| 5 | `AMAT` | 27 | **+2.26%** | +2.22% | 5.45% | 66.7% | 0.0123 | 0.1514 | +0.408 | +0.401 |
| 6 | `LULU` | 20 | +2.14% | +1.87% | 4.88% | 75.0% | 0.0291 | 0.1646 | +0.383 | +0.375 |
| 7 | `DXCM` | 22 | +2.12% | +2.06% | 6.93% | 63.6% | 0.1111 | 0.2441 | +0.297 | +0.291 |
| 8 | `KLAC` | 27 | +2.08% | +1.55% | 4.52% | 63.0% | 0.0430 | 0.1657 | +0.342 | +0.333 |
| 9 | `MELI` | 20 | +2.05% | +2.19% | 9.56% | 65.0% | 0.1471 | 0.2637 | +0.229 | +0.225 |
| 10 | `MNST` | 27 | +2.02% | +2.28% | 4.62% | **81.5%** | **0.0038** | **0.0973** | **+0.493** | **+0.484** |
| 11 | `ALNY` | 23 | +1.92% | +2.50% | 5.29% | 69.6% | 0.0098 | 0.1514 | +0.473 | +0.465 |
| 12 | `ILMN` | 27 | +1.83% | +1.64% | 5.50% | 63.0% | 0.0386 | 0.1646 | +0.298 | +0.291 |
| 13 | `ROST` | 27 | +1.80% | +1.44% | 4.47% | 77.8% | **0.0038** | **0.0973** | +0.321 | +0.312 |
| 14 | `FTNT` | 18 | +1.74% | +0.20% | 4.97% | 61.1% | 0.2613 | 0.3528 | +0.040 | +0.032 |
| 15 | `AMZN` | 27 | +1.69% | +2.05% | 4.45% | 74.1% | 0.0150 | 0.1514 | +0.460 | +0.451 |

### Highest Consistency & Sharpe Leaders (`min_trades=10`)
- **Top 5 by Win Rate:** `MNST` (**81.5%**, `n=27`), `GOOGL` (**78.3%**, `n=23`, +1.32% med), `ROST` (**77.8%**, `n=27`, +1.80% med), `ASML` (**77.8%**, `n=27`, +1.44% med), `LULU` (**75.0%**, `n=20`).
- **Top 5 by Sharpe (`rf=0.0004`):** `MNST` (**0.484**), `AAPL` (**0.473**), `COST` (**0.471**, `n=27`, +1.28% med), `ALNY` (**0.465**), `AMZN` (**0.451**).

### Bottom 5 by Median Return
| Rank | Symbol | `n` | Median | Mean | Std Dev | Win Rate | Wilcoxon `p` | BH $q$-val | Sharpe |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 77 | `CHTR` | 17 | -0.29% | +1.21% | 5.75% | 41.2% | 0.5000 | 0.5260 | +0.204 |
| 78 | `CMCSA` | 27 | -0.43% | +0.85% | 5.32% | 48.1% | 0.4764 | 0.5078 | +0.152 |
| 79 | `JD` | 13 | -0.43% | -0.52% | 6.06% | 38.5% | 0.6066 | 0.6141 | -0.092 |
| 80 | `SMCI` | 20 | -0.52% | +0.24% | 6.60% | 45.0% | 0.4347 | 0.4759 | +0.031 |
| 81 | `INTU` | 27 | **-0.76%** | **-1.51%** | 5.20% | 44.4% | 0.8989 | 0.8989 | -0.298 |

---

## 📈 2026 Standalone Results & 2027 Outlook

- **2026 Thanksgiving (`2026-11-23 → 2026-11-27`, 96 stocks):**
  - EW Mean **`+1.81%`**, EW Median **`+2.69%`**, Win Rate **`66.7%`**, sharply beating `^NDX` (`-0.61%`) and `QQQ` (`-0.76%`).
  - **2026 Top 10:** `CHTR` (+20.66%), `CSGP` (+19.10%), `MRNA` (+11.37%), `PLTR` (+9.44%), `QCOM` (+8.69%), `ALNY` (+8.69%), `MELI` (+8.34%), `JD` (+8.30%), `CRM` (+8.13%), `CPRT` (+7.48%).
  - **2026 Bottom 5:** `LRCX` (-11.27%), `AMD` (-10.98%), `ADI` (-10.34%), `NVDA` (-9.91%), `SMCI` (-9.55%).
  - **Watchlist in 2026:** `ROST +3.16%`, `AAPL +3.07%`, `PANW +1.37%`, `ENPH +1.07%`, `INTU -0.76%`, `AMZN -2.36%`, `MSFT -2.61%`, `AVGO -2.66%`, `MNST -2.81%`, `INTC -2.83%`, `GOOGL -3.28%`, `ASML -5.63%`, `MU -6.34%`, `AMAT -8.49%`.
- **2027 Schedule:** Entry **Mon Nov 22, 2027 (Open)** → Exit **Fri Nov 26, 2027 (1:00 PM ET Close)**.
