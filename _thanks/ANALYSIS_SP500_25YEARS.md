# S&P 500: 27-Year Thanksgiving Seasonality Analysis (2000–2026)

**Index:** S&P 500 (`^GSPC` / `SPY` / 269 Unique Symbols)  
**Period:** 2000–2026 (27 years, including 2026 standalone evaluation)  
**Window:** `days_before = 3`, `days_after = 1` (Monday Open → Black Friday Close at 1:00 PM ET)  
**Minimum Trades Filter:** `min_trades = 10` (`244` ranked; `9` no data; `16` `< 10` observations)  
**Total Stock-Year Observations:** 6,284 across 260 observed symbols

---

## 🎯 Executive Summary

- **Broadest Positive Skew:** Across **244 ranked S&P 500 constituents**, **223 stocks (91.4%)** show a positive historical median return over 2000–2026 and **235 stocks (96.3%)** post a positive mean return.
- **Portfolio-Level Statistical Significance & Alpha Confirmed:** Although `0` individual stocks clear Benjamini-Hochberg FDR ($q < 0.05$) across 244 simultaneous tests (lowest: `KMB` and `SHW` at `q = 0.0845`), the **Equal-Weighted S&P 500 portfolio strengthens to `p = 0.0181`** (`+0.76%` median, **`+1.06%` mean**, **`74.1%` win rate**) and **beats cap-weighted `^GSPC` in `70.4%` of years (`p = 0.0140`, `+0.30%` median alpha)**.
- **Fixed `BRK-B` History:** Tracked across all 27 years (`n = 27`, `+0.51%` median, `+0.58%` mean, `63.0%` WR, `2026: +1.44%`).
- **2026 Out-of-Sample:** Thanksgiving 2026 (`+2.78%` EW mean, `+3.15%` median, `84.2%` WR) ranked as the **2nd strongest year since 2000** (behind `2008`'s `+13.37%`) and beat cap-weighted `SPY` (`+0.55%`) by **+2.23 percentage points**!

---

## 📊 Portfolio, Benchmarks & Coverage Trajectory (2000–2026)

| Series / Metric | `n` Years | Median Return | Mean Return | Win Rate / Beat Rate | Wilcoxon `p` | t-test `p` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **S&P 500 EW Portfolio** | 27 | **+0.76%** | **+1.06%** | **74.1%** (20/27) | **0.0181** | **0.0361** |
| **Benchmark `^GSPC`** | 27 | +0.76% | +0.74% | 66.7% (18/27) | 0.0555 | — |
| **Benchmark `SPY`** | 27 | +0.59% | +0.63% | 70.4% (19/27) | 0.0583 | — |
| **EW Alpha vs `^GSPC`** | 27 | **+0.30%** | **+0.32%** | **70.4%** (19/27) | **0.0140** | — |

### Data Coverage & Exclusions (`universe_size = 269`)
- **Average Completeness:** **86.5%** (`195` stocks with full 27-year history).
- **Milestones:** `2000`: 195/269 (**72.5%**), `2005`: 210/269 (**78.1%**), `2010`: 224/269 (**83.3%**), `2015`: 240/269 (**89.2%**), `2020`: 257/269 (**95.5%**), `2021–2026`: 260/269 (**96.7%**).
- **Excluded — No Data (`9`):** `EA, MMC, HES, CTRA, MRO, AVB, EQR, PEAK, SQ`.
- **Excluded — `< 10` Observations (`16`):** `ABNB, CARR, CTVA, DOW, UBER, LYFT, DASH, SNOW, PLTR, CRWD, ZS, DDOG, NET, ZM, DOCU, COIN` (`OKTA` and `INVH` reached `n = 10` in 2026 and entered the ranking).

### Extreme & Recent Years (S&P 500 EW Portfolio)
- **Top 3 Years:** `2008` (`+13.37%`), **`2026` (`+2.78%`)**, `2025` (`+2.61%`)
- **Bottom 3 Years:** `2011` (`-3.08%`), `2018` (`-3.04%`), `2021` (`-2.02%`)
- **Recent 7-Year Trajectory (2020–2026):**
  - `2020`: `+2.30%` | `2021`: `-2.02%` | `2022`: `+2.25%` (WR `90.8%`) | `2023`: `+1.35%` | `2024`: `+0.34%` | `2025`: `+2.61%` (WR `86.5%`) | **`2026`: `+2.78%` (Med `+3.15%`, WR `84.2%`)**

---

## 🏆 Top 15, Risk-Adjusted Leaders & Bottom 5 (2000–2026)

### Top 15 by Median Return
| Rank | Symbol | `n` | Median | Mean | Std Dev | Win Rate | Wilcoxon `p` | BH $q$-val | Effect Size | Sharpe (`rf=0.0004`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `SHOP` | 12 | **+4.26%** | +1.43% | 5.99% | 66.7% | 0.2593 | 0.3330 | +0.239 | +0.232 |
| 2 | `DE` | 27 | **+3.08%** | +2.69% | 5.19% | 63.0% | 0.0093 | 0.0990 | +0.519 | **+0.511** |
| 3 | `PANW` | 15 | **+2.54%** | +1.95% | 6.31% | 73.3% | 0.0603 | 0.1553 | +0.308 | +0.302 |
| 4 | `AAPL` | 27 | **+2.54%** | +1.88% | 3.89% | 70.4% | 0.0048 | 0.0990 | +0.484 | +0.473 |
| 5 | `AVGO` | 18 | **+2.27%** | +1.97% | 4.63% | 66.7% | 0.0542 | 0.1469 | +0.424 | +0.416 |
| 6 | `AMAT` | 27 | +2.26% | +2.22% | 5.45% | 66.7% | 0.0123 | 0.1103 | +0.408 | +0.401 |
| 7 | `NUE` | 27 | +2.17% | +2.67% | 5.08% | 70.4% | 0.0052 | 0.0990 | **+0.526** | **+0.518** |
| 8 | `MA` | 21 | +2.17% | +1.71% | 4.84% | 71.4% | 0.0597 | 0.1553 | +0.353 | +0.344 |
| 9 | `DXCM` | 22 | +2.12% | +2.06% | 6.93% | 63.6% | 0.1111 | 0.1992 | +0.297 | +0.291 |
| 10 | `KLAC` | 27 | +2.08% | +1.55% | 4.52% | 63.0% | 0.0430 | 0.1294 | +0.342 | +0.333 |
| 11 | `MNST` | 27 | +2.02% | +2.28% | 4.62% | **81.5%** | **0.0038** | 0.0990 | +0.493 | +0.484 |
| 12 | `HUM` | 27 | +1.90% | +2.17% | 5.52% | 70.4% | 0.0246 | 0.1275 | +0.393 | +0.386 |
| 13 | `FCX` | 27 | +1.88% | +2.04% | 6.42% | 59.3% | 0.0741 | 0.1658 | +0.318 | +0.312 |
| 14 | `ALGN` | 26 | +1.84% | +2.14% | 5.87% | 76.9% | 0.0297 | 0.1284 | +0.365 | +0.359 |
| 15 | `ILMN` | 27 | +1.83% | +1.64% | 5.50% | 63.0% | 0.0386 | 0.1294 | +0.298 | +0.291 |

### Highest Sharpe & Win-Rate Performers (`min_trades=10`)
- **Top 5 by Sharpe (`rf=0.0004`):** `INVH` (`n=10`, **0.773**, +1.14% med, 70.0% WR), `KMB` (`n=27`, **0.751**, +1.14%, 77.8% WR, `q=0.0845`, `2026: +2.89%`), `KHC` (`n=12`, **0.690**, +0.98%, 75.0% WR, `2026: +5.37%`), `SHW` (`n=27`, **0.682**, +1.41%, **81.5% WR**, `q=0.0845`, `2026: +5.23%`), `LMT` (`n=27`, **0.560**, +0.89%, 74.1% WR, `2026: +7.02%`).
- **Top 5 by Win Rate:** `MNST` (**81.5%**, `n=27`), `SHW` (**81.5%**, `n=27`), `GOOGL` (**78.3%**, `n=23`, +1.32% med), `ROST` (**77.8%**, `n=27`), `HD` (**77.8%**, `n=27`).

### Bottom 5 by Median Return
| Rank | Symbol | `n` | Median | Mean | Std Dev | Win Rate | Wilcoxon `p` | BH $q$-val | Sharpe |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 240 | `GE` | 27 | -0.32% | +0.37% | 4.35% | 44.4% | 0.5888 | 0.6062 | +0.077 |
| 241 | `MS` | 27 | -0.37% | +1.10% | 8.27% | 40.7% | 0.7348 | 0.7440 | +0.128 |
| 242 | `CMCSA` | 27 | -0.43% | +0.85% | 5.32% | 48.1% | 0.4764 | 0.5054 | +0.152 |
| 243 | `PYPL` | 12 | -0.52% | +0.61% | 5.38% | 50.0% | 0.3955 | 0.4427 | +0.105 |
| 244 | `INTU` | 27 | **-0.76%** | **-1.51%** | 5.20% | 44.4% | 0.8989 | 0.8989 | -0.298 |

---

## 📈 2026 Standalone Results & 2027 Outlook

- **2026 Thanksgiving (`2026-11-23 → 2026-11-27`, 260 stocks):**
  - EW Mean **`+2.78%`**, EW Median **`+3.15%`**, Win Rate **`84.2%`** (`^GSPC +0.97%`, `SPY +0.55%`).
  - **2026 Top 10:** `CHTR` (+20.66%), `NKE` (+11.84%), `TTWO` (+9.78%), `PLTR` (+9.44%), `MOS` (+9.30%), `PYPL` (+9.14%), `UNH` (+9.03%), `QCOM` (+8.69%), `ACN` (+8.60%), `CRM` (+8.13%).
  - **2026 Bottom 5:** `LRCX` (-11.27%), `AMD` (-10.98%), `ADI` (-10.34%), `NVDA` (-9.91%), `AMAT` (-8.49%).
  - **Key Watchlist Names in 2026:** `LMT` (+7.02%), `HD` (+5.74%), `KHC` (+5.37%), `SHW` (+5.23%), `DE` (+5.20%), `WMT` (+5.12%), `SHOP` (+4.64%), `NUE` (+4.22%), `MCD` (+3.99%), `ROST` (+3.16%), `AAPL` (+3.07%), `KMB` (+2.89%), `BRK-B` (+1.44%), `PANW` (+1.37%), `VEEV` (+0.48%), `INTU` (-0.76%), `AMZN` (-2.36%), `MNST` (-2.81%).
- **2027 Schedule:** Entry **Mon Nov 22, 2027 (Open)** → Exit **Fri Nov 26, 2027 (1:00 PM ET Close)**.
