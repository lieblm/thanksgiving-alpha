# Executive Summary: US Holiday Seasonality Analysis — Thanksgiving, Cyber Monday & Santa Claus Rally (2000–2025)

**Analysis Period:** 26 years (2000–2025), plus standalone 2025 out-of-sample validation and 2026 calendar outlook  
**Last Updated:** November 17, 2026  
**Universes Analyzed:** 297 unique stocks across DJIA (30), NASDAQ-100 (98), and S&P 500 (269 defined; 262 unique ranked stocks)  
**Total Sample Size:** 8,730 stock-year observations (Thanksgiving / Cyber Monday) and 8,742 observations (Santa Claus Rally)

---

## 🎯 Key Takeaways for Investors & Researchers

Extending the sample to 26 years (2000–2025) and fixing three methodological flaws (true `days_after=2` NYSE trading-day exit for Cyber Monday, NYSE Rule 7.2 `sunday_to_monday` New Year's Day handling plus special exchange closures, and index-denominator coverage tracking) establishes a clear empirical hierarchy across the three year-end windows:

1. **Thanksgiving Rally (`days_before=3, days_after=1`, Monday Open → Black Friday Close at 1:00 PM ET):**
   - **Broad Portfolio-Level Anomaly:** Positive historical medians appear in **86.2%** of DJIA stocks (`25/29`), **90.1%** of NASDAQ-100 stocks (`73/81`), and **90.5%** of S&P 500 stocks (`219/242`).
   - **Statistically Significant Equal-Weighted (EW) Portfolios:** Every index EW portfolio is statistically significant under the one-sided Wilcoxon signed-rank test: DJIA (`p = 0.0110`), NASDAQ-100 (`p = 0.0279`), and S&P 500 (`p = 0.0279`), and EW baskets significantly beat `^DJI` (`p = 0.0167`) and `^GSPC` (`p = 0.0247`) across 69.2% of years.
   - **Zero Individual BH-FDR Survivors:** After Benjamini-Hochberg correction ($q < 0.05$), **0 individual stocks** pass (`q = 0.0571` for top DJIA names `AAPL, AMZN, HD, NKE, MCD, WMT`). The Thanksgiving edge is fundamentally a **broad market / equal-weight basket effect**, not a single-stock anomaly.

2. **Cyber Monday (`days_before=3, days_after=2`, Monday Open → Cyber Monday Close at 4:00 PM ET):**
   - **Methodological Correction:** `shift_business_days()` counts NYSE **trading days** (not calendar days). Previous runs with `days_after=4` actually exited on **Wednesday** (two days after Cyber Monday). The true Cyber Monday close is **`days_after=2`**.
   - **Broad Indices Fade, E-Commerce Leaders Persist:** Extending from Black Friday to Cyber Monday lowers broad index medians (`^DJI` +0.72% → +0.25%, `^NDX` +1.12% → +0.47%, `^GSPC` +0.71% → +0.31%), leaving **exactly 2 unique stocks statistically significant after BH correction ($q < 0.05$)**:
     - **`AMZN`:** median `+1.72%`, mean `+3.70%`, win rate **`80.8%`** (`21/26`), Wilcoxon `p = 0.0003`, Sharpe `0.557` (DJIA `q = 0.0086`, NASDAQ-100 `q = 0.0239`).
     - **`MNST`:** median `+1.68%`, mean `+2.02%`, win rate **`80.8%`** (`21/26`), Wilcoxon `p = 0.0012`, Sharpe `0.597` (NASDAQ-100 `q = 0.0488`).

3. **Santa Claus Rally (Last 5 trading days of year + first 2 trading days of new year):**
   - **Strongest Individual-Stock Significance:** Under corrected NYSE Rule 7.2 calendar rules, **7 of 29 ranked DJIA stocks (`24.1%`) achieve BH significance ($q < 0.05$)**: `DIS` (`q = 0.0257`), `JPM` (`q = 0.0257`), `V`, `CVX`, `VZ`, `MRK`, and `WMT` (all `q = 0.0489`).
   - DJIA EW wins **`80.8%`** of years (`p = 0.0088`) and outperforms `^DJI` in `73.1%` of years (`p = 0.0006`).

4. **2025 Out-of-Sample Confirmation:** Thanksgiving 2025 delivered one of the strongest holiday weeks in 26 years (EW mean returns: DJIA **`+3.20%`**, NASDAQ-100 **`+3.41%`**, S&P 500 **`+2.61%`**, 86–90% win rates). On Cyber Monday 2025, `AMZN` (`+5.09%`) and `MNST` (`+5.19%`) outperformed broad indices. In Santa Rally 2025, **all 7 significant DJIA stocks (`100%`) finished positive** (mean `+2.40%` vs `SPY -0.03%`).

---

## 📊 Cross-Window Performance Summary (2000–2025, 26 Years)

### A. Equal-Weighted Portfolios vs. Market Benchmarks

| Window & Index | Ranked / Universe | Positive Median (%) | EW Portfolio Median / Mean | EW Win Rate | EW Wilcoxon `p` | BH Significant ($q < 0.05$) | Cap-Weighted Benchmark Median (`p`) | EW Alpha Beat Rate (`p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Thanksgiving — DJIA** | 29 / 30 | 25 (86.2%) | **+0.79%** / +0.86% | 73.1% | **0.0110** | 0 | `^DJI` +0.72% (`0.0907`) | **69.2%** (`0.0167`) |
| **Thanksgiving — NASDAQ-100** | 81 / 98 | 73 (90.1%) | **+1.28%** / +1.01% | 73.1% | **0.0279** | 0 | `^NDX` +1.12% (`0.0334`) | 61.5% (`0.0825`) |
| **Thanksgiving — S&P 500** | 242 / 269 | 219 (90.5%) | **+0.73%** / +0.99% | 73.1% | **0.0279** | 0 | `^GSPC` +0.71% (`0.0714`) | **69.2%** (`0.0247`) |
| **Cyber Monday — DJIA** | 29 / 30 | 19 (65.5%) | +0.53% / +0.45% | 61.5% | 0.0582 | **1 (`AMZN`)** | `^DJI` +0.25% (`0.3355`) | **65.4%** (`0.0055`) |
| **Cyber Monday — NASDAQ-100** | 81 / 98 | 59 (72.8%) | **+0.70%** / +0.72% | 69.2% | **0.0279** | **2 (`AMZN`, `MNST`)** | `^NDX` +0.47% (`0.1236`) | 50.0% (`0.2187`) |
| **Cyber Monday — S&P 500** | 242 / 269 | 151 (62.4%) | +0.40% / +0.39% | 61.5% | 0.0750 | 0 (`AMZN` `0.0715`) | `^GSPC` +0.31% (`0.2496`) | 61.5% (`0.1135`) |
| **Santa Rally — DJIA** | 29 / 30 | 23 (79.3%) | **+0.90%** / +1.10% | **80.8%** | **0.0088** | **7 (24.1%)** | `^DJI` +0.97% (`0.0179`) | **73.1%** (`0.0006`) |
| **Santa Rally — NASDAQ-100** | 72 / 98 | 50 (69.4%) | +0.79% / +1.09% | 73.1% | 0.0553 | 0 | `^NDX` +0.76% (`0.1135`) | 53.8% (`0.3264`) |
| **Santa Rally — S&P 500** | 227 / 269 | 169 (74.4%) | **+0.87%** / +0.93% | **80.8%** | **0.0167** | 0 | `^GSPC` +0.94% (`0.0355`) | 61.5% (`0.1638`) |

*Reference ETF benchmarks (2000–2025): `SPY` (Thanksgiving med `+0.62%`, WR `69.2%`, `p=0.0679`; Cyber med `+0.28%`, `p=0.1833`; Santa med `+0.98%`, WR `73.1%`, `p=0.0279`) and `QQQ` (Thanksgiving med `+1.06%`, `p=0.0376`; Cyber med `+0.71%`, `p=0.0994`; Santa med `+0.87%`, `p=0.0825`). Ranking filters use `min_trades=15` for DJIA & Santa Rally, and `min_trades=10` for Thanksgiving & Cyber Monday in NASDAQ-100 / S&P 500.*

### B. Data Coverage & Exclusions
- **Universe Cleanups Applied:** Deduplicated `"MELI"` (NASDAQ-100 → 98 unique) and `"TSLA"` (S&P 500 → 269 unique); fixed Yahoo ticker `"BRK.B"` → `"BRK-B"` (now tracked across all 26 years: `+0.49%` median, `61.5%` WR, `2025: +2.37%`).
- **Missing / Insufficient-History Symbols (`2000–2025`):**
  - **DJIA (30):** 0 missing; `DOW` (`n=7`) excluded by `min_trades=15`; average annual coverage **96.0%** (90.0% in 2000 → 100.0% in 2019–2025).
  - **NASDAQ-100 (98):** 3 no data (`SGEN, EA, ANSS`); 14 `<10` trades (`CRWD, ARM, DDOG, ZS, SNOW, PLTR, MNDY, PDD, DASH, ABNB, MRNA, GEHC, ZM, LCID`); average coverage **76.8%** (55.1% in 2000 → 96.9% in 2023–2025).
  - **S&P 500 (269):** 9 no data (`EA, MMC, HES, CTRA, MRO, AVB, EQR, PEAK, SQ`); 18 `<10` trades; average coverage **86.1%** (72.5% in 2000 → 96.7% in 2021–2025).

---

## 🏆 Historical Standouts & Underperformers (2000–2025)

### 1. Thanksgiving Window (`Mon Open → Black Friday Close`)
- **Highest Consistency & Risk-Adjusted Performers:**
  - `MNST` (`n=26`): median `+2.24%`, mean `+2.47%`, **win rate `84.6%`** (`22/26`), Sharpe `0.529`, `p_wilcox=0.0013`
  - `GOOGL` (`n=22`): median `+1.52%`, mean `+1.79%`, **win rate `81.8%`** (`18/22`), Sharpe `0.470`, `p_wilcox=0.0126`
  - `SHW` (`n=26`): median `+1.40%`, mean `+1.64%`, **win rate `80.8%`**, **Sharpe `0.641`**, `p_wilcox=0.0013`
  - `ASML` (`n=26`): median `+1.62%`, mean `+1.39%`, **win rate `80.8%`**, Sharpe `0.336`, `p_wilcox=0.0102`
  - `KMB` (`n=26`): median `+1.05%`, mean `+1.05%`, win rate `76.9%`, **Sharpe `0.712`** (highest in S&P 500), `p_wilcox=0.0008`
  - `AMZN` (`n=26`): median `+1.78%`, mean `+2.22%`, win rate `76.9%`, Sharpe `0.490`, `p_wilcox=0.0095`
- **Highest Medians per Index:** DJIA `AAPL +2.27%`, `AMZN +1.78%`, `HD +1.38%`; NASDAQ-100 `ENPH +3.62%` (`n=14`), `PANW +2.80%` (`n=14`), `AVGO +2.49%` (`n=17`), `AMAT +2.31%`; S&P 500 `SHOP +3.87%` (`n=11`), `PANW +2.80%`, `DE +2.67%` (`n=26`).
- **Consistent Underperformers:** `INTU` (`-0.80%` med, `-1.54%` avg), `PYPL` (`-1.38%`, `n=11`), `JD` (`-0.59%`, `n=12`), `CMCSA` (`-0.53%`), `CRM` (`-0.33%`, `n=22`), `JNJ` (`-0.20%`, `34.6%` WR).

### 2. Cyber Monday Window (`Mon Open → Cyber Monday Close`, `days_after=2`)
- **BH-Significant Leaders ($q < 0.05$):**
  - `AMZN` (`n=26`): median `+1.72%`, mean `+3.70%`, win rate `80.8%`, Sharpe `0.557`, `p=0.0003` (DJIA `q=0.0086`, NDX `q=0.0239`).
  - `MNST` (`n=26`): median `+1.68%`, mean `+2.02%`, win rate `80.8%`, Sharpe `0.597`, `p=0.0012` (NDX `q=0.0488`).
- **Strong Non-FDR Contenders:** `PANW` (`+3.43%`, `85.7%` WR, `n=14`), `AVGO` (`+2.06%`, `70.6%` WR, `sh=0.590`, `n=17`), `NUE` (`+2.19%`, `sh=0.571`, `n=26`), `AMAT` (`+1.45%`, `73.1%` WR, `sh=0.546`), `TMO` (`+1.28%`, `76.9%` WR, `sh=0.505`), `AAPL` (`+1.91%`, `sh=0.491`).
- **Cyber Monday Laggards:** `JD` (`-2.06%`), `FANG` (`-1.81%`), `DVN` (`-1.77%`), `CRM` (`-1.17%`), `INTU` (`-1.04%`).

### 3. Santa Claus Rally (`DJIA 7 Significant Stocks`)
- `DIS` (`+2.32%` med, `73.1%` WR, `q=0.0257`, `sh=0.627`), `JPM` (`+2.13%`, `73.1%` WR, `q=0.0257`, `sh=0.648`), `V` (`+1.28%`, `n=18`, `77.8%` WR, `q=0.0489`), `CVX` (`+1.27%`, `76.9%` WR, `q=0.0489`), `VZ` (`+1.19%`, `61.5%` WR, `q=0.0489`), `MRK` (`+1.03%`, `73.1%` WR, `q=0.0489`), `WMT` (`+0.85%`, `76.9%` WR, `q=0.0489`).

---

## 📈 2025 Standalone Out-of-Sample Evaluation

Because the original study covered 2000–2024, **2025 provides an untouched out-of-sample test** across all 3 windows:

| 2025 Window | Index | Observed | EW Mean | EW Median | Win Rate | Benchmark 2025 | Top Performers 2025 | Bottom Performers 2025 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **Thanksgiving**<br>`2025-11-24 → 2025-11-28` | DJIA | 30 | **+3.20%** | **+2.90%** | **90.0%** | `^DJI` +2.94% / `SPY` +3.12% | `INTC` +15.99%, `DOW` +9.03%, `GS` +6.09% | `PG` -1.29%, `VZ` -0.58%, `KO` -0.05% |
| **Thanksgiving**<br>`2025-11-24 → 2025-11-28` | NASDAQ-100 | 95 | **+3.41%** | **+2.71%** | **86.3%** | `^NDX` +3.97% / `QQQ` +4.03% | `INTC` +15.99%, `AVGO` +15.88%, `MRVL` +13.90% | `ZS` -9.86%, `INTU` -4.70%, `WDAY` -4.48% |
| **Thanksgiving**<br>`2025-11-24 → 2025-11-28` | S&P 500 | 260 | **+2.61%** | **+2.18%** | **86.5%** | `^GSPC` +3.20% / `SPY` +3.12% | `INTC` +15.99%, `AVGO` +15.88%, `MRVL` +13.90% | `ZS` -9.86%, `DE` -4.94%, `INTU` -4.70% |
| **Cyber Monday**<br>`2025-11-24 → 2025-12-01` | DJIA | 30 | +2.54% | +2.29% | 80.0% | `^DJI` +2.02% / `SPY` +2.65% | `INTC` +14.41%, `DOW` +8.98%, `WMT` +5.86% | `PG` -1.77%, `VZ` -1.48%, `MCD` -1.16% |
| **Cyber Monday**<br>`2025-11-24 → 2025-12-01` | NASDAQ-100 | 95 | +3.12% | +2.41% | 82.1% | `^NDX` +3.60% / `QQQ` +3.68% | `MRVL` +16.07%, `INTC` +14.41%, `AMAT` +14.31% | `ZS` -12.80%, `WDAY` -5.48%, `INTU` -5.07% |
| **Cyber Monday**<br>`2025-11-24 → 2025-12-01` | S&P 500 | 260 | +1.94% | +1.44% | 70.4% | `^GSPC` +2.65% / `SPY` +2.65% | `MRVL` +16.07%, `INTC` +14.41%, `AMAT` +14.31% | `ZS` -12.80%, `WDAY` -5.48%, `INTU` -5.07% |
| **Santa Rally**<br>`2025-12-24 → 2026-01-05` | DJIA | 30 | +1.57% | +0.58% | 56.7% | `^DJI` +1.14% / `SPY` -0.03% | `INTC` +11.94%, `NKE` +9.60%, `CVX` +8.96% | `MCD` -3.48%, `AMGN` -3.02%, `IBM` -2.89% |
| **Santa Rally**<br>`2025-12-24 → 2026-01-05` | NASDAQ-100 | 95 | +0.35% | -0.25% | 47.4% | `^NDX` -0.71% / `QQQ` -0.64% | `ASML` +15.89%, `MU` +12.33%, `INTC` +11.94% | `PLTR` -9.90%, `TSLA` -7.54%, `GILD` -5.89% |
| **Santa Rally**<br>`2025-12-24 → 2026-01-05` | S&P 500 | 260 | +0.82% | +0.49% | 57.7% | `^GSPC` -0.04% / `SPY` -0.03% | `SLB` +14.75%, `HAL` +13.31%, `MU` +12.33% | `PLTR` -9.90%, `TSLA` -7.54%, `DOCU` -6.43% |

- **Strategy Baskets Out-of-Sample:** The conservative Thanksgiving basket (`MNST, AMZN, HD, NKE, VEEV, SHW, GOOGL, ROST`) averaged **`+2.62%`** (`87.5%` WR, 7/8); the aggressive basket (`AVGO, AMAT, ENPH, SHOP, PANW, DE`) hit **`83.3%`** WR (`AVGO +15.88%`, `DE -4.94%`). On Cyber Monday, `MNST` (`+5.19%`) and `AMZN` (`+5.09%`) delivered **`+5.14%`** avg (`100%` WR). In Santa Rally 2025, **7/7** significant DJIA names gained (avg `+2.40%`, led by `CVX +8.96%`).

---

## 📅 Thanksgiving 2026 Calendar & Practical Playbook

**US Thanksgiving 2026 falls on Thursday, November 26, 2026 (NYSE closed).** Next week's exact trading schedule:

| Window | Entry (Open) | Exit (Close) | Market Schedule Notes (ET) | Empirical Guidance (2000–2025) |
| :--- | :---: | :---: | :--- | :--- |
| **Thanksgiving (`days_before=3, days_after=1`)** | **Mon, Nov 23, 2026** (9:30 AM) | **Fri, Nov 27, 2026** (1:00 PM) | Closed Thu Nov 26; Black Friday half-day close at 1:00 PM ET | Broad EW & `^NDX`/`QQQ` peak edge (`QQQ` `p=0.0376`, EW `p ≤ 0.0279`) |
| **Cyber Monday (`days_before=3, days_after=2`)** | **Mon, Nov 23, 2026** (9:30 AM) | **Mon, Nov 30, 2026** (4:00 PM) | Full session close on Cyber Monday | Broad index returns fade; selectively extend only `AMZN` / `MNST` |
| **Santa Claus Rally (`5 before + 2 after`)** | **Thu, Dec 24, 2026** (9:30 AM) | **Tue, Jan 5, 2027** (4:00 PM) | Dec 24 early close 1:00 PM ET; Jan 1, 2027 closed | Focus on DJIA quality / BH-significant (`DIS, JPM, V, CVX, VZ, MRK, WMT`) |

### Risk Management & Limitations
- **Survivorship Bias:** Backtesting uses 2025/2026 index memberships back to 2000; 9 S&P 500 and 3 NASDAQ-100 symbols return no Yahoo Finance data.
- **Tail Macro Shocks:** Seasonal tendencies can fail abruptly under macro shocks (e.g., Nov 2021 Omicron selloff: NASDAQ-100 EW `-3.79%`, 8.6% win rate; Nov 2011 Eurozone crisis: `-3.91%`).
- **Execution Liquidity:** Black Friday closes at **1:00 PM ET** with lighter institutional volume; use limit orders around open/close auctions.
- **Educational Purpose Only:** Historical seasonality does not guarantee future performance. Always conduct independent research before trading.

---

*For granular stock-level tables, year-by-year coverage, and full methodological documentation, see [`STATISTICAL_RESULTS_SUMMARY.md`](STATISTICAL_RESULTS_SUMMARY.md), [`EXECUTIVE_SUMMARY_CS.md`](EXECUTIVE_SUMMARY_CS.md), [`_thanks/`](_thanks/), [`_cyberm/`](_cyberm/), and [`_santa/`](_santa/).*
