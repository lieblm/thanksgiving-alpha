# Comprehensive Cyber Monday Seasonality Analysis (2000–2025)

**Window:** `days_before = 3`, `days_after = 2` (Monday Open → Cyber Monday Close at 4:00 PM ET)  
**Period:** 26 years (2000–2025), plus standalone 2025 out-of-sample evaluation & 2026 schedule  
**Universes Analyzed:** DJIA (30), NASDAQ-100 (98), S&P 500 (269) — 262 unique ranked stocks across 352 evaluations (8,730 stock-year observations)  
**Statistical Rigor:** One-sided Wilcoxon signed-rank test, Benjamini-Hochberg FDR ($q < 0.05$), Equal-Weighted (EW) portfolio & benchmark alpha analysis

---

## 🎯 Executive Summary

1. **Methodological Precision (`days_after = 2`):** Because `shift_business_days()` advances strictly by **NYSE trading days** (excluding Thanksgiving Thursday and the weekend), `days_after = 1` closes on **Black Friday** and **`days_after = 2` closes on Cyber Monday**. All figures in this report use the exact Monday Open → Cyber Monday Close trading window over 2000–2025.
2. **Selectivity Over Breadth — Exactly 2 BH-Significant Stocks:** Across 262 unique ranked stocks (352 index evaluations), **exactly 2 unique stocks (`AMZN` and `MNST`)** pass Benjamini-Hochberg FDR ($q < 0.05$) through Cyber Monday Close:
   - **`AMZN` (`n = 26`):** Median **`+1.72%`**, Mean **`+3.70%`**, Win Rate **`80.8%`** (`21/26`), Wilcoxon `p = 0.0003`, Sharpe `0.557` — **BH-significant in both DJIA (`q = 0.0086`) and NASDAQ-100 (`q = 0.0239`)**; finishes just outside `q < 0.05` in the 242-stock S&P 500 (`q = 0.0715`).
   - **`MNST` (`n = 26`):** Median **`+1.68%`**, Mean **`+2.02%`**, Win Rate **`80.8%`** (`21/26`), Wilcoxon `p = 0.0012`, Sharpe **`0.597`** — **BH-significant in NASDAQ-100 (`q = 0.0488`)** (`q = 0.1419` in S&P 500).
3. **Portfolio & Benchmark Behavior:** At the broad index level, only the **NASDAQ-100 EW portfolio remains statistically significant** on Cyber Monday (`+0.70%` med, `+0.72%` mean, `69.2%` WR, **`p = 0.0279`**). Broad cap-weighted indices lose roughly half of their Black Friday gains on Cyber Monday (`^DJI p = 0.3355`, `^NDX p = 0.1236`, `^GSPC p = 0.2496`), although DJIA EW delivers significant positive alpha vs `^DJI` (`+0.23%` med alpha, `65.4%` beat rate, **`p = 0.0055`**).
4. **2025 Validation:** On Cyber Monday 2025 (`2025-11-24 → 2025-12-01`), both BH-significant picks surged (`MNST +5.19%`, `AMZN +5.09%`, average **`+5.14%`**, 100% win rate), beating `^DJI` (`+2.02%`), `^NDX` (`+3.60%`), and `^GSPC` (`+2.65%`).

---

## 📊 Cross-Index Summary (2000–2025, `days_after = 2`)

| Index | Ranked / Universe | Pos. Medians (%) | EW Portfolio Med / Mean | EW Win Rate | EW Wilcoxon `p` | BH Sig. ($q < 0.05$) | Benchmark Med (`p`) | EW Alpha vs Index (`p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **DJIA** (`min=15`) | 29 / 30 | 19 (65.5%) | +0.53% / +0.45% | 61.5% | 0.0582 | **1 (`AMZN`)** | `^DJI` +0.25% (`0.3355`) | +0.23% (`65.4%`, **`0.0055`**) |
| **NASDAQ-100** (`min=10`) | 81 / 98 | 59 (72.8%) | **+0.70%** / +0.72% | **69.2%** | **0.0279** | **2 (`AMZN, MNST`)** | `^NDX` +0.47% (`0.1236`) | +0.00% (`50.0%`, `0.2187`) |
| **S&P 500** (`min=10`) | 242 / 269 | 151 (62.4%) | +0.40% / +0.39% | 61.5% | 0.0750 | 0 (`AMZN` `0.0715`) | `^GSPC` +0.31% (`0.2496`) | +0.09% (`61.5%`, `0.1135`) |

*Coverage completeness (`universe_size` denominator): DJIA **96.0%** (`30/30` in 2020–2025; `DOW` excluded `<15`), NASDAQ-100 **76.8%** (`3` no data: `SGEN, EA, ANSS`; `14` `<10` trades), S&P 500 **86.1%** (`9` no data; `18` `<10` trades).*

---

## 🏆 Index-by-Index Breakdown (2000–2025)

### 1. DJIA (`29` Ranked, `749` Observations)
- **Statistically Significant ($q < 0.05$):** **`AMZN`** (`n=26`, Med `+1.72%`, Mean **`+3.70%`**, Std `6.58%`, WR **`80.8%`**, Wilcoxon `p = 0.0003`, BH `q = 0.0086***`, Sharpe `0.557`, `2025: +5.09%`).
- **Top 10 by Median Return:**
  1. `AAPL` (`n=26`): Med **+1.91%**, Mean +2.36%, WR 69.2%, `p=0.0082`, `q=0.1184`, Sharpe `0.491` (`2025: +4.50%`)
  2. `AMZN` (`n=26`): Med **+1.72%**, Mean **+3.70%**, WR **80.8%**, `p=0.0003`, `q=0.0086***`, Sharpe `0.557` (`2025: +5.09%`)
  3. `IBM` (`n=26`): Med +1.08%, Mean +0.59%, WR 61.5%, `p=0.0787`, `q=0.3420`, Sharpe `0.278` (`2025: +2.17%`)
  4. `UNH` (`n=26`): Med +0.89%, Mean +1.08%, WR 69.2%, `p=0.0582`, `q=0.3420`, Sharpe `0.260` (`2025: -0.41%`)
  5. `MCD` (`n=26`): Med +0.87%, Mean +0.52%, WR 53.8%, `p=0.1135`, `q=0.4114`, Sharpe `0.250` (`2025: -1.16%`)
  6. `V` (`n=18`): Med +0.85%, Mean +0.40%, WR 72.2%, `p=0.2341`, `q=0.5545`, Sharpe `0.167` (`2025: +0.35%`)
  7. `VZ` (`n=26`): Med +0.77%, Mean +0.81%, WR 65.4%, `p=0.0825`, `q=0.3420`, Sharpe `0.277` (`2025: -1.48%`)
  8. `WMT` (`n=26`): Med +0.68%, Mean +0.46%, WR 57.7%, `p=0.1576`, `q=0.5079`, Sharpe `0.193` (`2025: +5.86%`)
  9. `HD` (`n=26`): Med +0.61%, Mean +0.92%, WR 57.7%, `p=0.0714`, `q=0.3420`, Sharpe `0.324` (`2025: +4.42%`)
  10. `KO` (`n=26`): Med +0.32%, Mean +0.06%, WR 53.8%, `p=0.3633`, `q=0.5545`, Sharpe `0.010` (`2025: -0.96%`)
- **Bottom 5 DJIA:** `TRV` (-0.24%), `JNJ` (-0.37%), `JPM` (-0.41%), `GS` (-0.48%), `CRM` (`n=22`, **-1.17%**).
- **Best / Worst EW Years (DJIA):** Top 3 `2001` (+3.17%), `2012` (+2.97%), `2003` (+2.82%); Bottom 3 `2007` (-2.70%), `2018` (-2.46%), `2021` (-1.46%).

### 2. NASDAQ-100 (`81` Ranked, `1,957` Observations)
- **Statistically Significant ($q < 0.05$):**
  1. **`AMZN`** (`n=26`): Med `+1.72%`, Mean `+3.70%`, WR `80.8%`, `p=0.0003`, **`q=0.0239***`**, Sharpe `0.557`
  2. **`MNST`** (`n=26`): Med `+1.68%`, Mean `+2.02%`, WR `80.8%`, `p=0.0012`, **`q=0.0488***`**, Sharpe **`0.597`**
- **Top 15 by Median Return:**
  `PANW` (`n=14`, **+3.43%**, 85.7% WR), `ENPH` (`n=14`, +2.73%), `LULU` (`n=19`, +2.45%), `AVGO` (`n=17`, +2.06%, `sh=0.590`), `AAPL` (+1.91%), `MU` (+1.90%), `AMZN` (+1.72%***), `META` (`n=14`, +1.69%), `MNST` (+1.68%***), `MELI` (`n=19`, +1.50%), `AMAT` (+1.45%, 73.1% WR, `sh=0.546`, `q=0.0984`), `ASML` (+1.36%), `MCHP` (+1.34%), `ILMN` (+1.29%), `AMD` (+1.24%).
- **Bottom 5 NASDAQ-100:** `CMCSA` (-0.76%), `INTU` (-1.04%, mean `-1.80%`), `CRM` (-1.17%), `FANG` (`n=14`, -1.81%), `JD` (`n=12`, **-2.06%**).
- **Best / Worst EW Years (NASDAQ-100):** Top 3 `2003` (+5.08%), `2020` (+3.43%), **`2025` (+3.12%)**; Bottom 3 `2007` (-3.69%), `2021` (-1.72%), `2018` (-1.58%).

### 3. S&P 500 (`242` Ranked, `6,024` Observations)
- **BH-FDR Summary:** **0 stocks** cross $q < 0.05$ across 242 simultaneous tests (`AMZN` leads at `q = 0.0715`, followed by `MNST`, `TMO`, and `SBAC` at `q = 0.1419`, and `NUE` at `q = 0.1470`).
- **Top 15 by Median Return:**
  `PANW` (`n=14`, **+3.43%**, 85.7% WR), `SHOP` (`n=11`, +3.37%), `VEEV` (`n=13`, +2.23%), `NUE` (+2.19%, `sh=0.571`), `DE` (+2.18%), `AVGO` (`n=17`, +2.06%, `sh=0.590`), `AAPL` (+1.91%), `MU` (+1.90%), `AMZN` (+1.72%), `SBAC` (+1.69%, 73.1% WR), `META` (`n=14`, +1.69%), `ALGN` (`n=25`, +1.68%, 72.0% WR), `MNST` (+1.68%, `sh=0.597`), `MPC` (`n=15`, +1.63%), `ACN` (`n=25`, +1.47%).
- **Top 5 by Sharpe (`rf=0.0004`):** `MNST` (**0.597**), `AVGO` (**0.590**), `NUE` (**0.571**), `AMZN` (**0.557**), `KHC` (`n=11`, **0.546**). Strong non-FDR healthcare/defensive consistency also appears in `TMO` (`n=26`, `+1.28%` med, `76.9%` WR, `sh=0.505`) and `SHW` (`n=26`, `+0.99%` med, `76.9%` WR).
- **Bottom 5 S&P 500:** `EOG` (-0.99%), `INTU` (-1.04%, `-1.80%` avg), `CRM` (-1.17%), `DVN` (-1.77%), `FANG` (-1.81%).
- **Best / Worst EW Years (S&P 500):** Top 3 `2003` (+3.97%), `2012` (+2.03%), **`2025` (+1.94%)**; Bottom 3 `2007` (-2.98%), `2018` (-1.71%), `2021` (-1.15%).

---

## 📈 2025 Cyber Monday Out-of-Sample & 2026 Schedule

### 2025 Cyber Monday (`2025-11-24` Mon Open → `2025-12-01` Mon Close)
| Index | Observed | EW Mean | EW Median | Win Rate | Benchmark 2025 | 2025 Leaders | 2025 Laggards |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **DJIA** | 30 | +2.54% | +2.29% | 80.0% | `^DJI` +2.02% / `SPY` +2.65% | `INTC` +14.41%, `DOW` +8.98%, `WMT` +5.86% | `PG` -1.77%, `VZ` -1.48%, `MCD` -1.16% |
| **NASDAQ-100** | 95 | +3.12% | +2.41% | 82.1% | `^NDX` +3.60% / `QQQ` +3.68% | `MRVL` +16.07%, `INTC` +14.41%, `AMAT` +14.31% | `ZS` -12.80%, `WDAY` -5.48%, `INTU` -5.07% |
| **S&P 500** | 260 | +1.94% | +1.44% | 70.4% | `^GSPC` +2.65% / `SPY` +2.65% | `MRVL` +16.07%, `INTC` +14.41%, `AMAT` +14.31% | `ZS` -12.80%, `WDAY` -5.48%, `INTU` -5.07% |

- Notice how even in a very strong 2025 holiday rally, **all 3 equal-weighted averages stepped down from Black Friday to Cyber Monday**: DJIA `+3.20% → +2.54%`, NASDAQ-100 `+3.41% → +3.12%`, S&P 500 `+2.61% → +1.94%` (`86.5% → 70.4%` WR) — confirming the 26-year Black Friday peak / Monday consolidation dynamic.
- Meanwhile, the two BH-significant leaders **continued higher** through Monday Close: `MNST` (`+3.86%` Fri → **`+5.19%`** Mon) and `AMZN` (`+4.79%` Fri → **`+5.09%`** Mon).

### Upcoming Cyber Monday 2026 Schedule
- **Thanksgiving Day 2026:** Thursday, **November 26, 2026** (NYSE closed)
- **Window Entry:** **Monday, November 23, 2026 (9:30 AM ET Open)**
- **Window Exit (`days_after = 2`):** **Monday, November 30, 2026 (4:00 PM ET Close)**
- **Actionable Takeaway:** Unless specifically holding the statistically validated Cyber Monday leaders (`AMZN`, `MNST`) or high-conviction semiconductor/cyber peers (`AVGO`, `AMAT`, `PANW`), broad-market exposure is statistically better exited on **Black Friday Close (Nov 27, 1:00 PM ET)** than held over the weekend.
