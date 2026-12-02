# Empirical Comparison: Thanksgiving (`days_after=1`) vs. Cyber Monday (`days_after=2`) (2000–2026)

**Study Period:** 27 years (2000–2026), across DJIA (30), NASDAQ-100 (98), and S&P 500 (269)  
**Shared Entry:** 3 NYSE trading days before Thanksgiving (**Monday Open**)  
**Two Exit Horizons:**
- **Thanksgiving (`days_after = 1`):** **Black Friday Close** (1:00 PM ET half-day)
- **Cyber Monday (`days_after = 2`):** **Cyber Monday Close** (4:00 PM ET, 2nd NYSE trading day after Thanksgiving)

---

## 🎯 Core Empirical Conclusion (2000–2026)

Adding the completed **2026** season reinforces the core structural pattern while introducing two important 27-year milestones:

1. **Broad Indices Still Peak on Black Friday Close:** Across all 3 universes, Equal-Weighted and cap-weighted medians are higher on Black Friday Close than on Cyber Monday Close (`^DJI` +0.80% → +0.26%, `^NDX` +1.11% → +0.60%, `^GSPC` +0.76% → +0.43%).
2. **DJIA & Cyber Monday Statistical Significance Expanded in 2026:** On **Black Friday Close**, **6 DJIA constituents (`AAPL, HD, NKE, MCD, WMT, UNH`)** now pass Benjamini-Hochberg FDR ($q < 0.05$). Through **Cyber Monday Close**, **all 3 Equal-Weighted portfolios now achieve `p < 0.05`** (`p = 0.0346` DJIA, `p = 0.0170` NDX, `p = 0.0477` S&P 500), while **`AMZN`** remains the lone single-stock BH-FDR survivor (`q = 0.0133` DJIA, `q = 0.0373` NDX).

---

## 📊 Side-by-Side Portfolio & Benchmark Comparison (2000–2026)

| Metric / Series | Thanksgiving (`Mon Open → Black Fri Close`) | Cyber Monday (`Mon Open → Cyber Mon Close`) | Change (`Mon − Fri`) |
| :--- | :---: | :---: | :---: |
| **DJIA EW Portfolio** | **+0.80%** med / +0.97% mean / 74.1% WR (**`p=0.0065`**) | +0.60% med / +0.57% mean / 63.0% WR (**`p=0.0346`**) | -0.20% med / -11.1 pp WR |
| **DJIA `^DJI` Benchmark** | +0.80% med / +0.67% mean / 66.7% WR (`p=0.0613`) | +0.26% med / +0.20% mean / 59.3% WR (`p=0.2423`) | -0.54% med / `^DJI` fades |
| **DJIA EW Alpha vs `^DJI`** | +0.17% med / 70.4% beat (**`p=0.0093`**) | **+0.23% med** / 66.7% beat (**`p=0.0038`**) | EW resists Monday fade |
| **DJIA BH-Sig Stocks ($q < 0.05$)** | **6 / 29 (`AAPL,HD,NKE,MCD,WMT,UNH`)** | **1 / 29 (`AMZN`, `q=0.0133`)** | -5 (`AMZN` rises to #1 sig) |
| **NASDAQ-100 EW Portfolio** | **+1.29%** med / +1.04% mean / 74.1% WR (**`p=0.0205`**) | +0.71% med / +0.76% mean / 70.4% WR (**`p=0.0170`**) | -0.58% med / -3.7 pp WR |
| **NASDAQ-100 `^NDX` Benchmark** | **+1.11%** med / +0.69% mean / 63.0% WR (**`p=0.0366`**) | +0.60% med / +0.47% mean / 63.0% WR (`p=0.1054`) | -0.51% med |
| **NASDAQ-100 `QQQ` Benchmark** | **+1.01%** med / +0.64% mean / 59.3% WR (**`p=0.0407`**) | +0.63% med / +0.51% mean / 66.7% WR (`p=0.0888`) | -0.38% med |
| **NASDAQ-100 BH-Sig ($q < 0.05$)** | **0 / 81** (`MNST/AAPL/ROST q=0.0973`) | **1 / 81 (`AMZN q=0.0373`)** | +1 (`AMZN`) |
| **S&P 500 EW Portfolio** | **+0.76%** med / +1.06% mean / 74.1% WR (**`p=0.0181`**) | +0.65% med / +0.48% mean / 63.0% WR (**`p=0.0477`**) | -0.11% med / -11.1 pp WR |
| **S&P 500 `^GSPC` Benchmark** | +0.76% med / +0.74% mean / 66.7% WR (`p=0.0555`) | +0.43% med / +0.29% mean / 59.3% WR (`p=0.1868`) | -0.33% med |
| **S&P 500 EW Alpha vs `^GSPC`** | **+0.30% med** / 70.4% beat (**`p=0.0140`**) | +0.09% med / 63.0% beat (`p=0.0741`) | Alpha weakens Monday |
| **Stocks with Positive Median (%)** | **89.7% / 87.7% / 91.4%** (DJIA / NDX / S&P) | 72.4% / 76.5% / 70.1% (DJIA / NDX / S&P) | -11 to -21 pp breadth drop |

---

## 🔍 Stock-Level Transitions & 2026 Real-World Contrast

### Historical Weekend Strengtheners vs. Faders (`2000–2026`)
| Symbol | Index | Thanksgiving (`Fri Close`) | Cyber Monday (`Mon Close`) | Pattern |
| :--- | :--- | :--- | :--- | :--- |
| **`AMZN`** | All 3 | +1.69% med, +2.05% mean, 74.1% WR, `sh=0.451` | **+1.65% med, +3.54% mean, 77.8% WR**, `sh=0.539` (`q=0.0133` DJIA) | Cyber Monday e-commerce catalyst adds +1.49 pp mean & WR |
| **`PANW`** | NDX / S&P | +2.54% med (`n=15`), 73.3% WR | **+3.92% med, 86.7% WR**, `p=0.0319` (`2026: +11.65%` Mon) | Cyber-security momentum strengthens (+1.38% med, +13.4 pp WR) |
| **`NUE`** | S&P 500 | +2.17% med, 70.4% WR, `sh=0.518` | **+2.30% med**, 70.4% WR, **`sh=0.606`** (`2026: +5.08%`) | Lower Monday volatility lifts Sharpe (`p=0.0021`) |
| **`HD`** | DJIA | **+1.50% med**, **77.8% WR**, `q=0.0406***` | +0.62% med, 59.3% WR, `sh=0.362` | Classic retail Friday peak (-0.88% med, -18.5 pp WR) |
| **`NKE`** | DJIA | **+1.18% med**, **77.8% WR**, `q=0.0406***` | +0.24% med, 70.4% WR (`2026: +11.84%` → `+8.69%`) | Peaks on Black Friday in typical years |
| **`INTU`** | NDX / S&P | -0.76% med, -1.51% mean, 44.4% WR | **-1.18% med, -1.78% mean**, 40.7% WR | Consistent multi-index underperformer |

### 2026 Exception Note (`2026-11-23 → 2026-11-27` vs `2026-11-30`)
- While DJIA (`+3.71% → +3.44%`) and S&P 500 (`+2.78% → +2.62%`) EW averages trimmed slightly by Cyber Monday Close, win rates actually ticked **higher** (`86.7% → 90.0%` DJIA; `84.2% → 85.4%` S&P 500; `66.7% → 71.9%` NDX) as Monday's broad tech rebound lifted `^NDX` (`-0.61% → +0.66%`) and `^GSPC` (`+0.97% → +1.62%`).
- Even with that 2026 nuance, the **27-year base rate still favors exiting broad index baskets at Black Friday Close** (`Fri Nov 26, 2027, 1:00 PM ET`), reserving weekend holds for selective catalysts (`AMZN`, `PANW`, `NUE`).
