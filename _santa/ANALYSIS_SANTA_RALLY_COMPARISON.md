# Comparative Analysis: Santa Claus Rally Across Major US Indices (2000-2025)

**Period:** 26 years (2000-2025, covering year-end windows 2000-2001 through 2025-2026)  
**Window:** `days_before = 5`, `days_after = 2` (Open of last 5 trading days of year -> Close of first 2 trading days of new year)  
**Minimum trades filter:** `min_trades = 15` across all 3 indices (244 unique ranked stocks across 328 evaluations; 8,742 observations)  
**Calendar handling:** enforces NYSE Rule 7.2 (`sunday_to_monday`) so Dec 31 remains a trading day when Jan 1 falls on Saturday (2004, 2010, 2021), and applies historical `NYSE_SPECIAL_CLOSURES` (`2007-01-02`, `2025-01-09`, etc.)

---

## Summary

The Santa Claus Rally produces the highest concentration of individually BH-significant stocks of the three holiday windows, concentrated strictly inside the Dow Jones Industrial Average (`7 of 29 = 24.1%`).

- **DJIA EW and individual signal:** DJIA EW posts a +0.90% median (+1.10% mean) and an 80.8% annual win rate (21 of 26 positive years, Wilcoxon `p = 0.0088`), beating price-weighted `^DJI` in 73.1% of years (`p = 0.0006`).
- **Seven BH-significant DJIA leaders ($q < 0.05$):** `DIS` (`q=0.0257`), `JPM` (`q=0.0257`), `V`, `CVX`, `VZ`, `MRK`, and `WMT` (all `q=0.0489`).
- **S&P 500 and NASDAQ-100 contrast:** S&P 500 EW (`p = 0.0167`, 80.8% WR) and `^GSPC` (`p = 0.0355`) are significant at the portfolio/index level, whereas individual S&P 500 stocks (227 tests) miss $q < 0.05$ (`q = 0.0959` floor). NASDAQ-100 lags during the year-end turn (`p = 0.0553` EW, 0 BH-sig, 2025: +0.35% vs DJIA +1.57%).

---

## Cross-Index Performance Matrix (2000-2025)

| Metric | DJIA (30) | NASDAQ-100 (98) | S&P 500 (269) |
| :--- | :---: | :---: | :---: |
| **Observed / ranked (`min_trades=15`)** | 30 / **29** (`DOW` excluded) | 95 / **72** (3 no data, 23 `<15`) | 260 / **227** (9 no data, 33 `<15`) |
| **Total observations** | 749 | 1,962 | 6,031 |
| **Positive median stocks (%)** | 23 / 29 (79.3%) | 50 / 72 (69.4%) | 169 / 227 (74.4%) |
| **Positive mean stocks (%)** | 26 / 29 (89.7%) | 59 / 72 (81.9%) | 196 / 227 (86.3%) |
| **BH-significant ($q < 0.05$)** | **7 (24.1%)** | 0 (0.0%) | 0 (0.0%) |
| **EW portfolio median / mean** | **+0.90%** / +1.10% | +0.79% / +1.09% | **+0.87%** / +0.93% |
| **EW win rate / Wilcoxon `p`** | **80.8%** (0.0088) | 73.1% (0.0553) | **80.8%** (0.0167) |
| **Cap-weighted index med (`p`)** | `^DJI` +0.97% (0.0179) | `^NDX` +0.76% (0.1135) | `^GSPC` +0.94% (0.0355) |
| **ETF benchmark `SPY`/`QQQ` (`p`)** | `SPY` +0.98% (0.0279) | `QQQ` +0.87% (0.0825) | `SPY` +0.98% (0.0279) |
| **EW alpha beat rate (`p`)** | **73.1%** (`p=0.0006`) | 53.8% (`p=0.3264`) | 61.5% (`p=0.1638`) |
| **Best EW years** | 2008 (+6.35%), 2000 (+6.26%) | 2000 (+9.93%), 2008 (+9.16%) | 2008 (+8.24%), 2000 (+4.80%) |
| **Worst EW years** | 2014 (-2.90%), 2007 (-2.81%) | 2007 (-4.15%), 2015 (-2.86%) | 2007 (-3.18%), 2014 (-2.45%) |

---

## Statistically Significant and Top-Ranked Stocks (2000-2025)

### A. The 7 BH-significant DJIA stocks ($q < 0.05$)
| Rank (DJIA) | Symbol | Sector | `n` | Median | Mean | Std dev | Win rate | Wilcoxon `p` | BH $q$-val | Sharpe | 2025 return |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `DIS` | Consumer / Media | 26 | **+2.32%** | +2.36% | 3.70% | 73.1% | 0.0018 | **0.0257*** | +0.627 | +1.00% |
| 2 | `JPM` | Financials | 26 | **+2.13%** | +2.40% | 3.64% | 73.1% | **0.0010** | **0.0257*** | **+0.648** | +2.39% |
| 7 | `V` | Payments | 18 | +1.28% | +1.35% | 2.20% | **77.8%** | 0.0104 | **0.0489*** | +0.597 | +0.12% |
| 8 | `CVX` | Energy | 26 | +1.27% | +1.78% | 3.85% | 76.9% | 0.0118 | **0.0489*** | +0.453 | **+8.96%** |
| 10 | `VZ` | Telecom | 26 | +1.19% | +1.75% | 3.14% | 61.5% | 0.0095 | **0.0489*** | +0.545 | +0.75% |
| 11 | `MRK` | Healthcare | 26 | +1.03% | +1.29% | 2.80% | 73.1% | 0.0088 | **0.0489*** | +0.445 | +1.96% |
| 14 | `WMT` | Consumer Staples | 26 | +0.85% | +1.33% | 3.34% | 76.9% | 0.0118 | **0.0489*** | +0.387 | +1.63% |

- **2025 score (7/7):** all seven BH-significant DJIA constituents posted positive returns in `2025-12-24 -> 2026-01-05` (100% WR, average +2.40%, median +1.63%), even as `SPY` (-0.03%) and `^GSPC` (-0.04%) finished slightly negative.
- **Borderline DJIA contenders (`q < 0.10`):** `AXP` (+1.34%, `q=0.0739`), `GS` (+0.83%, `q=0.0900`), `CSCO` (+1.91%), `INTC` (+1.75%), `CAT` (+1.58%), `IBM` (+1.23%), `HON` (+0.90%) (all `q=0.0974`).

### B. NASDAQ-100 and S&P 500 contenders and underperformers
- **NASDAQ-100 top 5 medians:** `MU` (+3.60%, 65.4% WR, `sh=0.501`, `q=0.1554`), `ON` (+2.60%), `QCOM` (+1.93%), `CSCO` (+1.91%), `AMAT` (+1.83%, 73.1% WR). Consistency leader: `ROST` (73.1% WR, `sh=0.579`, `q=0.1554`).
- **S&P 500 top 10 medians:** `MU` (+3.60%), `WMB` (+3.20%, `sh=0.598`), `CF` (`n=21`, +3.12%), `FCX` (+2.89%), `COF` (+2.45%, `sh=0.571`), `SCHW` (+2.45%), `VLO` (+2.38%), `DIS` (+2.32%), `KMI` (`n=15`, +2.31%, 86.7% WR, Sharpe 0.802), `MPC` (`n=15`, +2.19%).
- **Year-end underperformers:** `TSLA` (`n=16`, -3.41% med, 31.2% WR, 2025: -7.54%), `AVGO` (`n=17`, -1.66% med, 35.3% WR), `NFLX` (`n=24`, -1.59% med), `INTU` (`n=26`, -1.28% med, 26.9% WR), `FTNT` (`n=17`, -1.23%), `KO` (-0.64% DJIA, 2025: -2.80%), `PG` (-0.20% DJIA, 2025: -1.77%).

---

## Cross-Window Seasonal Rotation: Thanksgiving vs. Santa Rally

Factor leadership shifts noticeably between late November (2000-2026) and late December (2000-2025):
- **Tech and November leaders cool:** `AAPL` leads DJIA on Thanksgiving (+2.54% med) but sits mid-pack in Santa Rally (+0.73%, 53.8% WR). `AVGO` performs well at Thanksgiving (+2.27% med) yet is second worst in Santa Rally (-1.66% med, 35.3% WR). `AMZN` peaks at Thanksgiving/Cyber Monday (77.8% WR, `q=0.0133`) and cools to +0.43% (53.8% WR) in Santa Rally.
- **Value and cyclical reversal:** `JPM` (+0.05% Thanksgiving -> +2.13%, `q=0.0257` Santa Rally), `DIS` (+0.13% -> +2.32%, `q=0.0257`), and `CVX` (+0.58% -> +1.27%, `q=0.0489`) move from muted November medians into the strongest late-December performers, consistent with tax-loss rebound and January-effect flows.

---

## 2025 Standalone Results and 2026-2027 Schedule

- **2025 window (`2025-12-24 Open -> 2026-01-05 Close`):** DJIA EW +1.57% (+0.58% med, 56.7% WR) beat `^DJI` +1.14% and `SPY` -0.03%; S&P 500 EW +0.82% (57.7% WR) beat `^GSPC` -0.04%; NASDAQ-100 EW +0.35% (-0.25% med, 47.4% WR) beat `^NDX` -0.71%. Energy and legacy semiconductors led (`SLB +14.75%`, `HAL +13.31%`, `MU +12.33%`, `INTC +11.94%`, `ASML +15.89%`, `CVX +8.96%`), while high-beta growth fell (`PLTR -9.90%`, `TSLA -7.54%`).
- **2026-2027 window:** **Thursday, December 24, 2026 (9:30 AM ET Open; early close 1:00 PM ET) -> Tuesday, January 5, 2027 (4:00 PM ET Close)** (NYSE closed Fri Jan 1, 2027). Figures reflect current constituent lists back to 2000 (survivorship bias).
