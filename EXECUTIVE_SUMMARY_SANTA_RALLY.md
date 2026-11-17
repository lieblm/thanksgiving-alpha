# Executive Summary: Santa Claus Rally Analysis (2000–2025)

**Period:** 26 years (2000–2025, extending through Jan 5, 2026)  
**Window:** Last 5 trading days of calendar year + first 2 trading days of new year (`days_before=5, days_after=2`)  
**Universes:** DJIA (30), NASDAQ-100 (98), S&P 500 (269) — 244 unique ranked stocks (`min_trades=15`), 8,742 observations

---

## 🎯 Key Takeaways

1. **DJIA Houses All 7 BH-Significant Winners (`24.1%` of DJIA):** Following NYSE Rule 7.2 calendar precision (`sunday_to_monday`) over 26 years, **7 of 29 ranked DJIA constituents** achieve Benjamini-Hochberg FDR significance ($q < 0.05$):
   - **`DIS`** (`+2.32%` med, 73.1% WR, $q=0.0257$, Sharpe 0.627)
   - **`JPM`** (`+2.13%` med, 73.1% WR, $q=0.0257$, Sharpe **0.648**)
   - **`V`** (`+1.28%` med, **77.8% WR**, `n=18`, $q=0.0489$, Sharpe 0.597)
   - **`CVX`** (`+1.27%` med, 76.9% WR, $q=0.0489$, Sharpe 0.453)
   - **`VZ`** (`+1.19%` med, 61.5% WR, $q=0.0489$, Sharpe 0.545)
   - **`MRK`** (`+1.03%` med, 73.1% WR, $q=0.0489$, Sharpe 0.445)
   - **`WMT`** (`+0.85%` med, 76.9% WR, $q=0.0489$, Sharpe 0.387)
2. **Strong Broad Index & EW Portfolio Seasonal Edge:** Both DJIA EW (`+0.90%` med, `+1.10%` mean, **`80.8%` WR**, **`p = 0.0088`**) and S&P 500 EW (`+0.87%` med, `+0.93%` mean, **`80.8%` WR**, **`p = 0.0167`**) are statistically significant, alongside `^DJI` (`p = 0.0179`), `^GSPC` (`p = 0.0355`), and `SPY` (`p = 0.0279`). DJIA EW also delivers highly significant alpha vs `^DJI` (`73.1%` beat rate, **`p = 0.0006`**).
3. **2025 Standalone Proof (`2025-12-24 → 2026-01-05`):** Even though `SPY` (`-0.03%`), `^GSPC` (`-0.04%`), and `^NDX` (`-0.71%`) slipped negative, **all 7 of the 7 BH-significant DJIA stocks delivered positive gains (`100%` win rate, average `+2.40%`, median `+1.63%`)**, led by `CVX` (`+8.96%`), `JPM` (`+2.39%`), and `MRK` (`+1.96%`).

---

## 📊 Index & Portfolio Results (2000–2025)

| Index | Ranked / Total | Pos. Medians | EW Med / Mean | EW WR (`p_wilcox`) | BH-Sig ($q < 0.05$) | Benchmark Med (`p`) | EW Alpha vs Index (`p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **DJIA** | 29 / 30 | 79.3% (23/29) | **+0.90%** / +1.10% | **80.8%** (**0.0088**) | **7 (24.1%)** | `^DJI` +0.97% (**0.0179**) | +0.19% (73.1%, **0.0006**) |
| **NASDAQ-100** | 72 / 98 | 69.4% (50/72) | +0.79% / +1.09% | 73.1% (0.0553) | 0 | `^NDX` +0.76% (0.1135) | +0.18% (53.8%, 0.3264) |
| **S&P 500** | 227 / 269 | 74.4% (169/227) | **+0.87%** / +0.93% | **80.8%** (**0.0167**) | 0 | `^GSPC` +0.94% (**0.0355**) | +0.14% (61.5%, 0.1638) |

*Note: `KMI` (`n=15`, +2.31%, 86.7% WR, Sharpe 0.802), `MU` (+3.60% med, Sharpe 0.501), `WMB` (+3.20%, Sharpe 0.598), and `COF` (+2.45%, Sharpe 0.571) also rank strongly in S&P 500/NASDAQ-100 without clearing 227-test/72-test FDR ($q=0.0959$ in S&P 500).*

---

## 📈 2025 Standalone Results & 2026–2027 Outlook

- **2025 Recap (`2025-12-24 → 2026-01-05`):**
  - **DJIA:** EW `+1.57%` (`+0.58%` med, `56.7%` WR), `^DJI +1.14%`. Top: `INTC +11.94%`, `NKE +9.60%`, `CVX +8.96%`, `DOW +8.50%`, `CAT +5.74%`.
  - **NASDAQ-100:** EW `+0.35%` (`-0.25%` med, `47.4%` WR), `^NDX -0.71%`. Top: `ASML +15.89%`, `MU +12.33%`, `INTC +11.94%`. Bottom: `PLTR -9.90%`, `TSLA -7.54%`.
  - **S&P 500:** EW `+0.82%` (`+0.49%` med, `57.7%` WR), `^GSPC -0.04%`. Top: `SLB +14.75%`, `HAL +13.31%`, `MU +12.33%`.
- **Upcoming 2026–2027 Schedule:**
  - **Entry:** **Thursday, December 24, 2026 (9:30 AM ET Open)** *(NYSE early close at 1:00 PM ET)*
  - **Exit:** **Tuesday, January 5, 2027 (4:00 PM ET Close)** *(Jan 1, 2027 New Year's Day closed)*
- **Portfolio Guidance:** Prioritize value/cyclical DJIA blue chips (`DIS, JPM, V, CVX, VZ, MRK, WMT`) over high-beta growth names (`TSLA -3.41%`, `AVGO -1.66%`, `NFLX -1.59%`, `INTU -1.28%`), which historically lag during the December-to-January transition.

*Detailed cross-index comparison and full 29-stock DJIA tables are available in [`_santa/ANALYSIS_SANTA_RALLY_COMPARISON.md`](_santa/ANALYSIS_SANTA_RALLY_COMPARISON.md) and [`EXECUTIVE_SUMMARY_SANTA_RALLY_CS.md`](EXECUTIVE_SUMMARY_SANTA_RALLY_CS.md).*
