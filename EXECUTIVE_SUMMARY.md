# Executive Summary: US Holiday Seasonality Analysis — Thanksgiving & Cyber Monday (2000–2026) & Santa Claus Rally (2000–2025)

**Analysis Period:** 27 years (**2000–2026**) for Thanksgiving & Cyber Monday; 26 years (**2000–2025**) for Santa Claus Rally  
**Last Updated:** December 2, 2026  
**Universes Analyzed:** 297 unique stocks across DJIA (30), NASDAQ-100 (98), and S&P 500 (269 defined; 264 unique ranked in Thanksgiving/Cyber Monday)  
**Total Sample Size:** 9,116 stock-year observations (Thanksgiving / Cyber Monday) and 8,742 observations (Santa Claus Rally)

---

## 🎯 Key Takeaways for Investors & Researchers

Adding the completed **2026** Thanksgiving and Cyber Monday season (`2026-11-23 → 2026-11-30`) pushes several DJIA blue-chip leaders across strict Benjamini-Hochberg significance ($q < 0.05$) and elevates all three Equal-Weighted (EW) Cyber Monday portfolios to statistical significance:

1. **Thanksgiving Rally (`days_before=3, days_after=1`, Monday Open → Black Friday Close at 1:00 PM ET, 2000–2026):**
   - **DJIA Individual Breakthrough — 6 BH-Significant Stocks (`20.7%`):** Strong 2026 gains in `NKE` (`+11.84%`), `UNH` (`+9.03%`), `HD` (`+5.74%`), `WMT` (`+5.12%`), `MCD` (`+3.99%`), and `AAPL` (`+3.07%`) lifted all six below $q < 0.05$ (`AAPL, HD, NKE, MCD, WMT` at $q = 0.0406$; `UNH` at $q = 0.0451$).
   - **Broad Portfolio Significance Strengthens:** Positive historical medians appear in **89.7%** of DJIA stocks (`26/29`), **87.7%** of NASDAQ-100 (`71/81`), and **91.4%** of S&P 500 (`223/244`). All three EW portfolios post **74.1% win rates (`20/27` years)** and stronger p-values: DJIA (**`p = 0.0065`**), NASDAQ-100 (**`p = 0.0205`**), and S&P 500 (**`p = 0.0181`**).
   - **Equal-Weight Crushes Cap-Weight Alpha:** EW baskets significantly beat `^DJI` (`p = 0.0093`, `70.4%` of years) and `^GSPC` (`p = 0.0140`, `70.4%` of years).

2. **Cyber Monday (`days_before=3, days_after=2`, Monday Open → Cyber Monday Close at 4:00 PM ET, 2000–2026):**
   - **All 3 EW Portfolios Now Significant:** A standout 2026 Cyber Monday (`DJIA +3.44%`, `S&P 500 +2.62%`, `NDX +1.86%`) brings every index EW portfolio below `p < 0.05` (`p = 0.0346` DJIA, `p = 0.0170` NDX, `p = 0.0477` S&P 500), though broad index medians still remain roughly half of Friday's levels (`^DJI` +0.80% → +0.26%, `^NDX` +1.11% → +0.60%, `^GSPC` +0.76% → +0.43%).
   - **`AMZN` Is the Lone Individual BH-Significant Leader ($q < 0.05$):** Even after dipping `-0.58%` in 2026, **`AMZN`** remains BH-significant in both **DJIA ($q = 0.0133$)** and **NASDAQ-100 ($q = 0.0373$)** (`+1.65%` med, `+3.54%` mean, `77.8%` WR, Wilcoxon `p = 0.0005`). `MNST` moved outside FDR ($q = 0.1512$ in NDX) after declining `-3.31%` in Cyber Monday 2026.

3. **2026 Out-of-Sample Spotlight — Historic Value & Breadth Rotation (`2026-11-23 → 2026-11-30`):**
   - Unlike 2025 (when semis led), **2026 saw massive equal-weight & Dow outperformance over cap-weighted tech**: DJIA EW jumped **`+3.71%`** (`86.7%` WR — 2nd best year since 2000) and S&P 500 EW surged **`+2.78%`** (`84.2%` WR — 2nd best since 2000), vs. `SPY +0.55%` and **`^NDX -0.61%` / `QQQ -0.76%`** as `NVDA (-9.91%)`, `LRCX (-11.27%)`, `AMD (-10.98%)`, and `ADI (-10.34%)` sold off. By Cyber Monday Close, mega-cap tech bounced while DJIA logged its **#1 best Cyber Monday since 2000 (`+3.44%`, `90.0%` WR)**.

4. **Upcoming Santa Claus Rally (`2026-12-24 → 2027-01-05`, 2000–2025 Baseline):**
   - **7 of 29 ranked DJIA stocks (`24.1%`)** hold BH FDR significance ($q < 0.05$): `DIS` ($q=0.0257$), `JPM` ($q=0.0257$), `V`, `CVX`, `VZ`, `MRK`, and `WMT` ($q=0.0489$), with DJIA EW winning **`80.8%`** of years (`p = 0.0088`).

---

## 📊 Cross-Window Performance Summary

### A. Equal-Weighted Portfolios vs. Market Benchmarks (`2000–2026` Thanksgiving/Cyber Monday; `2000–2025` Santa)

| Window & Index | Ranked / Universe | Positive Median (%) | EW Portfolio Median / Mean | EW Win Rate | EW Wilcoxon `p` | BH Significant ($q < 0.05$) | Cap-Weighted Benchmark Median (`p`) | EW Alpha Beat Rate (`p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Thanksgiving — DJIA (27y)** | 29 / 30 | 26 (89.7%) | **+0.80%** / +0.97% | **74.1%** | **0.0065** | **6** (`AAPL,HD,NKE,MCD,WMT,UNH`) | `^DJI` +0.80% (`0.0613`) | **70.4%** (**`0.0093`**) |
| **Thanksgiving — NASDAQ-100 (27y)** | 81 / 98 | 71 (87.7%) | **+1.29%** / +1.04% | **74.1%** | **0.0205** | 0 (`MNST,AAPL,ROST` `0.0973`) | `^NDX` +1.11% (**`0.0366`**) | 63.0% (`0.0502`) |
| **Thanksgiving — S&P 500 (27y)** | 244 / 269 | 223 (91.4%) | **+0.76%** / +1.06% | **74.1%** | **0.0181** | 0 (`KMB,SHW` `0.0845`) | `^GSPC` +0.76% (`0.0555`) | **70.4%** (**`0.0140`**) |
| **Cyber Monday — DJIA (27y)** | 29 / 30 | 21 (72.4%) | **+0.60%** / +0.57% | 63.0% | **0.0346** | **1 (`AMZN`)** | `^DJI` +0.26% (`0.2423`) | **66.7%** (**`0.0038`**) |
| **Cyber Monday — NASDAQ-100 (27y)** | 81 / 98 | 62 (76.5%) | **+0.71%** / +0.76% | 70.4% | **0.0170** | **1 (`AMZN`)** | `^NDX` +0.60% (`0.1054`) | 51.9% (`0.1450`) |
| **Cyber Monday — S&P 500 (27y)** | 244 / 269 | 171 (70.1%) | **+0.65%** / +0.48% | 63.0% | **0.0477** | 0 (`AMZN` `0.1122`) | `^GSPC` +0.43% (`0.1868`) | 63.0% (`0.0741`) |
| **Santa Rally — DJIA (26y)** | 29 / 30 | 23 (79.3%) | **+0.90%** / +1.10% | **80.8%** | **0.0088** | **7 (`DIS,JPM,V,CVX,VZ,MRK,WMT`)** | `^DJI` +0.97% (**`0.0179`**) | **73.1%** (**`0.0006`**) |
| **Santa Rally — NASDAQ-100 (26y)** | 72 / 98 | 50 (69.4%) | +0.79% / +1.09% | 73.1% | 0.0553 | 0 | `^NDX` +0.76% (`0.1135`) | 53.8% (`0.3264`) |
| **Santa Rally — S&P 500 (26y)** | 227 / 269 | 169 (74.4%) | **+0.87%** / +0.93% | **80.8%** | **0.0167** | 0 | `^GSPC` +0.94% (**`0.0355`**) | 61.5% (`0.1638`) |

*Reference ETF benchmarks (`2000–2026`): `SPY` (Thanksgiving med `+0.59%`, WR `70.4%`, `p=0.0583`; Cyber med `+0.32%`, `p=0.1396`) and `QQQ` (Thanksgiving med `+1.01%`, WR `59.3%`, **`p=0.0407`**; Cyber med `+0.63%`, `p=0.0888`). Santa Rally ETF benchmarks (`2000–2025`): `SPY` med `+0.98%` (`p=0.0279`), `QQQ` med `+0.87%` (`p=0.0825`).*

---

## 🏆 Historical Standouts & Underperformers (`2000–2026`)

### 1. Thanksgiving Window (`Mon Open → Black Friday Close`)
- **6 BH-Significant DJIA Constituents ($q < 0.05$, all `n = 27`):**
  - `AAPL`: Med **`+2.54%`**, Mean `+1.88%`, WR `70.4%`, `q = 0.0406`, Sharpe `0.473` (`2026: +3.07%`)
  - `HD`: Med **`+1.50%`**, Mean `+1.85%`, WR **`77.8%`**, `q = 0.0406`, Sharpe `0.455` (`2026: +5.74%`)
  - `UNH`: Med **`+1.40%`**, Mean `+1.96%`, WR `74.1%`, `q = 0.0451`, Sharpe `0.428` (`2026: +9.03%`)
  - `NKE`: Med **`+1.18%`**, Mean `+1.54%`, WR **`77.8%`**, `q = 0.0406`, Sharpe `0.431` (`2026: +11.84%`)
  - `MCD`: Med **`+0.92%`**, Mean `+1.03%`, WR `74.1%`, `q = 0.0406`, Sharpe **`0.490`** (`2026: +3.99%`)
  - `WMT`: Med **`+0.84%`**, Mean `+0.97%`, WR `66.7%`, `q = 0.0406`, Sharpe `0.367` (`2026: +5.12%`)
- **Consistency & Sharpe Leaders Across NASDAQ-100 / S&P 500:** `MNST` (`81.5%` WR, `+2.02%` med), `SHW` (`81.5%` WR, `+1.41%`, Sharpe `0.682`), `GOOGL` (`78.3%` WR, `n=23`), `ROST` (`77.8%` WR), `ASML` (`77.8%` WR), `KMB` (`77.8%` WR, Sharpe **`0.751`**), `KHC` (`n=12`, Sharpe `0.690`), `LMT` (`74.1%` WR, Sharpe `0.560`), `DE` (`+3.08%` med, Sharpe `0.511`), `NUE` (`+2.17%` med, Sharpe `0.518`), `SHOP` (`+4.26%` med, `n=12`), `ENPH` (`+3.61%` med, `n=15`).
- **Consistent Underperformer:** `INTU` (`-0.76%` med, `-1.51%` avg, `44.4%` WR; `2026: -0.76%`).

### 2. Cyber Monday Window (`Mon Open → Cyber Monday Close`, `days_after=2`)
- **BH-Significant Survivor ($q < 0.05$):** **`AMZN`** (`n = 27`, Med `+1.65%`, Mean **`+3.54%`**, WR **`77.8%`**, Wilcoxon `p = 0.0005`, Sharpe `0.539`, DJIA `q = 0.0133`, NDX `q = 0.0373`).
- **Strong Non-FDR Contenders:** `PANW` (`n=15`, `+3.92%` med, `86.7%` WR), `DE` (`+2.44%` med), `NUE` (`+2.30%` med, Sharpe **`0.606`**), `AVGO` (`n=18`, `+1.93%`, `72.2%` WR, Sharpe `0.589`), `AAPL` (`+1.76%`, `70.4%` WR), `SBAC` (`+1.70%`, `74.1%` WR), `MNST` (`+1.66%`, `77.8%` WR), `TMO` (`+1.25%`, `74.1%` WR).

---

## 📈 2026 Standalone Performance Evaluation

| 2026 Window | Index | Observed | EW Mean | EW Median | Win Rate | Benchmark 2026 | Top Performers 2026 | Bottom Performers 2026 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **Thanksgiving**<br>`2026-11-23 → 2026-11-27` | DJIA | 30 | **+3.71%** | **+3.41%** | **86.7%** | `^DJI` +3.12% / `SPY` +0.55% | `NKE` +11.84%, `UNH` +9.03%, `CRM` +8.13% | `INTC` -2.83%, `MSFT` -2.61%, `AMZN` -2.36% |
| **Thanksgiving**<br>`2026-11-23 → 2026-11-27` | NASDAQ-100 | 96 | **+1.81%** | **+2.69%** | 66.7% | `^NDX` -0.61% / `QQQ` -0.76% | `CHTR` +20.66%, `CSGP` +19.10%, `MRNA` +11.37% | `LRCX` -11.27%, `AMD` -10.98%, `ADI` -10.34% |
| **Thanksgiving**<br>`2026-11-23 → 2026-11-27` | S&P 500 | 260 | **+2.78%** | **+3.15%** | **84.2%** | `^GSPC` +0.97% / `SPY` +0.55% | `CHTR` +20.66%, `NKE` +11.84%, `TTWO` +9.78% | `LRCX` -11.27%, `AMD` -10.98%, `ADI` -10.34% |
| **Cyber Monday**<br>`2026-11-23 → 2026-11-30` | DJIA | 30 | **+3.44%** | **+3.03%** | **90.0%** | `^DJI` +3.22% / `SPY` +1.19% | `UNH` +10.19%, `DIS` +8.91%, `NKE` +8.69% | `MSFT` -3.73%, `AMZN` -0.58%, `GS` -0.06% |
| **Cyber Monday**<br>`2026-11-23 → 2026-11-30` | NASDAQ-100 | 96 | +1.86% | +2.07% | 71.9% | `^NDX` +0.66% / `QQQ` +0.33% | `MRNA` +18.75%, `CHTR` +17.81%, `CSGP` +13.71% | `ANSS` -18.31%, `AMD` -10.30%, `SMCI` -9.48% |
| **Cyber Monday**<br>`2026-11-23 → 2026-11-30` | S&P 500 | 260 | **+2.62%** | **+2.55%** | **85.4%** | `^GSPC` +1.62% / `SPY` +1.19% | `CHTR` +17.81%, `TTWO` +13.30%, `PANW` +11.65% | `AMD` -10.30%, `ADI` -9.08%, `LRCX` -8.79% |

- **2026 Consistency & Watchlist Validation:** All **6 newly BH-significant DJIA stocks** finished cleanly green on Thanksgiving (`NKE +11.84%`, `UNH +9.03%`, `HD +5.74%`, `WMT +5.12%`, `MCD +3.99%`, `AAPL +3.07%`), as did **`SHW` (`+5.23%`)**, **`DE` (`+5.20%`)**, **`SHOP` (`+4.64%`)**, **`NUE` (`+4.22%`)**, **`ROST` (`+3.16%`)**, **`KMB` (`+2.89%`)**, and **`PANW` (`+1.37%` Fri → `+11.65%` Mon)**. Conversely, **`AMZN`** (`-2.36%` Fri / `-0.58%` Mon), **`MNST`** (`-2.81%` / `-3.31%`), and **`INTU`** (`-0.76%` / `-1.27%`) trailed.

---

## 📅 Upcoming Calendar Schedule (2026 Santa Rally & 2027 Thanksgiving)

| Window | Entry (Open) | Exit (Close) | Market Schedule Notes (ET) | Empirical Focus |
| :--- | :---: | :---: | :--- | :--- |
| **2026–2027 Santa Claus Rally (`5 before + 2 after`)** | **Thu, Dec 24, 2026** (9:30 AM) | **Tue, Jan 5, 2027** (4:00 PM) | Dec 24 early close 1:00 PM ET; Jan 1, 2027 closed | DJIA BH-significant blue chips (`DIS, JPM, V, CVX, VZ, MRK, WMT`) |
| **2027 Thanksgiving (`days_before=3, days_after=1`)** | **Mon, Nov 22, 2027** (9:30 AM) | **Fri, Nov 26, 2027** (1:00 PM) | Closed Thu Nov 25; Black Friday early close 1:00 PM ET | EW baskets (`p <= 0.0205`) & DJIA 6 BH winners |
| **2027 Cyber Monday (`days_before=3, days_after=2`)** | **Mon, Nov 22, 2027** (9:30 AM) | **Mon, Nov 29, 2027** (4:00 PM) | Full session close on Cyber Monday | Broad EW baskets (`p < 0.05`); `AMZN` (`q=0.0133`) |

*Educational and research purposes only; historical seasonality does not guarantee future results.*
