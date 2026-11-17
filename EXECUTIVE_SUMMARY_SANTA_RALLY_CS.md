# Exekutivní souhrn: Santa Claus Rally analýza (2000–2025)

**Období:** 26 let (2000–2025, včetně okna 2025–2026 končícího 5. ledna 2026)  
**Okno:** Posledních 5 obchodních dnů roku + první 2 obchodní dny nového roku (`days_before=5, days_after=2`)  
**Analyzovaná univerza:** DJIA (30), NASDAQ-100 (98), S&P 500 (269) — 244 unikátních hodnocených akcií (`min_trades=15`), 8 742 pozorování

---

## 🎯 Hlavní závěry

1. **DJIA soustřeďuje všech 7 statisticky významných titulů (`24.1 %` indexu):** Po opravě kalendáře NYSE Rule 7.2 (`sunday_to_monday` pro Nový rok v sobotu) a zvláštních uzavírek NYSE prochází přes 26 let Benjamini-Hochbergovou korekcí ($q < 0.05$) **7 z 29 hodnocených blue-chip akcií DJIA**:
   - **`DIS`** (`+2.32 %` med, 73.1 % WR, $q=0.0257$, Sharpe 0.627)
   - **`JPM`** (`+2.13 %` med, 73.1 % WR, $q=0.0257$, Sharpe **0.648**)
   - **`V`** (`+1.28 %` med, **77.8 % WR**, `n=18`, $q=0.0489$, Sharpe 0.597)
   - **`CVX`** (`+1.27 %` med, 76.9 % WR, $q=0.0489$, Sharpe 0.453)
   - **`VZ`** (`+1.19 %` med, 61.5 % WR, $q=0.0489$, Sharpe 0.545)
   - **`MRK`** (`+1.03 %` med, 73.1 % WR, $q=0.0489$, Sharpe 0.445)
   - **`WMT`** (`+0.85 %` med, 76.9 % WR, $q=0.0489$, Sharpe 0.387)
2. **Silná portfoliová a indexová sezónnost:** Rovnovážná portfolia DJIA (`+0.90 %` med, **`80.8 %` WR**, **`p = 0.0088`**) i S&P 500 (`+0.87 %` med, **`80.8 %` WR**, **`p = 0.0167`**) jsou statisticky významná, stejně jako široké benchmarky `^DJI` (`p = 0.0179`), `^GSPC` (`p = 0.0355`) a `SPY` (`p = 0.0279`). Portfolio DJIA poráží samotný `^DJI` v **`73.1 %` let** (`p = 0.0006`).
3. **Out-of-sample validace 2025 (`2025-12-24 → 2026-01-05`):** Přestože indexy `SPY` (`-0.03 %`), `^GSPC` (`-0.04 %`) a `^NDX` (`-0.71 %`) mírně ztrácely, **všech 7 ze 7 statisticky významných akcií DJIA skončilo v zisku (`100 %` úspěšnost, průměr `+2.40 %`, medián `+1.63 %`)** v čele s `CVX` (`+8.96 %`), `JPM` (`+2.39 %`) a `MRK` (`+1.96 %`).

---

## 📊 Přehled výsledků napříč indexy (2000–2025)

| Index | Hodnoceno / Vesmír | Kladný medián | EW Medián / Průměr | EW WR (`p_wilcox`) | BH-Sig ($q < 0.05$) | Benchmark Medián (`p`) | EW Alfa vs Index (`p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **DJIA** | 29 / 30 | 79.3 % (23/29) | **+0.90 %** / +1.10 % | **80.8 %** (**0.0088**) | **7 (24.1 %)** | `^DJI` +0.97 % (**0.0179**) | +0.19 % (73.1 %, **0.0006**) |
| **NASDAQ-100** | 72 / 98 | 69.4 % (50/72) | +0.79 % / +1.09 % | 73.1 % (0.0553) | 0 | `^NDX` +0.76 % (0.1135) | +0.18 % (53.8 %, 0.3264) |
| **S&P 500** | 227 / 269 | 74.4 % (169/227) | **+0.87 %** / +0.93 % | **80.8 %** (**0.0167**) | 0 | `^GSPC` +0.94 % (**0.0355**) | +0.14 % (61.5 %, 0.1638) |

*Poznámka: V S&P 500/NASDAQ-100 dosahují nejvyššího Sharpe bez splnění FDR ($q=0.0959$ v S&P 500) například `KMI` (`n=15`, +2.31 %, 86.7 % WR, Sharpe 0.802), `MU` (+3.60 %, Sharpe 0.501), `WMB` (+3.20 %, Sharpe 0.598) a `COF` (+2.45 %, Sharpe 0.571).*

---

## 📈 Výsledky 2025 a kalendář pro přelom let 2026–2027

- **Sezóna 2025 (`2025-12-24 → 2026-01-05`):**
  - **DJIA:** EW `+1.57 %` (`+0.58 %` med, `56.7 %` WR), `^DJI +1.14 %`. Lídři: `INTC +11.94 %`, `NKE +9.60 %`, `CVX +8.96 %`, `DOW +8.50 %`, `CAT +5.74 %`.
  - **NASDAQ-100:** EW `+0.35 %` (`-0.25 %` med, `47.4 %` WR), `^NDX -0.71 %`. Lídři: `ASML +15.89 %`, `MU +12.33 %`, `INTC +11.94 %`; propadáky: `PLTR -9.90 %`, `TSLA -7.54 %`.
  - **S&P 500:** EW `+0.82 %` (`+0.49 %` med, `57.7 %` WR), `^GSPC -0.04 %`. Lídři: `SLB +14.75 %`, `HAL +13.31 %`, `MU +12.33 %`.
- **Kalendář Santa Claus Rally 2026–2027:**
  - **Vstup (Open):** **Čtvrtek 24. prosince 2026 (09:30 ET)** *(zkrácená seance do 13:00 ET)*
  - **Výstup (Close):** **Úterý 5. ledna 2027 (16:00 ET)** *(1. 1. 2027 je NYSE uzavřena)*
- **Praktická alokace:** Historická i nedávná data upřednostňují hodnotové/cyklické blue chips z DJIA (`DIS, JPM, V, CVX, VZ, MRK, WMT`) oproti dříve silným růstovým titulům z Thanksgivingu (`TSLA` v Santa Rally `-3.41 %` med, `AVGO -1.66 %`, `NFLX -1.59 %`, `INTU -1.28 %`).

*Detailní srovnání a tabulky naleznete v [`_santa/ANALYSIS_SANTA_RALLY_COMPARISON.md`](_santa/ANALYSIS_SANTA_RALLY_COMPARISON.md) a [`EXECUTIVE_SUMMARY_SANTA_RALLY.md`](EXECUTIVE_SUMMARY_SANTA_RALLY.md).*
