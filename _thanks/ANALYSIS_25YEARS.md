# Dow Jones Industrial Average (DJIA): 26-Year Thanksgiving Seasonality Analysis (2000–2025)

**Index:** Dow Jones Industrial Average (`^DJI` / 30 Constituents)  
**Period:** 2000–2025 (26 years, including 2025 standalone out-of-sample evaluation)  
**Window:** `days_before = 3`, `days_after = 1` (Monday Open → Black Friday Close at 1:00 PM ET)  
**Minimum Trades Filter:** `min_trades = 15` (`29` ranked stocks; `DOW` with `n = 7` excluded from ranking)  
**Total Stock-Year Observations:** 749 across 30 symbols

---

## 🎯 Executive Summary

- **Broad Breadth:** **25 of 29 ranked DJIA stocks (86.2%)** exhibit a positive historical median return over 2000–2025, and **28 of 29 (96.6%)** show a positive mean return (`JNJ` is the lone exception at `-0.30%`).
- **Portfolio-Level Statistical Significance Confirmed:** While **0 individual DJIA stocks** pass Benjamini-Hochberg FDR correction ($q < 0.05$) after 26 years — with 6 consumer/tech leaders tied right above the cutoff (`AAPL, AMZN, HD, NKE, MCD, WMT` at $q = 0.0571$) — the **Equal-Weighted (EW) DJIA portfolio is statistically significant** (`Wilcoxon p = 0.0110`), delivering a `+0.79%` median (`+0.86%` mean) and a `73.1%` annual win rate (19 of 26 positive years).
- **Consistent Alpha over `^DJI`:** The equal-weighted 30-stock basket beats the price-weighted `^DJI` index (`+0.72%` median, `65.4%` WR, `p = 0.0907`) in **69.2% of years** (`+0.14%` median alpha, `+0.29%` mean alpha, paired Wilcoxon **`p = 0.0167`**).
- **Strong 2025 Validation:** Thanksgiving 2025 (`2025-11-24 → 2025-11-28`) ranked as the **2nd best year in the 26-year record**, posting an EW mean of **`+3.20%`** (median **`+2.90%`**, **`90.0%`** win rate — 27 of 30 constituents positive), led by `INTC` (`+15.99%`) and `DOW` (`+9.03%`).

---

## 📊 Portfolio & Benchmark Summary (2000–2025, `n = 26` Years)

| Series / Metric | `n` Years | Median Return | Mean Return | Win Rate / Beat Rate | Wilcoxon `p` | t-test `p` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **DJIA Equal-Weighted Portfolio** | 26 | **+0.79%** | **+0.86%** | **73.1%** (19/26) | **0.0110** | 0.0513 |
| **Benchmark `^DJI`** | 26 | +0.72% | +0.57% | 65.4% (17/26) | 0.0907 | — |
| **Benchmark `SPY`** | 26 | +0.62% | +0.64% | 69.2% (18/26) | 0.0679 | — |
| **EW Alpha vs `^DJI`** | 26 | **+0.14%** | **+0.29%** | **69.2%** (18/26) | **0.0167** | — |

### Extreme & Recent Years (DJIA EW Portfolio)
- **Top 3 Years:** `2008` (`+10.84%` mean), **`2025` (`+3.20%`)**, `2012` (`+3.07%`)
- **Bottom 3 Years:** `2018` (`-4.07%`), `2011` (`-3.17%`), `2021` (`-1.96%` Omicron shock)
- **Recent 6-Year Trajectory (2020–2025):**
  - `2020`: Mean `+1.82%` (Med `+1.64%`, WR `73.3%`)
  - `2021`: Mean `-1.96%` (Med `-1.46%`, WR `23.3%`)
  - `2022`: Mean `+1.53%` (Med `+1.73%`, WR `83.3%`)
  - `2023`: Mean `+1.38%` (Med `+1.24%`, WR `90.0%`)
  - `2024`: Mean `+0.77%` (Med `+1.02%`, WR `80.0%`)
  - `2025`: Mean **`+3.20%`** (Med **`+2.90%`**, WR **`90.0%`**)

---

## 📋 Complete 29-Stock Ranking (2000–2025)

Sorted by historical `median_return`, matching CLI default order (`ranking.sort_by: ["median_return", "win_rate", "avg_return"]`):

| Rank | Symbol | `n` | Median | Mean | Std Dev | Win Rate | Wilcoxon `p` | BH $q$-val | Sharpe (`rf=0.0004`) | 2025 Return |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `AAPL` | 26 | **+2.27%** | +1.83% | 3.96% | 69.2% | 0.0076 | 0.0571 | +0.453 | +2.93% |
| 2 | `AMZN` | 26 | **+1.78%** | +2.22% | 4.44% | **76.9%** | 0.0095 | 0.0571 | **+0.490** | +4.79% |
| 3 | `HD` | 26 | **+1.38%** | +1.70% | 3.98% | **76.9%** | 0.0082 | 0.0571 | +0.417 | +4.30% |
| 4 | `UNH` | 26 | **+1.31%** | +1.69% | 4.34% | 73.1% | 0.0167 | 0.0692 | +0.380 | +1.61% |
| 5 | `NKE` | 26 | **+1.16%** | +1.14% | 2.86% | **76.9%** | 0.0088 | 0.0571 | +0.386 | +3.39% |
| 6 | `V` | 18 | +1.14% | +0.92% | 3.14% | 61.1% | 0.0594 | 0.1434 | +0.282 | +1.58% |
| 7 | `VZ` | 26 | +1.02% | +1.35% | 3.23% | 61.5% | 0.0263 | 0.0846 | +0.405 | -0.58% |
| 8 | `HON` | 26 | +0.95% | +0.73% | 2.99% | 69.2% | 0.0865 | 0.1793 | +0.232 | +1.13% |
| 9 | `BA` | 26 | +0.95% | +0.77% | 3.47% | 69.2% | 0.0553 | 0.1434 | +0.210 | +4.82% |
| 10 | `MCD` | 26 | +0.89% | +0.91% | 1.97% | 73.1% | 0.0118 | 0.0571 | +0.444 | +0.92% |
| 11 | `MMM` | 26 | +0.88% | +0.73% | 2.30% | 65.4% | 0.0247 | 0.0846 | +0.300 | +2.26% |
| 12 | `AXP` | 26 | +0.87% | +0.64% | 5.55% | 61.5% | 0.2262 | 0.3280 | +0.107 | +3.29% |
| 13 | `WMT` | 26 | +0.84% | +0.81% | 2.44% | 65.4% | 0.0118 | 0.0571 | +0.315 | +4.89% |
| 14 | `CSCO` | 26 | +0.82% | +0.71% | 2.70% | 57.7% | 0.0950 | 0.1801 | +0.248 | +0.59% |
| 15 | `MRK` | 26 | +0.73% | +0.55% | 2.58% | 57.7% | 0.1702 | 0.2742 | +0.197 | +5.76% |
| 16 | `CAT` | 26 | +0.73% | +0.81% | 3.76% | 65.4% | 0.1289 | 0.2199 | +0.204 | +4.28% |
| 17 | `CVX` | 26 | +0.54% | +0.53% | 3.23% | 65.4% | 0.0787 | 0.1755 | +0.152 | +0.87% |
| 18 | `IBM` | 26 | +0.50% | +0.83% | 2.42% | 57.7% | 0.0398 | 0.1154 | +0.328 | +3.14% |
| 19 | `MSFT` | 26 | +0.48% | +0.07% | 2.23% | 57.7% | 0.3264 | 0.4116 | +0.014 | +3.58% |
| 20 | `KO` | 26 | +0.30% | +0.51% | 1.93% | 57.7% | 0.0994 | 0.1801 | +0.245 | -0.05% |
| 21 | `TRV` | 26 | +0.28% | +0.57% | 2.99% | 53.8% | 0.1970 | 0.3007 | +0.178 | +0.99% |
| 22 | `AMGN` | 26 | +0.28% | +0.49% | 3.19% | 53.8% | 0.3633 | 0.4323 | +0.141 | +2.86% |
| 23 | `DIS` | 26 | +0.07% | +0.16% | 2.55% | 53.8% | 0.2999 | 0.3953 | +0.048 | +0.37% |
| 24 | `INTC` | 26 | +0.07% | +0.98% | 4.39% | 53.8% | 0.2658 | 0.3671 | +0.215 | **+15.99%** |
| 25 | `PG` | 26 | +0.00% | +0.03% | 1.55% | 50.0% | 0.5497 | 0.5703 | -0.008 | -1.29% |
| 26 | `GS` | 26 | -0.04% | +1.48% | 8.58% | 46.2% | 0.3727 | 0.4323 | +0.168 | +6.09% |
| 27 | `JPM` | 26 | -0.04% | +1.14% | 6.79% | 50.0% | 0.4503 | 0.5023 | +0.162 | +4.98% |
| 28 | `JNJ` | 26 | -0.20% | -0.30% | 1.42% | 34.6% | 0.9006 | 0.9006 | -0.237 | +2.22% |
| 29 | `CRM` | 22 | -0.33% | +0.90% | 7.05% | 40.9% | 0.5506 | 0.5703 | +0.122 | +1.41% |

*Excluded from ranking (`n < 15`): `DOW` (`n = 7`, IPO 2019; 2025 return `+9.03%`). Note that `NVDA` (`NVDA` is in NASDAQ-100 / S&P 500 rather than the 30-symbol `DJIA_DEFAULT` snapshot in `universe.py`, while `INTC`, `VZ`, `WBA` historical constituents remain tracked).*

---

## 📦 Data Coverage Milestones (Universe Size = 30)

- **Average Completeness (2000–2025):** **96.0%** (`749` observations across `30` symbols; `27` stocks have all `26` years).
- **Milestones:** `2000`: 27/30 (**90.0%**), `2005`: 28/30 (**93.3%**), `2010–2015`: 29/30 (**96.7%**), `2020–2025`: 30/30 (**100.0%**).

---

## 📅 2025 Standalone Recap & 2026 DJIA Playbook

- **2025 Window (`2025-11-24 → 2025-11-28`):**
  - EW Basket: Mean **`+3.20%`**, Median **`+2.90%`**, Win Rate **`90.0%`** (outperformed `^DJI +2.94%` and `SPY +3.12%`).
  - Leaders: `INTC` (`+15.99%`), `DOW` (`+9.03%`), `GS` (`+6.09%`), `MRK` (`+5.76%`), `JPM` (`+4.98%`), `WMT` (`+4.89%`), `BA` (`+4.82%`), `AMZN` (`+4.79%`), `HD` (`+4.30%`), `CAT` (`+4.28%`).
  - Laggards: `PG` (`-1.29%`), `VZ` (`-0.58%`), `KO` (`-0.05%`), `DIS` (`+0.37%`), `CSCO` (`+0.59%`).
- **2026 Schedule (`Thu Nov 26, 2026` Thanksgiving):**
  - **Entry:** Monday, **November 23, 2026 (9:30 AM ET Open)**
  - **Exit:** Friday, **November 27, 2026 (1:00 PM ET Close — Black Friday half-day)**
  - **Highest-Conviction DJIA Core:** Equal-weight basket of consumer/tech leaders with `pbh = 0.0571` (`AMZN`, `HD`, `NKE`, `AAPL`, `MCD`, `WMT`) — all 6 finished positive in 2025 (`+0.92%` to `+4.89%`). Avoid historically weak `JNJ` (`34.6%` WR, `-0.20%` med) and `CRM` (`40.9%` WR, `-0.33%` med).
