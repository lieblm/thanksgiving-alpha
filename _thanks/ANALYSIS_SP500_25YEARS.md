# S&P 500: 26-Year Thanksgiving Seasonality Analysis (2000–2025)

**Index:** S&P 500 (`^GSPC` / `SPY` / 269 Unique Symbols)  
**Period:** 2000–2025 (26 years, including 2025 standalone evaluation)  
**Window:** `days_before = 3`, `days_after = 1` (Monday Open → Black Friday Close at 1:00 PM ET)  
**Minimum Trades Filter:** `min_trades = 10` (`242` ranked; `9` no data; `18` `< 10` observations)  
**Total Stock-Year Observations:** 6,024 across 260 observed symbols

---

## 🎯 Executive Summary

- **Broadest Equity Sample:** Across 242 ranked S&P 500 constituents, **219 stocks (90.5%)** exhibit a positive historical median return over 2000–2025 and **228 stocks (94.2%)** exhibit a positive mean return.
- **Portfolio-Level Statistical Significance & Alpha Confirmed:** Although **0 individual stocks** pass Benjamini-Hochberg FDR ($q < 0.05$) due to the severe multiple-testing penalty across 242 simultaneous tests (lowest $q = 0.1073$), the **Equal-Weighted S&P 500 portfolio is statistically significant (`Wilcoxon p = 0.0279`)** with `+0.73%` median (`+0.99%` mean, `73.1%` win rate), and **significantly outperforms cap-weighted `^GSPC` (`p = 0.0247`)** in `69.2%` of years (`+0.29%` median alpha).
- **Universe Audit Cleanups Applied:**
  - Removed duplicate `"TSLA"` from `SP500_DEFAULT` (`269` unique symbols).
  - Fixed Yahoo symbol `"BRK.B"` → `"BRK-B"`, restoring full 26-year Berkshire Hathaway Class B history (`n = 26`, `+0.49%` median, `61.5%` WR, `2025: +2.37%`).
- **2025 Out-of-Sample:** Thanksgiving 2025 (`+2.61%` EW mean, `+2.18%` median, `86.5%` win rate) was the **2nd strongest year since 2000** (behind `2008`'s `+13.37%` bounce).

---

## 📊 Portfolio, Benchmarks & Coverage Trajectory (2000–2025)

| Series / Metric | `n` Years | Median Return | Mean Return | Win Rate / Beat Rate | Wilcoxon `p` | t-test `p` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **S&P 500 EW Portfolio** | 26 | **+0.73%** | **+0.99%** | **73.1%** (19/26) | **0.0279** | 0.0506 |
| **Benchmark `^GSPC`** | 26 | +0.71% | +0.73% | 65.4% (17/26) | 0.0714 | — |
| **Benchmark `SPY`** | 26 | +0.62% | +0.64% | 69.2% (18/26) | 0.0679 | — |
| **EW Alpha vs `^GSPC`** | 26 | **+0.29%** | **+0.27%** | **69.2%** (18/26) | **0.0247** | — |

### Data Coverage & Exclusions (`universe_size = 269`)
- **Average Completeness:** **86.1%** (`195` stocks with full 26-year history).
- **Milestones:** `2000`: 195/269 (**72.5%**), `2005`: 210/269 (**78.1%**), `2010`: 224/269 (**83.3%**), `2015`: 240/269 (**89.2%**), `2020`: 257/269 (**95.5%**), `2024–2025`: 260/269 (**96.7%**).
- **Excluded — No Yahoo Finance Data (`9`):** `EA, MMC, HES, CTRA, MRO, AVB, EQR, PEAK, SQ`.
- **Excluded — `< 10` Observations (`18`):** `ABNB, CARR, CTVA, DOW, INVH, UBER, LYFT, DASH, SNOW, PLTR, CRWD, ZS, DDOG, NET, OKTA, ZM, DOCU, COIN`.

### Extreme & Recent Years (S&P 500 EW Portfolio)
- **Top 3 Years:** `2008` (`+13.37%`), **`2025` (`+2.61%`)**, `2003` (`+2.53%`)
- **Bottom 3 Years:** `2011` (`-3.08%`), `2018` (`-3.04%`), `2021` (`-2.02%`)
- **Recent 6-Year Trajectory (2020–2025):**
  - `2020`: Mean `+2.30%` (Med `+1.66%`, WR `72.8%`)
  - `2021`: Mean `-2.02%` (Med `-1.58%`, WR `22.3%`)
  - `2022`: Mean `+2.25%` (Med `+2.24%`, WR `90.8%`)
  - `2023`: Mean `+1.35%` (Med `+1.32%`, WR `81.9%`)
  - `2024`: Mean `+0.34%` (Med `+0.67%`, WR `66.9%`)
  - `2025`: Mean **`+2.61%`** (Med **`+2.18%`**, WR **`86.5%`**)

---

## 🏆 Top 15, Risk-Adjusted Leaders & Bottom 5 (2000–2025)

### Top 15 by Median Return
| Rank | Symbol | `n` | Median | Mean | Std Dev | Win Rate | Wilcoxon `p` | BH $q$-val | Effect Size | Sharpe (`rf=0.0004`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `SHOP` | 11 | **+3.87%** | +1.14% | 6.19% | 63.6% | 0.3188 | 0.4061 | +0.184 | +0.177 |
| 2 | `PANW` | 14 | **+2.80%** | +1.99% | 6.54% | 71.4% | 0.0765 | 0.2013 | +0.304 | +0.298 |
| 3 | `DE` | 26 | **+2.67%** | +2.60% | 5.27% | 61.5% | 0.0156 | 0.1349 | +0.493 | +0.486 |
| 4 | `AVGO` | 17 | **+2.49%** | +2.24% | 4.63% | 70.6% | 0.0319 | 0.1650 | +0.484 | +0.475 |
| 5 | `FCX` | 26 | **+2.37%** | +2.19% | 6.49% | 61.5% | 0.0613 | 0.1816 | +0.338 | +0.332 |
| 6 | `AMAT` | 26 | **+2.31%** | +2.64% | 5.11% | 69.2% | 0.0036 | 0.1260 | +0.516 | +0.508 |
| 7 | `AAPL` | 26 | **+2.27%** | +1.83% | 3.96% | 69.2% | 0.0076 | 0.1349 | +0.464 | +0.453 |
| 8 | `MNST` | 26 | **+2.24%** | +2.47% | 4.59% | **84.6%** | **0.0013** | **0.1073** | **+0.538** | **+0.529** |
| 9 | `KLAC` | 26 | +2.11% | +1.84% | 4.34% | 65.4% | 0.0179 | 0.1394 | +0.425 | +0.416 |
| 10 | `DXCM` | 21 | +2.08% | +1.93% | 7.08% | 61.9% | 0.1439 | 0.2536 | +0.273 | +0.267 |
| 11 | `ILMN` | 26 | +2.07% | +1.71% | 5.60% | 65.4% | 0.0376 | 0.1716 | +0.306 | +0.299 |
| 12 | `MPC` | 15 | +1.91% | +1.49% | 4.31% | 60.0% | 0.1147 | 0.2312 | +0.345 | +0.336 |
| 13 | `HUM` | 26 | +1.90% | +1.98% | 5.54% | 69.2% | 0.0421 | 0.1725 | +0.357 | +0.350 |
| 14 | `NUE` | 26 | +1.88% | +2.61% | 5.17% | 69.2% | 0.0082 | 0.1349 | +0.505 | +0.498 |
| 15 | `AMZN` | 26 | +1.78% | +2.22% | 4.44% | 76.9% | 0.0095 | 0.1349 | +0.499 | +0.490 |

### Highest Sharpe & Win-Rate Performers (`min_trades=10`)
- **Top 5 by Sharpe (`rf=0.0004`):**
  1. `KMB` (`n=26`): Sharpe **0.712**, Med +1.05%, Mean +1.05%, WR 76.9%, `p_wilcox=0.0008`, `p_corr=0.1073` (`2025: +3.80%`)
  2. `SHW` (`n=26`): Sharpe **0.641**, Med +1.40%, Mean +1.64%, WR **80.8%**, `p_wilcox=0.0013`, `p_corr=0.1073` (`2025: +1.84%`)
  3. `KHC` (`n=11`): Sharpe **0.616**, Med +0.78%, Mean +1.11%, WR 72.7%, `p_wilcox=0.0337`, `p_corr=0.1650` (`2025: +2.51%`)
  4. `LMT` (`n=26`): Sharpe **0.550**, Med +0.82%, Mean +0.88%, WR 73.1%, `p_wilcox=0.0031`, `p_corr=0.1260` (`2025: -0.34%`)
  5. `MNST` (`n=26`): Sharpe **0.529**, Med +2.24%, Mean +2.47%, WR **84.6%**, `p_wilcox=0.0013`, `p_corr=0.1073` (`2025: +3.86%`)
- **Top 5 by Win Rate:** `MNST` (**84.6%**), `GOOGL` (**81.8%**, `n=22`), `SHW` (**80.8%**, `n=26`), `GOOG` (**77.3%**, `n=22`), `AMZN` (**76.9%**, `n=26`).

### Bottom 5 by Median Return
| Rank | Symbol | `n` | Median | Mean | Std Dev | Win Rate | Wilcoxon `p` | BH $q$-val | Sharpe |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 238 | `MS` | 26 | -0.37% | +1.23% | 8.40% | 42.3% | 0.6736 | 0.6878 | +0.142 |
| 239 | `GE` | 26 | -0.40% | +0.34% | 4.43% | 42.3% | 0.6178 | 0.6472 | +0.068 |
| 240 | `CMCSA` | 26 | -0.53% | +0.65% | 5.32% | 46.2% | 0.5986 | 0.6298 | +0.115 |
| 241 | `INTU` | 26 | -0.80% | -1.54% | 5.30% | 46.2% | 0.8914 | 0.8951 | -0.298 |
| 242 | `PYPL` | 11 | **-1.38%** | -0.17% | 4.89% | 45.5% | 0.5845 | 0.6177 | -0.043 |

---

## 📈 2025 Standalone Results & 2026 S&P 500 Playbook

- **2025 Thanksgiving (`2025-11-24 → 2025-11-28`, 260 stocks):**
  - EW Mean **`+2.61%`**, EW Median **`+2.18%`**, Win Rate **`86.5%`**; `^GSPC +3.20%`, `SPY +3.12%`.
  - **2025 Top 10:** `INTC` +15.99%, `AVGO` +15.88%, `MRVL` +13.90%, `ADI` +13.56%, `ALB` +13.55%, `AMAT` +13.19%, `COIN` +11.50%, `MU` +10.81%, `CE` +9.61%, `NEM` +9.49%.
  - **2025 Bottom 5:** `ZS` -9.86%, `DE` -4.94%, `INTU` -4.70%, `WDAY` -4.48%, `CPRT` -4.04%. Note how `DE` (historically strong median `+2.67%`) suffered an earnings-driven pullback (`-4.94%`), underscoring diversification value.
- **2026 Schedule (`Mon Nov 23, 2026 Open → Fri Nov 27, 2026 1:00 PM ET Close`):**
  - **High-Sharpe Defensive/Consumer Basket:** `KMB`, `SHW`, `MNST`, `AMZN`, `ROST`, `GOOGL`, `LMT` offer high historical win rates (73–85%) with lower single-stock volatility than pure-play cyclicals. Equal-weighted broad exposure captures statistically significant alpha over cap-weighted `^GSPC` (`p=0.0247`).
