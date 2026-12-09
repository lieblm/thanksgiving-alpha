# Comparison: Thanksgiving (`days_after=1`) vs. Cyber Monday (`days_after=2`) (2000-2026)

**Period:** 27 years (2000-2026), across DJIA (30), NASDAQ-100 (98), and S&P 500 (269)  
**Shared entry:** 3 NYSE trading days before Thanksgiving (Monday Open)  
**Exit horizons:** Black Friday Close at 1:00 PM ET (`days_after = 1`) vs. Cyber Monday Close at 4:00 PM ET (`days_after = 2`)

---

## Main Findings (2000-2026)

Over 27 years of data, broad indices still tend to peak at Friday's early close rather than on Cyber Monday. Extending the holding period over the weekend lowers median index returns across all three universes (`^DJI` +0.80% -> +0.26%, `^NDX` +1.11% -> +0.60%, `^GSPC` +0.76% -> +0.43%).

Two thresholds shifted after adding 2026:
- **Black Friday Close:** six DJIA stocks (`AAPL`, `HD`, `NKE`, `MCD`, `WMT`, `UNH`) now pass Benjamini-Hochberg FDR ($q < 0.05$).
- **Cyber Monday Close:** all three equal-weighted portfolios now sit below `p < 0.05` (`p = 0.0346` DJIA, `p = 0.0170` NDX, `p = 0.0477` S&P 500), while `AMZN` remains the only single stock below $q < 0.05$ (`q = 0.0133` DJIA, `q = 0.0373` NASDAQ-100).

---

## Side-by-Side Portfolio and Benchmark Comparison (2000-2026)

| Metric / series | Thanksgiving (`Mon Open -> Black Fri Close`) | Cyber Monday (`Mon Open -> Cyber Mon Close`) | Change (`Mon - Fri`) |
| :--- | :---: | :---: | :---: |
| **DJIA EW Portfolio** | **+0.80%** med / +0.97% mean / 74.1% WR (**p=0.0065**) | +0.60% med / +0.57% mean / 63.0% WR (**p=0.0346**) | -0.20% med / -11.1 pp WR |
| **DJIA `^DJI` benchmark** | +0.80% med / +0.67% mean / 66.7% WR (`p=0.0613`) | +0.26% med / +0.20% mean / 59.3% WR (`p=0.2423`) | -0.54% med / `^DJI` fades |
| **DJIA EW alpha vs `^DJI`** | +0.17% med / 70.4% beat (**p=0.0093**) | **+0.23% med** / 66.7% beat (**p=0.0038**) | EW resists Monday fade |
| **DJIA BH-sig stocks ($q < 0.05$)** | **6 / 29 (`AAPL,HD,NKE,MCD,WMT,UNH`)** | **1 / 29 (`AMZN`, `q=0.0133`)** | -5 (`AMZN` stays significant) |
| **NASDAQ-100 EW Portfolio** | **+1.29%** med / +1.04% mean / 74.1% WR (**p=0.0205**) | +0.71% med / +0.76% mean / 70.4% WR (**p=0.0170**) | -0.58% med / -3.7 pp WR |
| **NASDAQ-100 `^NDX` benchmark** | **+1.11%** med / +0.69% mean / 63.0% WR (**p=0.0366**) | +0.60% med / +0.47% mean / 63.0% WR (`p=0.1054`) | -0.51% med |
| **NASDAQ-100 `QQQ` benchmark** | **+1.01%** med / +0.64% mean / 59.3% WR (**p=0.0407**) | +0.63% med / +0.51% mean / 66.7% WR (`p=0.0888`) | -0.38% med |
| **NASDAQ-100 BH-sig ($q < 0.05$)** | 0 / 81 (`MNST/AAPL/ROST q=0.0973`) | **1 / 81 (`AMZN q=0.0373`)** | +1 (`AMZN`) |
| **S&P 500 EW Portfolio** | **+0.76%** med / +1.06% mean / 74.1% WR (**p=0.0181**) | +0.65% med / +0.48% mean / 63.0% WR (**p=0.0477**) | -0.11% med / -11.1 pp WR |
| **S&P 500 `^GSPC` benchmark** | +0.76% med / +0.74% mean / 66.7% WR (`p=0.0555`) | +0.43% med / +0.29% mean / 59.3% WR (`p=0.1868`) | -0.33% med |
| **S&P 500 EW alpha vs `^GSPC`** | **+0.30% med** / 70.4% beat (**p=0.0140**) | +0.09% med / 63.0% beat (`p=0.0741`) | Alpha weakens Monday |
| **Stocks with positive median (%)** | 89.7% / 87.7% / 91.4% (DJIA / NDX / S&P) | 72.4% / 76.5% / 70.1% (DJIA / NDX / S&P) | -11 to -21 pp breadth drop |

---

## Stock-Level Transitions and 2026 Behavior

### Historical weekend strengtheners vs. faders (2000-2026)
| Symbol | Index | Thanksgiving (`Fri Close`) | Cyber Monday (`Mon Close`) | Pattern |
| :--- | :--- | :--- | :--- | :--- |
| `AMZN` | All 3 | +1.69% med, +2.05% mean, 74.1% WR, `sh=0.451` | **+1.65% med, +3.54% mean, 77.8% WR**, `sh=0.539` (`q=0.0133` DJIA) | Higher mean (+1.49 pp) and win rate on Cyber Monday |
| `PANW` | NDX / S&P | +2.54% med (`n=15`), 73.3% WR | **+3.92% med, 86.7% WR**, `p=0.0319` (2026: +11.65% Mon) | Higher median (+1.38% med, +13.4 pp WR) |
| `NUE` | S&P 500 | +2.17% med, 70.4% WR, `sh=0.518` | **+2.30% med**, 70.4% WR, `sh=0.606` (2026: +5.08%) | Lower Monday volatility lifts Sharpe (`p=0.0021`) |
| `HD` | DJIA | **+1.50% med**, **77.8% WR**, `q=0.0406***` | +0.62% med, 59.3% WR, `sh=0.362` | Retail fades Monday (-0.88% med, -18.5 pp WR) |
| `NKE` | DJIA | **+1.18% med**, **77.8% WR**, `q=0.0406***` | +0.24% med, 70.4% WR (2026: +11.84% -> +8.69%) | Typically peaks on Black Friday |
| `INTU` | NDX / S&P | -0.76% med, -1.51% mean, 44.4% WR | -1.18% med, -1.78% mean, 40.7% WR | Multi-index underperformer across both windows |

### 2026 outcome (`2026-11-23 -> 2026-11-27` vs `2026-11-30`)
In 2026, DJIA (+3.71% -> +3.44%) and S&P 500 (+2.78% -> +2.62%) EW means trimmed slightly by Monday's close, while win rates ticked up (86.7% -> 90.0% DJIA; 84.2% -> 85.4% S&P 500; 66.7% -> 71.9% NDX) as Monday's tech bounce lifted `^NDX` (-0.61% -> +0.66%) and `^GSPC` (+0.97% -> +1.62%). Across the full 27-year record, however, Black Friday Close (1:00 PM ET, next occurrence Fri Nov 26, 2027) remains the stronger exit for broad baskets, with weekend holds justified primarily for `AMZN`, `PANW`, and `NUE`. Note that historical figures carry survivorship bias from current constituent lists.
