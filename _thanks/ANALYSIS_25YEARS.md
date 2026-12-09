# Dow Jones Industrial Average (DJIA): 27-Year Thanksgiving Seasonality Analysis (2000-2026)

**Index:** Dow Jones Industrial Average (`^DJI` / 30 constituents)  
**Period:** 2000-2026 (27 years, including 2026 standalone out-of-sample evaluation)  
**Window:** `days_before = 3`, `days_after = 1` (Monday Open -> Black Friday Close at 1:00 PM ET)  
**Minimum trades filter:** `min_trades = 15` (29 ranked stocks; `DOW` with `n = 8` excluded from ranking)  
**Total observations:** 779 across 30 symbols

---

## Summary

Over 2000-2026, 26 of 29 ranked DJIA stocks (89.7%) show a positive historical median return and 27 of 29 (93.1%) show a positive mean return.

- **Six BH-significant DJIA stocks ($q < 0.05$):** strong 2026 gains in `NKE` (+11.84%), `UNH` (+9.03%), `HD` (+5.74%), `WMT` (+5.12%), `MCD` (+3.99%), and `AAPL` (+3.07%) moved 6 of 29 ranked DJIA constituents (20.7%) below $q < 0.05$: `AAPL`, `HD`, `NKE`, `MCD`, `WMT` ($q = 0.0406$) and `UNH` ($q = 0.0451$).
- **Portfolio-level significance:** the Equal-Weighted (EW) DJIA portfolio posts a +0.80% median (+0.97% mean) and a 74.1% win rate (20 of 27 years, Wilcoxon `p = 0.0065`, t-test `p = 0.0322`). It beats `^DJI` (+0.80% med, `p = 0.0613`) in 70.4% of years (+0.17% median alpha, +0.30% mean alpha, paired Wilcoxon `p = 0.0093`).
- **2026 performance:** Thanksgiving 2026 (`2026-11-23 -> 2026-11-27`) delivered an EW mean of +3.71% (+3.41% median, 86.7% win rate, 26 of 30 stocks positive), second only to 2008 (+10.84%).

---

## Portfolio and Benchmark Summary (2000-2026, `n = 27` Years)

| Series / metric | `n` years | Median return | Mean return | Win rate / beat rate | Wilcoxon `p` | t-test `p` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **DJIA Equal-Weighted Portfolio** | 27 | **+0.80%** | **+0.97%** | **74.1%** (20/27) | **0.0065** | **0.0322** |
| **Benchmark `^DJI`** | 27 | +0.80% | +0.67% | 66.7% (18/27) | 0.0613 | - |
| **Benchmark `SPY`** | 27 | +0.59% | +0.63% | 70.4% (19/27) | 0.0583 | - |
| **EW alpha vs `^DJI`** | 27 | **+0.17%** | **+0.30%** | **70.4%** (19/27) | **0.0093** | - |

### Extreme and recent years (DJIA EW portfolio)
- **Top 3 years:** 2008 (+10.84% mean), 2026 (+3.71%), 2025 (+3.20%)
- **Bottom 3 years:** 2018 (-4.07%), 2011 (-3.17%), 2021 (-1.96% omicron shock)
- **2020-2026 trajectory:**
  - 2020: mean +1.82% (med +1.64%, WR 73.3%)
  - 2021: mean -1.96% (med -1.46%, WR 23.3%)
  - 2022: mean +1.53% (med +1.73%, WR 83.3%)
  - 2023: mean +1.38% (med +1.24%, WR 90.0%)
  - 2024: mean +0.77% (med +1.02%, WR 80.0%)
  - 2025: mean +3.20% (med +2.90%, WR 90.0%)
  - 2026: mean +3.71% (med +3.41%, WR 86.7%)

---

## Complete 29-Stock Ranking (2000-2026)

Sorted by historical `median_return`, matching the CLI default order (`ranking.sort_by: ["median_return", "win_rate", "avg_return"]`):

| Rank | Symbol | `n` | Median | Mean | Std dev | Win rate | Wilcoxon `p` | BH $q$-val | Sharpe (`rf=0.0004`) | 2026 return |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `AAPL` | 27 | **+2.54%** | +1.88% | 3.89% | 70.4% | 0.0048 | **0.0406*** | +0.473 | +3.07% |
| 2 | `AMZN` | 27 | +1.69% | +2.05% | 4.45% | 74.1% | 0.0150 | 0.0514 | +0.451 | -2.36% |
| 3 | `HD` | 27 | **+1.50%** | +1.85% | 3.98% | **77.8%** | **0.0044** | **0.0406*** | +0.455 | +5.74% |
| 4 | `UNH` | 27 | **+1.40%** | +1.96% | 4.49% | 74.1% | 0.0093 | **0.0451*** | +0.428 | +9.03% |
| 5 | `V` | 19 | +1.25% | +1.21% | 3.29% | 63.2% | 0.0331 | 0.0874 | +0.355 | +6.32% |
| 6 | `NKE` | 27 | **+1.18%** | +1.54% | 3.48% | **77.8%** | 0.0048 | **0.0406*** | +0.431 | **+11.84%** |
| 7 | `HON` | 27 | +1.13% | +0.86% | 3.00% | 70.4% | 0.0613 | 0.1184 | +0.272 | +4.04% |
| 8 | `BA` | 27 | +1.10% | +0.91% | 3.48% | 70.4% | 0.0386 | 0.0933 | +0.250 | +4.53% |
| 9 | `VZ` | 27 | +1.09% | +1.40% | 3.18% | 63.0% | 0.0159 | 0.0514 | +0.427 | +2.74% |
| 10 | `MMM` | 27 | +0.98% | +0.89% | 2.41% | 66.7% | 0.0140 | 0.0514 | +0.353 | +5.07% |
| 11 | `AXP` | 27 | +0.93% | +0.71% | 5.46% | 63.0% | 0.1742 | 0.2525 | +0.123 | +2.70% |
| 12 | `MCD` | 27 | **+0.92%** | +1.03% | 2.02% | 74.1% | 0.0065 | **0.0406*** | **+0.490** | +3.99% |
| 13 | `MRK` | 27 | +0.89% | +0.71% | 2.67% | 59.3% | 0.1099 | 0.1771 | +0.252 | +4.97% |
| 14 | `WMT` | 27 | **+0.84%** | +0.97% | 2.53% | 66.7% | 0.0070 | **0.0406*** | +0.367 | +5.12% |
| 15 | `CAT` | 27 | +0.76% | +0.82% | 3.68% | 66.7% | 0.1099 | 0.1771 | +0.213 | +1.25% |
| 16 | `CSCO` | 27 | +0.69% | +0.70% | 2.65% | 59.3% | 0.0968 | 0.1755 | +0.248 | +0.35% |
| 17 | `CVX` | 27 | +0.58% | +0.63% | 3.21% | 70.4% | 0.0502 | 0.1120 | +0.183 | +3.13% |
| 18 | `IBM` | 27 | +0.56% | +1.08% | 2.70% | 59.3% | 0.0231 | 0.0671 | +0.386 | +7.59% |
| 19 | `MSFT` | 27 | +0.44% | -0.03% | 2.25% | 55.6% | 0.4297 | 0.4450 | -0.030 | -2.61% |
| 20 | `AMGN` | 27 | +0.43% | +0.73% | 3.38% | 55.6% | 0.2498 | 0.3293 | +0.205 | +7.02% |
| 21 | `KO` | 27 | +0.38% | +0.60% | 1.95% | 59.3% | 0.0613 | 0.1184 | +0.289 | +2.96% |
| 22 | `TRV` | 27 | +0.36% | +0.68% | 2.99% | 59.3% | 0.1343 | 0.2050 | +0.215 | +3.51% |
| 23 | `DIS` | 27 | +0.13% | +0.45% | 2.90% | 51.9% | 0.2118 | 0.2925 | +0.140 | +7.77% |
| 24 | `JPM` | 27 | +0.05% | +1.14% | 6.66% | 51.9% | 0.3929 | 0.4450 | +0.165 | +1.18% |
| 25 | `INTC` | 27 | +0.04% | +0.84% | 4.36% | 51.9% | 0.3223 | 0.4064 | +0.184 | -2.83% |
| 26 | `PG` | 27 | +0.02% | +0.14% | 1.63% | 51.9% | 0.4204 | 0.4450 | +0.064 | +3.19% |
| 27 | `GS` | 27 | -0.04% | +1.35% | 8.44% | 44.4% | 0.4297 | 0.4450 | +0.155 | -2.18% |
| 28 | `CRM` | 23 | -0.11% | +1.21% | 7.05% | 43.5% | 0.4115 | 0.4450 | +0.166 | +8.13% |
| 29 | `JNJ` | 27 | -0.17% | -0.19% | 1.50% | 37.0% | 0.8196 | 0.8196 | -0.153 | +2.61% |

*Excluded from ranking (`n < 15`): `DOW` (`n = 8`, 2026 return +3.32%).*

---

## Data Coverage Milestones (Universe Size = 30)

- **Average completeness (2000-2026):** 96.2% (779 observations across 30 symbols; 27 stocks have all 27 years).
- **Milestones:** 2000: 27/30 (90.0%), 2005: 28/30 (93.3%), 2010-2015: 29/30 (96.7%), 2020-2026: 30/30 (100.0%).

---

## 2026 Standalone Recap and 2027 Schedule

- **2026 window (`2026-11-23 -> 2026-11-27`):** EW basket posted +3.71% mean, +3.41% median, and an 86.7% win rate (`^DJI +3.12%`, `SPY +0.55%`). Top 10: `NKE` (+11.84%), `UNH` (+9.03%), `CRM` (+8.13%), `DIS` (+7.77%), `IBM` (+7.59%), `AMGN` (+7.02%), `V` (+6.32%), `HD` (+5.74%), `WMT` (+5.12%), `MMM` (+5.07%). Bottom 5: `CSCO` (+0.35%), `GS` (-2.18%), `AMZN` (-2.36%), `MSFT` (-2.61%), `INTC` (-2.83%).
- **2027 schedule:** entry **Mon Nov 22, 2027 (Open)** -> exit **Fri Nov 26, 2027 (1:00 PM ET Close)**. The six BH-significant DJIA stocks (`AAPL, HD, UNH, NKE, MCD, WMT`) form the primary blue-chip subset, noting that survivorship bias applies to historical constituent lists.
