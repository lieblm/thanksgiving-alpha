# Comprehensive Cyber Monday Seasonality Analysis (2000-2026)

**Window:** `days_before = 3`, `days_after = 2` (Monday Open -> Cyber Monday Close at 4:00 PM ET)  
**Period:** 27 years (2000-2026), plus standalone 2026 evaluation and 2027 schedule  
**Universes:** DJIA (30), NASDAQ-100 (98), S&P 500 (269) - 264 unique ranked stocks across 354 evaluations (9,116 stock-year observations)  
**Methods:** one-sided Wilcoxon signed-rank test, Benjamini-Hochberg FDR ($q < 0.05$), Equal-Weighted (EW) portfolio and benchmark alpha analysis

---

## Summary

- **Trading-day definition (`days_after = 2`):** `shift_business_days()` advances strictly by NYSE trading days, so `days_after = 1` closes on Black Friday and `days_after = 2` closes on Cyber Monday.
- **All three Equal-Weighted Cyber Monday portfolios pass `p < 0.05`:** boosted by a strong 2026 Cyber Monday session (`DJIA +3.44%`, `S&P 500 +2.62%`, `NASDAQ-100 +1.86%`), all three EW index baskets sit below `p < 0.05` over 27 years: DJIA (`p = 0.0346`), NASDAQ-100 (`p = 0.0170`), and S&P 500 (`p = 0.0477`). Cap-weighted benchmarks remain non-significant (`^DJI p = 0.2423`, `^NDX p = 0.1054`, `^GSPC p = 0.1868`), while DJIA EW delivers alpha vs `^DJI` (66.7% beat rate, `p = 0.0038`).
- **`AMZN` is the sole BH-FDR survivor ($q < 0.05$):** across 264 unique ranked stocks, `AMZN` (`n = 27`) passes Benjamini-Hochberg correction in both DJIA ($q = 0.0133$) and NASDAQ-100 ($q = 0.0373$), with +1.65% median, +3.54% mean, 77.8% win rate (21 of 27 years), Wilcoxon `p = 0.0005`, and Sharpe 0.539 (S&P 500 `q = 0.1122`). `MNST` (+1.66% med, 77.8% WR) moved outside $q < 0.05$ (`q = 0.1512` in NDX) after declining -3.31% in 2026.
- **2026 standalone outcome:** Cyber Monday 2026 (`2026-11-23 -> 2026-11-30`) was the strongest DJIA Cyber Monday year in the 27-year dataset (+3.44% mean, +3.03% median, 90.0% WR) and the second best S&P 500 year (+2.62%, 85.4% WR).

---

## Cross-Index Summary (2000-2026, `days_after = 2`)

| Index | Ranked / universe | Pos. medians (%) | EW portfolio med / mean | EW win rate | EW Wilcoxon `p` | BH sig. ($q < 0.05$) | Benchmark med (`p`) | EW alpha vs index (`p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **DJIA** (`min=15`) | 29 / 30 | 21 (72.4%) | **+0.60%** / +0.57% | 63.0% | **0.0346** | **1 (`AMZN`)** | `^DJI` +0.26% (`0.2423`) | +0.23% (66.7%, `0.0038`) |
| **NASDAQ-100** (`min=10`) | 81 / 98 | 62 (76.5%) | **+0.71%** / +0.76% | **70.4%** | **0.0170** | **1 (`AMZN`)** | `^NDX` +0.60% (`0.1054`) | +0.15% (51.9%, `0.1450`) |
| **S&P 500** (`min=10`) | 244 / 269 | 171 (70.1%) | **+0.65%** / +0.48% | 63.0% | **0.0477** | 0 (`AMZN` `0.1122`) | `^GSPC` +0.43% (`0.1868`) | +0.09% (63.0%, `0.0741`) |

*Coverage completeness (`universe_size` denominator): DJIA 96.2% (30/30 in 2019-2026; `DOW` excluded `<15`), NASDAQ-100 77.6% (2 no data: `SGEN, EA`; 15 `<10` trades), S&P 500 86.5% (9 no data; 16 `<10` trades).*

---

## Index-by-Index Breakdown (2000-2026)

### 1. DJIA (29 ranked, 779 observations)
- **Statistically significant ($q < 0.05$):** `AMZN` (`n=27`, med +1.65%, mean +3.54%, std 6.50%, WR 77.8%, `p=0.0005`, `q=0.0133***`, Sharpe 0.539, 2026: -0.58%).
- **Top 10 by median return:**
  1. `AAPL` (`n=27`): med +1.76%, mean +2.34%, WR 70.4%, `p=0.0056`, `q=0.0812`, Sharpe 0.495 (2026: +1.76%)
  2. `AMZN` (`n=27`): med +1.65%, mean +3.54%, WR 77.8%, `p=0.0005`, `q=0.0133***`, Sharpe 0.539 (2026: -0.58%)
  3. `IBM` (`n=27`): med +1.27%, mean +0.81%, WR 59.3%, `p=0.0502`, `q=0.2417`, Sharpe 0.342 (2026: +6.36%)
  4. `UNH` (`n=27`): med +1.10%, mean +1.42%, WR 70.4%, `p=0.0346`, `q=0.2417`, Sharpe 0.320 (2026: +10.19%)
  5. `V` (`n=19`): med +0.92%, mean +0.70%, WR 73.7%, `p=0.1467`, `q=0.4256`, Sharpe 0.268 (2026: +6.12%)
  6. `MCD` (`n=27`): med +0.92%, mean +0.60%, WR 55.6%, `p=0.0707`, `q=0.2563`, Sharpe 0.287 (2026: +2.44%)
  7. `VZ` (`n=27`): med +0.88%, mean +0.86%, WR 66.7%, `p=0.0583`, `q=0.2417`, Sharpe 0.299 (2026: +2.12%)
  8. `WMT` (`n=27`): med +0.79%, mean +0.54%, WR 59.3%, `p=0.1099`, `q=0.3542`, Sharpe 0.230 (2026: +2.68%)
  9. `HD` (`n=27`): med +0.62%, mean +1.03%, WR 59.3%, `p=0.0477`, `q=0.2417`, Sharpe 0.362 (2026: +3.74%)
  10. `AXP` (`n=27`): med +0.58%, mean -0.06%, WR 55.6%, `p=0.2205`, `q=0.4662`, Sharpe -0.031 (2026: +2.52%)
- **Bottom 5 DJIA:** `TRV` (-0.23%), `JNJ` (-0.24%), `JPM` (-0.29%), `GS` (-0.43%), `CRM` (`n=23`, -0.93%).
- **Best / worst EW years (DJIA):** top 3: 2026 (+3.44%), 2001 (+3.17%), 2012 (+2.97%); bottom 3: 2007 (-2.70%), 2018 (-2.46%), 2021 (-1.46%).

### 2. NASDAQ-100 (81 ranked, 2,053 observations)
- **Statistically significant ($q < 0.05$):** `AMZN` (`n=27`, med +1.65%, mean +3.54%, WR 77.8%, `p=0.0005`, `q=0.0373***`, Sharpe 0.539).
- **Top 15 by median return:** `PANW` (`n=15`, +3.92%, 86.7% WR, 2026: +11.65%), `ENPH` (`n=15`, +2.73%), `LULU` (`n=20`, +2.01%), `AVGO` (`n=18`, +1.93%, `sh=0.589`), `META` (`n=15`, +1.87%), `AAPL` (+1.76%), `MU` (+1.69%), `MNST` (+1.66%, 77.8% WR), `AMZN` (+1.65%***), `ALNY` (`n=23`, +1.63%), `MELI` (`n=20`, +1.58%), `MCHP` (+1.54%), `AMAT` (+1.38%), `ILMN` (+1.32%), `MAR` (+1.28%).
- **Bottom 5 NASDAQ-100:** `CMCSA` (-0.73%), `CRM` (-0.93%), `INTU` (-1.18%, mean -1.78%), `JD` (`n=13`, -1.59%), `FANG` (`n=15`, -1.73%).
- **Best / worst EW years (NASDAQ-100):** top 3: 2003 (+5.08%), 2020 (+3.43%), 2025 (+3.12%) (2026: +1.86%); bottom 3: 2007 (-3.69%), 2021 (-1.72%), 2018 (-1.58%).

### 3. S&P 500 (244 ranked, 6,284 observations)
- **BH-FDR summary:** 0 stocks cross $q < 0.05$ (`AMZN` leads at `q = 0.1122`, followed by `NUE`, `SBAC`, `TMO`, and `PPG` at `q = 0.1125`).
- **Top 15 by median return:** `PANW` (`n=15`, +3.92%, 86.7% WR), `DE` (+2.44%), `NUE` (+2.30%, Sharpe 0.606), `SHOP` (`n=12`, +2.19%), `AVGO` (`n=18`, +1.93%, `sh=0.589`), `OKTA` (`n=10`, +1.93%), `META` (`n=15`, +1.87%), `AAPL` (+1.76%), `SBAC` (+1.70%, 74.1% WR), `MU` (+1.69%), `MNST` (+1.66%), `AMZN` (+1.65%), `TGT` (+1.53%), `ALGN` (`n=26`, +1.50%), `ACN` (`n=26`, +1.49%).
- **Bottom 5 S&P 500:** `CRM` (-0.93%), `AIG` (-0.95%), `INTU` (-1.18%, -1.78% avg), `DVN` (-1.58%), `FANG` (-1.73%).
- **Best / worst EW years (S&P 500):** top 3: 2003 (+3.97%), 2026 (+2.62%), 2012 (+2.03%); bottom 3: 2007 (-2.98%), 2018 (-1.71%), 2021 (-1.15%).

---

## 2026 Cyber Monday Results and 2027 Schedule

### 2026 Cyber Monday (`2026-11-23` Mon Open -> `2026-11-30` Mon Close)
| Index | Observed | EW mean | EW median | Win rate | Benchmark 2026 | 2026 leaders | 2026 laggards |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **DJIA** | 30 | **+3.44%** | **+3.03%** | **90.0%** | `^DJI` +3.22% / `SPY` +1.19% | `UNH` +10.19%, `DIS` +8.91%, `NKE` +8.69% | `MSFT` -3.73%, `AMZN` -0.58%, `GS` -0.06% |
| **NASDAQ-100** | 96 | +1.86% | +2.07% | 71.9% | `^NDX` +0.66% / `QQQ` +0.33% | `MRNA` +18.75%, `CHTR` +17.81%, `CSGP` +13.71% | `ANSS` -18.31%, `AMD` -10.30%, `SMCI` -9.48% |
| **S&P 500** | 260 | **+2.62%** | **+2.55%** | **85.4%** | `^GSPC` +1.62% / `SPY` +1.19% | `CHTR` +17.81%, `TTWO` +13.30%, `PANW` +11.65% | `AMD` -10.30%, `ADI` -9.08%, `LRCX` -8.79% |

Unlike 2025, broad Monday breadth held steady in 2026 (DJIA 90.0% WR, S&P 500 85.4% WR) while cap-weighted tech recovered (`^NDX` moved from -0.61% Fri to +0.66% Mon; `GOOGL` bounced -3.28% -> +3.83%; `PANW` rose +1.37% -> +11.65%). `AMZN` recovered partway (-2.36% -> -0.58%) and `MNST` slipped (-2.81% -> -3.31%).

### Next Cyber Monday window (2027)
Entry **Mon Nov 22, 2027 (9:30 AM ET Open)** -> exit (`days_after = 2`) **Mon Nov 29, 2027 (4:00 PM ET Close)**. Note that historical lists reflect current index constituents (survivorship bias).
