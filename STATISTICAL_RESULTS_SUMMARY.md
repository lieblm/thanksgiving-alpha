# Statistical Results Summary: Holiday Seasonality Analysis (2000–2026)

**Analysis Period:** 27 years (**2000–2026**) for Thanksgiving & Cyber Monday; 26 years (**2000–2025**) for Santa Claus Rally  
**Updated:** December 2, 2026  
**Scope:** DJIA (30), NASDAQ-100 (98), S&P 500 (269) — 297 unique defined symbols across 3 indices  
**Statistical Methods:** One-sided Wilcoxon signed-rank test, one-sided t-test, Benjamini-Hochberg FDR correction ($q < 0.05$), 10,000-resample bootstrap 95% confidence intervals, equal-weighted (EW) portfolio tests, benchmark & EW alpha analysis

---

## 📋 Overview Across All Three Holiday Windows

| Metric | Thanksgiving (`2000–2026`, 27y) | Cyber Monday (`2000–2026`, 27y) | Santa Claus Rally (`2000–2025`, 26y) |
| :--- | :---: | :---: | :---: |
| **Trading Window Pattern** | Mon Open → Black Friday Close (1:00 PM ET) | Mon Open → Cyber Monday Close (4:00 PM ET) | Last 5 trading days of year → First 2 trading days |
| **Min Trades Threshold** | 15 (DJIA) / 10 (NDX, S&P 500) | 15 (DJIA) / 10 (NDX, S&P 500) | 15 (all indices) |
| **Total Evaluations / Unique Ranked** | 354 / **264** unique stocks | 354 / **264** unique stocks | 328 / **244** unique stocks |
| **Total Stock-Year Observations** | 9,116 (779 + 2,053 + 6,284) | 9,116 (779 + 2,053 + 6,284) | 8,742 (749 + 1,962 + 6,031) |
| **BH-Significant Stocks ($q < 0.05$)** | **6 DJIA stocks** (`AAPL,HD,NKE,MCD,WMT,UNH`) | **1 unique stock** (`AMZN` DJIA & NDX) | **7 DJIA stocks** (`DIS,JPM,V,CVX,VZ,MRK,WMT`) |

### Data Completeness & Exclusions (Thanksgiving / Cyber Monday `2000–2026`)
- **DJIA (30 unique symbols):** 0 missing; `DOW` (`n=8`) excluded by `min_trades=15`; **29 ranked** (`27` with full 27 years). Average completeness **96.2%** (90.0% in 2000 → 100.0% in 2019–2026).
- **NASDAQ-100 (98 unique symbols):** 2 no data (`SGEN, EA`); 15 `<10` trades (`CRWD, ARM, DDOG, ZS, SNOW, PLTR, MNDY, PDD, DASH, ABNB, MRNA, ANSS, GEHC, ZM, LCID`) for **81 ranked** (`54` with `n=27`). Average completeness **77.6%** (55.1% in 2000 → 98.0% in 2026).
- **S&P 500 (269 unique symbols):** 9 no data (`EA, MMC, HES, CTRA, MRO, AVB, EQR, PEAK, SQ`); 16 `<10` trades for **244 ranked** (`195` with `n=27`). Average completeness **86.5%** (72.5% in 2000 → 96.7% in 2021–2026).

---

## 🦃 1. Traditional Thanksgiving Window (`Mon Open → Black Friday Close`, 2000–2026)

### Equal-Weighted Portfolio & Benchmark Comparison (`n = 27` Years)

| Index / Benchmark | Ranked (Pos Med %) | Median Return | Mean Return | Win Rate | Wilcoxon `p` | t-test `p` | EW Alpha vs Index (`beat%`, `p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **DJIA EW Portfolio** | 29 (26 / **89.7%**) | **+0.80%** | **+0.97%** | **74.1%** | **0.0065** | **0.0322** | Med +0.17% / Mean +0.30% (**70.4%**, **`p=0.0093`**) |
| Benchmark `^DJI` | — | +0.80% | +0.67% | 66.7% | 0.0613 | — | — |
| **NASDAQ-100 EW Portfolio** | 81 (71 / **87.7%**) | **+1.29%** | **+1.04%** | **74.1%** | **0.0205** | **0.0306** | Med +0.17% / Mean +0.36% (63.0%, `p=0.0502`) |
| Benchmark `^NDX` | — | +1.11% | +0.69% | 63.0% | **0.0366** | — | — |
| Benchmark `QQQ` | — | +1.01% | +0.64% | 59.3% | **0.0407** | — | — |
| **S&P 500 EW Portfolio** | 244 (223 / **91.4%**) | **+0.76%** | **+1.06%** | **74.1%** | **0.0181** | **0.0361** | Med +0.30% / Mean +0.32% (**70.4%**, **`p=0.0140`**) |
| Benchmark `^GSPC` | — | +0.76% | +0.74% | 66.7% | 0.0555 | — | — |
| Benchmark `SPY` | — | +0.59% | +0.63% | 70.4% | 0.0583 | — | — |

### 6 BH-Significant DJIA Stocks ($q < 0.05$) & Index Leaders (`2000–2026`)
- **DJIA BH-Significant ($q < 0.05$, all `n = 27`):**
  1. `AAPL`: Med **+2.54%**, Mean +1.88%, WR 70.4%, `pw=0.0048`, **`q=0.0406***`**, Sharpe `0.473` (`2026: +3.07%`)
  2. `HD`: Med **+1.50%**, Mean +1.85%, WR **77.8%**, `pw=0.0044`, **`q=0.0406***`**, Sharpe `0.455` (`2026: +5.74%`)
  3. `UNH`: Med **+1.40%**, Mean +1.96%, WR 74.1%, `pw=0.0093`, **`q=0.0451***`**, Sharpe `0.428` (`2026: +9.03%`)
  4. `NKE`: Med **+1.18%**, Mean +1.54%, WR **77.8%**, `pw=0.0048`, **`q=0.0406***`**, Sharpe `0.431` (`2026: +11.84%`)
  5. `MCD`: Med **+0.92%**, Mean +1.03%, WR 74.1%, `pw=0.0065`, **`q=0.0406***`**, Sharpe `0.490` (`2026: +3.99%`)
  6. `WMT`: Med **+0.84%**, Mean +0.97%, WR 66.7%, `pw=0.0070`, **`q=0.0406***`**, Sharpe `0.367` (`2026: +5.12%`)
- **NASDAQ-100 Top 10 by Median (`0` BH-sig, `q=0.0973` floor):** `ENPH +3.61%` (`n=15`), `PANW +2.54%` (`n=15`), `AAPL +2.54%`, `AVGO +2.27%` (`n=18`), `AMAT +2.26%`, `LULU +2.14%` (`n=20`), `DXCM +2.12%` (`n=22`), `KLAC +2.08%`, `MELI +2.05%` (`n=20`), `MNST +2.02%` (`81.5%` WR, `sh=0.484`).
- **S&P 500 Top Sharpe (`rf=0.0004`, `0` BH-sig, `q=0.0845` floor):** `INVH` **0.773** (`n=10`), `KMB` **0.751** (`n=27`, +1.14%, 77.8% WR), `KHC` **0.690** (`n=12`), `SHW` **0.682** (`n=27`, +1.41%, 81.5% WR), `LMT` **0.560** (`n=27`, +0.89%). Fixed `BRK-B`: `n=27`, Med **+0.51%**, WR 63.0%, `2026: +1.44%`.

---

## 💻 2. Cyber Monday Window (`days_before=3, days_after=2`, 2000–2026)

| Index / Benchmark | Ranked (Pos Med %) | EW Med / Mean | EW WR (`p_wilcox`) | BH Significant ($q < 0.05$) | Benchmark Med (`p`) |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **DJIA** | 29 (21 / 72.4%) | **+0.60%** / +0.57% | 63.0% (**0.0346**) | **1:** `AMZN` (`+1.65%` med, `+3.54%` avg, 77.8% WR, `q=0.0133`, `sh=0.539`) | `^DJI` +0.26% (`0.2423`), alpha **`p=0.0038`** |
| **NASDAQ-100** | 81 (62 / 76.5%) | **+0.71%** / +0.76% | 70.4% (**0.0170**) | **1:** `AMZN` (`q=0.0373`) | `^NDX` +0.60% (`0.1054`), `QQQ` +0.63% (`0.0888`) |
| **S&P 500** | 244 (171 / 70.1%) | **+0.65%** / +0.48% | 63.0% (**0.0477**) | **0** (`AMZN` `q=0.1122`, `NUE`/`SBAC`/`TMO` `0.1125`) | `^GSPC` +0.43% (`0.1868`), `SPY` +0.32% (`0.1396`) |

- **2026 Impact:** A surging 2026 Cyber Monday (`DJIA +3.44%`, `S&P 500 +2.62%`, `NDX +1.86%`) brought **all 3 Equal-Weighted Cyber Monday portfolios** under $p < 0.05$, while `MNST` (`2026: -3.31%`) stepped back to $q = 0.1512$ in NASDAQ-100, leaving **`AMZN`** as the sole individual BH-FDR survivor ($q < 0.05$).

---

## 🎅 3. Santa Claus Rally Window (`2000–2025`, 26 Years)

| Index | Ranked (Pos Med %) | EW Med / Mean | EW WR (`p_wilcox`) | BH Significant ($q < 0.05$) | Benchmark Med (`p`) |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **DJIA** | 29 (23 / 79.3%) | **+0.90%** / +1.10% | **80.8%** (**0.0088**) | **7 (24.1%):** `DIS, JPM, V, CVX, VZ, MRK, WMT` | `^DJI` +0.97% (**0.0179**), alpha **`p=0.0006`** |
| **NASDAQ-100** | 72 (50 / 69.4%) | +0.79% / +1.09% | 73.1% (`0.0553`) | **0** (`MU`, `ROST` lowest `q=0.1554`) | `^NDX` +0.76% (`0.1135`), `QQQ` +0.87% (`0.0825`) |
| **S&P 500** | 227 (169 / 74.4%) | **+0.87%** / +0.93% | **80.8%** (**0.0167**) | **0** (top `q=0.0959`; `KMI` `sh=0.802`) | `^GSPC` +0.94% (**0.0355**), `SPY` +0.98% (**0.0279**) |

*Upcoming Santa Claus Rally 2026–2027 window: **Thu Dec 24, 2026 (Open)** → **Tue Jan 5, 2027 (Close)**.*

---

## 📈 2026 Standalone Summary & Metric Definitions

- **2026 Thanksgiving (`2026-11-23 → 2026-11-27`):** DJIA EW **+3.71%** (med +3.41%, 86.7% WR; `^DJI +3.12%`), S&P 500 EW **+2.78%** (med +3.15%, 84.2% WR; `^GSPC +0.97%`, `SPY +0.55%`), NASDAQ-100 EW **+1.81%** (med +2.69%, 66.7% WR; `^NDX -0.61%`, `QQQ -0.76%`).
- **2026 Cyber Monday (`2026-11-23 → 2026-11-30`):** DJIA EW **+3.44%** (#1 since 2000; 90.0% WR; `^DJI +3.22%`), S&P 500 EW **+2.62%** (85.4% WR; `^GSPC +1.62%`), NASDAQ-100 EW **+1.86%** (`^NDX +0.66%`).
- **`sharpe` vs `effect_size`:** `effect_size` = unadjusted Cohen's $d = \mu / \sigma$; `sharpe` = $(\mu - 0.0004) / \sigma$ (prorated ~2.5% annualized risk-free benchmark).

*All results strictly for research and educational analysis; historical seasonality does not guarantee future returns.*
