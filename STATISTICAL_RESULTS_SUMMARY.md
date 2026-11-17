# Statistical Results Summary: Holiday Seasonality Analysis (2000–2025)

**Analysis Period:** 26 years (2000–2025), plus standalone 2025 out-of-sample evaluation & 2026 calendar  
**Updated:** November 17, 2026  
**Scope:** DJIA (30), NASDAQ-100 (98), S&P 500 (269) — 297 unique defined symbols across 3 indices  
**Statistical Methods:** One-sided Wilcoxon signed-rank test, one-sided t-test, Benjamini-Hochberg FDR correction ($q < 0.05$), 10,000-resample BCa/percentile bootstrap 95% confidence intervals, equal-weighted (EW) portfolio tests, cap-weighted benchmark & EW alpha analysis

---

## 📋 Overview Across All Three Holiday Windows

| Metric | Thanksgiving (`days_before=3, after=1`) | Cyber Monday (`days_before=3, after=2`) | Santa Claus Rally (`5 before + 2 after`) |
| :--- | :---: | :---: | :---: |
| **Trading Window Pattern** | Mon Open → Black Friday Close (1:00 PM ET) | Mon Open → Cyber Monday Close (4:00 PM ET) | Last 5 trading days of year → First 2 trading days |
| **Min Trades Threshold** | 15 (DJIA) / 10 (NDX, S&P 500) | 15 (DJIA) / 10 (NDX, S&P 500) | 15 (all indices) |
| **Total Evaluations / Unique Ranked** | 352 / **262** unique stocks | 352 / **262** unique stocks | 328 / **244** unique stocks |
| **Total Stock-Year Observations** | 8,730 (749 + 1,957 + 6,024) | 8,730 (749 + 1,957 + 6,024) | 8,742 (749 + 1,962 + 6,031) |
| **BH-Significant Stocks ($q < 0.05$)** | **0** individual stocks (all 3 EW portfolios significant) | **2 unique stocks** (`AMZN` DJIA & NDX, `MNST` NDX) | **7 unique DJIA stocks** (`DIS, JPM, V, CVX, VZ, MRK, WMT`) |

### Data Completeness & Exclusions (Denominator = Configured Universe Size)
- **DJIA (30 unique symbols):** 0 missing; `DOW` (`n=7`) excluded from ranking (`min_trades=15`); **29 ranked** (`27` with full 26 years). Coverage rises from **90.0%** (`27/30` in 2000) to **100.0%** (`30/30` in 2020–2025); 26-year average **96.0%**.
- **NASDAQ-100 (98 unique symbols, post-`MELI` dedup):** 3 no data (`SGEN, EA, ANSS`); 14 `<10` trades (`CRWD, ARM, DDOG, ZS, SNOW, PLTR, MNDY, PDD, DASH, ABNB, MRNA, GEHC, ZM, LCID`) for Thanksgiving/Cyber Monday (**81 ranked**, `54` with `n=26`) and 23 `<15` trades for Santa (**72 ranked**). Coverage rises from **55.1%** (`54/98` in 2000) to **96.9%** (`95/98` in 2024–2025); 26-year average **76.8%** (`77.0%` Santa).
- **S&P 500 (269 unique symbols, post-`TSLA` dedup & `BRK-B` fix):** 9 no data (`EA, MMC, HES, CTRA, MRO, AVB, EQR, PEAK, SQ`); 18 `<10` trades (**242 ranked**, `195` with `n=26`) in Thanksgiving/Cyber Monday, and 33 `<15` trades (**227 ranked**) in Santa Rally. Coverage rises from **72.5%** (`195/269` in 2000) to **96.7%** (`260/269` in 2021–2025); 26-year average **86.1%** (`86.2%` Santa).

---

## 🦃 1. Traditional Thanksgiving Window (`Mon Open → Black Friday Close`)

### Equal-Weighted Portfolio & Benchmark Comparison (2000–2025, `n = 26` Years)

| Index / Benchmark | Ranked (Pos Med %) | Median Return | Mean Return | Win Rate | Wilcoxon `p` | t-test `p` | EW Alpha vs Index (`beat%`, `p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **DJIA EW Portfolio** | 29 (25 / **86.2%**) | **+0.79%** | **+0.86%** | **73.1%** | **0.0110** | 0.0513 | Med +0.14% / Mean +0.29% (**69.2%**, **`p=0.0167`**) |
| Benchmark `^DJI` | — | +0.72% | +0.57% | 65.4% | 0.0907 | — | — |
| **NASDAQ-100 EW Portfolio** | 81 (73 / **90.1%**) | **+1.28%** | **+1.01%** | **73.1%** | **0.0279** | **0.0394** | Med +0.16% / Mean +0.28% (61.5%, `p=0.0825`) |
| Benchmark `^NDX` | — | +1.12% | +0.73% | 65.4% | **0.0334** | — | — |
| Benchmark `QQQ` | — | +1.06% | +0.70% | 61.5% | **0.0376** | — | — |
| **S&P 500 EW Portfolio** | 242 (219 / **90.5%**) | **+0.73%** | **+0.99%** | **73.1%** | **0.0279** | 0.0506 | Med +0.29% / Mean +0.27% (**69.2%**, **`p=0.0247`**) |
| Benchmark `^GSPC` | — | +0.71% | +0.73% | 65.4% | 0.0714 | — | — |
| Benchmark `SPY` | — | +0.62% | +0.64% | 69.2% | 0.0679 | — | — |

**Key Structural Finding:** Zero individual stocks pass Benjamini-Hochberg FDR ($q < 0.05$) in any index during Thanksgiving (`q = 0.0571` floor in DJIA; `q = 0.1078` in NDX; `q = 0.1073` in S&P 500), **yet all three equal-weighted index portfolios are statistically significant (`p <= 0.0279`)** because diversification reduces idiosyncratic variance while preserving the broad holiday tailwind (86–91% positive medians).

### Top 10 Stocks by Median Return (Thanksgiving, 2000–2025)

**DJIA (29 ranked):**
1. `AAPL` (`n=26`): Med **+2.27%**, Mean +1.83%, WR 69.2%, `p_wilcox=0.0076`, `p_corr=0.0571`, Sharpe `0.453`
2. `AMZN` (`n=26`): Med **+1.78%**, Mean +2.22%, WR 76.9%, `p_wilcox=0.0095`, `p_corr=0.0571`, Sharpe `0.490`
3. `HD` (`n=26`): Med **+1.38%**, Mean +1.70%, WR 76.9%, `p_wilcox=0.0082`, `p_corr=0.0571`, Sharpe `0.417`
4. `UNH` (`n=26`): Med **+1.31%**, Mean +1.69%, WR 73.1%, `p_wilcox=0.0167`, `p_corr=0.0692`, Sharpe `0.380`
5. `NKE` (`n=26`): Med **+1.16%**, Mean +1.14%, WR 76.9%, `p_wilcox=0.0088`, `p_corr=0.0571`, Sharpe `0.386`
6. `V` (`n=18`): Med **+1.14%**, Mean +0.92%, WR 61.1%, `p_wilcox=0.0594`, `p_corr=0.1434`, Sharpe `0.282`
7. `VZ` (`n=26`): Med **+1.02%**, Mean +1.35%, WR 61.5%, `p_wilcox=0.0263`, `p_corr=0.0846`, Sharpe `0.405`
8. `HON` (`n=26`): Med **+0.95%**, Mean +0.73%, WR 69.2%, `p_wilcox=0.0865`, `p_corr=0.1793`, Sharpe `0.232`
9. `BA` (`n=26`): Med **+0.95%**, Mean +0.77%, WR 69.2%, `p_wilcox=0.0553`, `p_corr=0.1434`, Sharpe `0.210`
10. `MCD` (`n=26`): Med **+0.89%**, Mean +0.91%, WR 73.1%, `p_wilcox=0.0118`, `p_corr=0.0571`, Sharpe `0.444`

**NASDAQ-100 (81 ranked — Top 10 & Consistency Leaders):**
- Top Medians: `ENPH +3.62%` (`n=14`), `PANW +2.80%` (`n=14`), `AVGO +2.49%` (`n=17`), `AMAT +2.31%` (`n=26`, `sh=0.508`), `AAPL +2.27%`, `MNST +2.24%` (`84.6%` WR, `sh=0.529`, `p_corr=0.1078`), `KLAC +2.11%`, `DXCM +2.08%` (`n=21`), `ILMN +2.07%`, `LULU +1.86%` (`n=19`).
- Top Win Rates: `MNST` **84.6%**, `GOOGL` **81.8%** (`n=22`, +1.52%), `ASML` **80.8%** (`n=26`, +1.62%), `GOOG` **77.3%**, `AMZN` & `ROST` **76.9%**.

**S&P 500 (242 ranked — Top Medians & Highest Sharpe):**
- Top Medians: `SHOP +3.87%` (`n=11`), `PANW +2.80%` (`n=14`), `DE +2.67%` (`n=26`), `AVGO +2.49%` (`n=17`), `FCX +2.37%` (`n=26`), `AMAT +2.31%`, `AAPL +2.27%`, `MNST +2.24%`, `KLAC +2.11%`, `DXCM +2.08%`.
- Top Sharpe (`rf=0.0004`): `KMB` **0.712** (`n=26`, +1.05%, 76.9% WR, `p_corr=0.1073`), `SHW` **0.641** (`n=26`, +1.40%, 80.8% WR, `p_corr=0.1073`), `KHC` **0.616** (`n=11`, +0.78%), `LMT` **0.550** (`n=26`, +0.82%), `MNST` **0.529**.
- Fixed `BRK-B`: `n=26`, Med **+0.49%**, Mean +0.55%, WR 61.5%, `p_corr=0.4061`, 2025 `+2.37%`.

---

## 💻 2. Corrected Cyber Monday Window (`days_before=3, days_after=2`, `Mon Open → Cyber Monday Close`)

*Methodology fix:* `days_after=2` exits on Cyber Monday Close (2nd NYSE trading day after Thanksgiving), replacing prior mislabeled `days_after=4` (Wednesday) runs.

| Index / Benchmark | Ranked (Pos Med %) | EW Med / Mean | EW WR (`p_wilcox`) | BH Significant ($q < 0.05$) | Benchmark Med (`p`) |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **DJIA** | 29 (19 / 65.5%) | +0.53% / +0.45% | 61.5% (`0.0582`) | **1:** `AMZN` (`+1.72%` med, `+3.70%` avg, 80.8% WR, `q=0.0086`, `sh=0.557`) | `^DJI` +0.25% (`0.3355`), alpha **`p=0.0055`** |
| **NASDAQ-100** | 81 (59 / 72.8%) | **+0.70%** / +0.72% | **69.2%** (`0.0279`) | **2:** `AMZN` (`q=0.0239`), `MNST` (`+1.68%`, 80.8% WR, `q=0.0488`, `sh=0.597`) | `^NDX` +0.47% (`0.1236`), `QQQ` +0.71% (`0.0994`) |
| **S&P 500** | 242 (151 / 62.4%) | +0.40% / +0.39% | 61.5% (`0.0750`) | **0** (`AMZN` `q=0.0715`, `MNST`/`TMO`/`SBAC` `q=0.1419`) | `^GSPC` +0.31% (`0.2496`), `SPY` +0.28% (`0.1833`) |

- **Empirical Decay from Black Friday to Cyber Monday:** Broad-market median returns and win rates **peak on Black Friday Close** and give back roughly half their gains by Monday Close (`^DJI` +0.72% → +0.25%; `^NDX` +1.12% → +0.47%; `^GSPC` +0.71% → +0.31%). Only **`AMZN`** and **`MNST`** carry statistically significant BH-FDR signal through Cyber Monday.

---

## 🎅 3. Santa Claus Rally Window (`Last 5 Trading Days + First 2 Trading Days`)

*Calendar fix:* Corrected NYSE Rule 7.2 (`sunday_to_monday`) restores December 31 trading days in 2004, 2010, and 2021 when Jan 1 falls on Saturday.

| Index | Ranked (Pos Med %) | EW Med / Mean | EW WR (`p_wilcox`) | BH Significant ($q < 0.05$) | Benchmark Med (`p`) |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **DJIA** | 29 (23 / 79.3%) | **+0.90%** / +1.10% | **80.8%** (`0.0088`) | **7 (24.1%):** `DIS`, `JPM`, `V`, `CVX`, `VZ`, `MRK`, `WMT` | `^DJI` +0.97% (`0.0179`), alpha **`p=0.0006`** |
| **NASDAQ-100** | 72 (50 / 69.4%) | +0.79% / +1.09% | 73.1% (`0.0553`) | **0** (`MU`, `ROST` lowest `q=0.1554`) | `^NDX` +0.76% (`0.1135`), `QQQ` +0.87% (`0.0825`) |
| **S&P 500** | 227 (169 / 74.4%) | **+0.87%** / +0.93% | **80.8%** (`0.0167`) | **0** (top `q=0.0959`; `KMI` `sh=0.802`) | `^GSPC` +0.94% (`0.0355`), `SPY` +0.98% (`0.0279`) |

---

## 📈 2025 Standalone Performance & 2026 Schedule

- **2025 Thanksgiving (`2025-11-24 → 2025-11-28`):** Top-3 historical year in all indices (EW mean: DJIA **+3.20%**, NDX **+3.41%**, S&P **+2.61%**; WR 86.3–90.0%; benchmarks `^DJI` +2.94%, `^NDX` +3.97%, `^GSPC` +3.20%).
- **2025 Cyber Monday (`2025-11-24 → 2025-12-01`):** Slight consolidation vs Friday in broad baskets (EW mean: DJIA +2.54%, NDX +3.12%, S&P +1.94%), while BH leaders `MNST` (+5.19%) and `AMZN` (+5.09%) surged.
- **2025 Santa Rally (`2025-12-24 → 2026-01-05`):** Flat benchmarks (`SPY -0.03%`, `^NDX -0.71%`), yet DJIA EW returned **+1.57%** (`56.7%` WR) and all **7/7 BH-significant DJIA stocks** were positive (`CVX +8.96%`, `JPM +2.39%`, `MRK +1.96%`, `WMT +1.63%`, `DIS +1.00%`, `VZ +0.75%`, `V +0.12%`).
- **2026 Exact Windows (US Thanksgiving = Thu Nov 26, 2026):**
  - Thanksgiving: **Mon Nov 23, 2026 (Open)** → **Fri Nov 27, 2026 (1:00 PM ET Close)**
  - Cyber Monday: **Mon Nov 23, 2026 (Open)** → **Mon Nov 30, 2026 (4:00 PM ET Close)**
  - Santa Claus Rally: **Thu Dec 24, 2026 (Open)** → **Tue Jan 5, 2027 (4:00 PM ET Close)**

---

## 🔬 Metric Definitions Note (`sharpe` vs `effect_size`)
- **`effect_size`:** Unadjusted Cohen's $d = \mu / \sigma$.
- **`sharpe`:** Excess return per unit risk assuming a ~2.5% annualized risk-free benchmark prorated to a ~4-trading-day holiday window: $( \mu - 0.0004 ) / \sigma$.

*All results strictly for research and educational analysis; historical seasonality does not guarantee future returns.*
