# Empirical Comparison: Thanksgiving (`days_after=1`) vs. Cyber Monday (`days_after=2`) (2000–2025)

**Study Period:** 26 years (2000–2025), across DJIA (30), NASDAQ-100 (98), and S&P 500 (269)  
**Shared Entry:** 3 NYSE trading days before Thanksgiving (**Monday Open**)  
**Two Exit Horizons:**
- **Thanksgiving (`days_after = 1`):** **Black Friday Close** (1:00 PM ET half-day)
- **Cyber Monday (`days_after = 2`):** **Cyber Monday Close** (4:00 PM ET, 2nd NYSE trading day after Thanksgiving)

---

## 🎯 Core Empirical Conclusion: Broad Indices Peak on Black Friday; Only Select Leaders Extend to Cyber Monday

Comparing the 26-year evidence on equal-weighted baskets, cap-weighted benchmarks, and 262 individual ranked stocks reveals a sharp structural contrast between Friday Close and Monday Close:

1. **Broad-Market Momentum Decays After Black Friday:** Across every universe and benchmark, median returns, mean returns, and annual win rates **drop meaningfully** when holding over the weekend to Cyber Monday Close.
2. **Yet Single-Stock Statistical Power Shifts:** On Black Friday Close (`days_after=1`), broad market gains make **0 individual stocks** pass Benjamini-Hochberg FDR ($q < 0.05$), even though all 3 EW portfolios are significant (`p <= 0.0279`). By Cyber Monday Close (`days_after=2`), while broad indices consolidate, **`AMZN`** and **`MNST`** widen their gap enough to achieve **strict BH-FDR significance ($q < 0.05$)**.

---

## 📊 Side-by-Side Portfolio & Benchmark Comparison (2000–2025)

| Metric / Series | Thanksgiving (`Mon Open → Black Fri Close`) | Cyber Monday (`Mon Open → Cyber Mon Close`) | Change (`Mon − Fri`) |
| :--- | :---: | :---: | :---: |
| **DJIA EW Portfolio** | **+0.79%** med / +0.86% mean / 73.1% WR (**`p=0.0110`**) | +0.53% med / +0.45% mean / 61.5% WR (`p=0.0582`) | -0.26% med / -11.6 pp WR |
| **DJIA `^DJI` Benchmark** | +0.72% med / +0.57% mean / 65.4% WR (`p=0.0907`) | +0.25% med / +0.09% mean / 57.7% WR (`p=0.3355`) | -0.47% med / `^DJI` fades |
| **DJIA EW Alpha vs `^DJI`** | +0.14% med / 69.2% beat (**`p=0.0167`**) | **+0.23% med** / 65.4% beat (**`p=0.0055`**) | EW resists Monday fade |
| **DJIA BH-Sig Stocks ($q < 0.05$)** | **0 / 29** (floor `q=0.0571`) | **1 / 29 (`AMZN`, `q=0.0086`)** | +1 (`AMZN`) |
| **NASDAQ-100 EW Portfolio** | **+1.28%** med / +1.01% mean / 73.1% WR (**`p=0.0279`**) | +0.70% med / +0.72% mean / 69.2% WR (**`p=0.0279`**) | -0.58% med / -3.9 pp WR |
| **NASDAQ-100 `^NDX` Benchmark** | **+1.12%** med / +0.73% mean / 65.4% WR (**`p=0.0334`**) | +0.47% med / +0.46% mean / 61.5% WR (`p=0.1236`) | -0.65% med (loses `p<0.05`) |
| **NASDAQ-100 `QQQ` Benchmark** | **+1.06%** med / +0.70% mean / 61.5% WR (**`p=0.0376`**) | +0.71% med / +0.52% mean / 65.4% WR (`p=0.0994`) | -0.35% med |
| **NASDAQ-100 BH-Sig ($q < 0.05$)** | **0 / 81** (`MNST q=0.1078`) | **2 / 81 (`AMZN 0.0239`, `MNST 0.0488`)** | +2 (`AMZN, MNST`) |
| **S&P 500 EW Portfolio** | **+0.73%** med / +0.99% mean / 73.1% WR (**`p=0.0279`**) | +0.40% med / +0.39% mean / 61.5% WR (`p=0.0750`) | -0.33% med / -11.6 pp WR |
| **S&P 500 `^GSPC` Benchmark** | +0.71% med / +0.73% mean / 65.4% WR (`p=0.0714`) | +0.31% med / +0.24% mean / 57.7% WR (`p=0.2496`) | -0.40% med |
| **S&P 500 EW Alpha vs `^GSPC`** | **+0.29% med** / 69.2% beat (**`p=0.0247`**) | +0.09% med / 61.5% beat (`p=0.1135`) | Alpha weakens Monday |
| **Stocks with Positive Median (%)** | **86.2% / 90.1% / 90.5%** (DJIA / NDX / S&P) | 65.5% / 72.8% / 62.4% (DJIA / NDX / S&P) | -17 to -28 pp breadth drop |

---

## 🔍 Stock-Level Transitions: Who Strengthens vs. Who Fades Over the Weekend?

### Stocks That Strengthen Through Cyber Monday
| Symbol | Index | Thanksgiving (`Fri Close`) | Cyber Monday (`Mon Close`) | Empirical Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| **`AMZN`** | DJIA / NDX / S&P | +1.78% med, +2.22% mean, 76.9% WR, `sh=0.490` | **+1.72% med, +3.70% mean, 80.8% WR**, `sh=0.557` (`q=0.0086` DJIA) | Direct Cyber Monday retail catalyst lifts mean +1.48 pp and win rate |
| **`MNST`** | NDX / S&P | +2.24% med, +2.47% mean, **84.6% WR**, `sh=0.529` | +1.68% med, +2.02% mean, **80.8% WR**, **`sh=0.597`** (`q=0.0488` NDX) | Lower Monday variance raises Sharpe ratio to highest in NDX/S&P |
| **`PANW`** | NDX / S&P | +2.80% med (`n=14`), 71.4% WR | **+3.43% med, 85.7% WR**, `p=0.0520` | Cyber-security momentum strengthens (`2025: +2.54%` Fri) |
| **`NUE`** | S&P 500 | +1.88% med, 69.2% WR, `sh=0.498` | **+2.19% med**, 69.2% WR, **`sh=0.571`** (`2025: +5.92%`) | Cyclical industrial follow-through (`p=0.0036`) |
| **`AAPL`** | All 3 | **+2.27% med**, +1.83% mean, 69.2% WR, `sh=0.453` | +1.91% med, **+2.36% mean**, 69.2% WR, `sh=0.491` (`2025: +4.50%`) | Higher average upside on Cyber Monday despite slightly lower median |

### Stocks That Fade or Deteriorate After Black Friday
| Symbol | Index | Thanksgiving (`Fri Close`) | Cyber Monday (`Mon Close`) | Net Change |
| :--- | :--- | :--- | :--- | :--- |
| **`HD`** | DJIA | **+1.38% med**, 76.9% WR, `sh=0.417` | +0.61% med, 57.7% WR, `sh=0.324` | Classic retail fade (-0.77% med, -19.2 pp WR) |
| **`NKE`** | DJIA | **+1.16% med**, 76.9% WR, `sh=0.386` | +0.17% med, 69.2% WR (`2025: +5.28%` exception) | Median shrinks -0.99% on typical Mondays |
| **`DE`** | S&P 500 | +2.67% med, +2.60% mean, 61.5% WR | +2.18% med, +2.29% mean | Modest giveback (-0.49% med) |
| **`GS`** | DJIA | -0.04% med, 46.2% WR | **-0.48% med**, 38.5% WR | Financials underperform (`JPM` -0.04% → -0.41%) |
| **`CRM`** | All 3 | -0.33% med, 40.9% WR (`n=22`) | **-1.17% med**, 36.4% WR | Deepens median loss (-0.84%) |
| **`INTU`** | NDX / S&P | -0.80% med, -1.54% mean | **-1.04% med, -1.80% mean** | Persistent multi-index underperformer |

---

## 📈 2025 Out-of-Sample & 2026 Decision Framework

- **2025 Real-World Proof (`2025-11-24 → 2025-11-28` vs `2025-12-01`):**
  - Broad Equal-Weighted indices peaked on Black Friday and eased by Cyber Monday: DJIA `+3.20% → +2.54%` (`90.0% → 80.0%` WR), NASDAQ-100 `+3.41% → +3.12%` (`86.3% → 82.1%` WR), S&P 500 `+2.61% → +1.94%` (`86.5% → 70.4%` WR).
  - Benchmarks also peaked Friday: `^DJI +2.94% → +2.02%`, `^NDX +3.97% → +3.60%`, `^GSPC +3.20% → +2.65%`.
  - Meanwhile `AMZN` (`+4.79% → +5.09%`) and `MNST` (`+3.86% → +5.19%`) gained incremental upside over Cyber Monday.

### Practical Rule for Next Week (Thanksgiving 2026)
1. **Default Index / Basket Exit → Black Friday (`Fri Nov 27, 2026, 1:00 PM ET`):** Best risk-adjusted breadth across all 3 universes (`QQQ`, `SPY`, or equal-weighted baskets).
2. **Weekend Hold Exception → Cyber Monday (`Mon Nov 30, 2026, 4:00 PM ET`):** Justified empirically **only for selective leaders (`AMZN`, `MNST`)**, or tactical high-Sharpe names (`AVGO`, `AMAT`, `PANW`, `NUE`) — never for broad retail (`HD`, `NKE`), financials (`GS`, `JPM`), or enterprise software laggards (`INTU`, `CRM`).
