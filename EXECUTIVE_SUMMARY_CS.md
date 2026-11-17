# Exekutivní souhrn: Sezónní analýza amerických akcií kolem Dne díkůvzdání, Cyber Monday a Santa Claus Rally (2000–2025)

**Období analýzy:** 26 let (2000–2025), včetně samostatného vyhodnocení sezóny 2025 a kalendáře pro rok 2026  
**Datum aktualizace:** 17. listopadu 2026  
**Analyzovaná univerza:** 297 unikátních akcií napříč indexy DJIA (30), NASDAQ-100 (98) a S&P 500 (269 definovaných; 262 unikátních hodnocených)  
**Celkový objem dat:** 8 730 (Thanksgiving / Cyber Monday) a 8 742 (Santa Rally) pozorování akcie-rok

---

## 🎯 Hlavní závěry pro investory a výzkumníky

Rozšířená a metodologicky zpřísněná 26letá studie (2000–2025) potvrzuje **statisticky významnou sezónní anomálii na úrovni rovnovážně vážených (Equal-Weighted, EW) portfolií**, zatímco na úrovni jednotlivých akcií zůstává po korekci na mnohonásobné testování (Benjamini-Hochberg FDR, $q < 0.05$) statisticky průkazný pouze úzký výběr titulů ve správných kalendářních oknech:

1. **Thanksgiving Rally (`days_before=3, days_after=1`, Po Open → Black Friday Close):**
   - **Silný plošný efekt:** Kladný historický medián má **86.2 %** akcií v DJIA (`25/29`), **90.1 %** v NASDAQ-100 (`73/81`) a **90.5 %** v S&P 500 (`219/242`).
   - **Portfoliová významnost potvrzena:** Všechna tři EW portfolia vykazují statisticky významné kladné výnosy (jednostranný Wilcoxonův test: DJIA `p = 0.0110`, NASDAQ-100 `p = 0.0279`, S&P 500 `p = 0.0279`) a překonávají i kapitalizačně vážené benchmarky (`^DJI` alfa `p = 0.0167`, `^GSPC` alfa `p = 0.0247`).
   - **Jednotlivé akcie:** Žádná jednotlivá akcie nedosahuje po FDR korekci hranice `q < 0.05` (nejblíže v DJIA: `AAPL`, `AMZN`, `HD`, `NKE`, `MCD`, `WMT` s `q = 0.0571`). To znamená, že v tradičním týdnu Dne díkůvzdání je edge především **široce tržní / sektorový**.

2. **Cyber Monday (`days_before=3, days_after=2`, Po Open → Cyber Monday Close):**
   - **Faktická oprava okna:** Dřívější analýzy používaly `days_after=4` (středa dva dny po Cyber Monday). Protože `shift_business_days()` počítá **obchodní dny NYSE**, skutečné uzavření v den Cyber Monday je `days_after=2`.
   - **Vrchol v pátek, konsolidace v pondělí:** Prodloužení z Black Friday do Cyber Monday snižuje medián širokých indexů (`^DJI`: `+0.72% → +0.25%`, `^NDX`: `+1.12% → +0.47%`, `^GSPC`: `+0.71% → +0.31%`), ale odhaluje **2 unikátní statisticky významné lídry napříč trhem (`q < 0.05`)**:
     - **`AMZN`:** medián `+1.72%`, průměr `+3.70%`, win rate **`80.8 %`** (`21/26`), Wilcoxon `p = 0.0003` (DJIA `q = 0.0086`, NASDAQ-100 `q = 0.0239`).
     - **`MNST`:** medián `+1.68%`, průměr `+2.02%`, win rate **`80.8 %`** (`21/26`), Wilcoxon `p = 0.0012` (NASDAQ-100 `q = 0.0488`).

3. **Santa Claus Rally (posledních 5 obchodních dnů roku + první 2 dny nového roku):**
   - **Nejsilnější individuální i portfoliová významnost:** Po zavedení pravidla NYSE Rule 7.2 (`sunday_to_monday` pro Nový rok v sobotu) a zvláštních uzavírek NYSE je **7 z 29 hodnocených titulů DJIA (`24.1 %`) statisticky významných po FDR korekci**: `DIS` (`q=0.0257`), `JPM` (`q=0.0257`), `V`, `CVX`, `VZ`, `MRK`, `WMT` (všechny `q=0.0489`).
   - EW portfolio DJIA dosahuje win rate **`80.8 %`** (`p = 0.0088`) a poráží samotný index `^DJI` v `73.1 %` let (`p = 0.0006`).

4. **Out-of-sample validace 2025:** Sezóna Thanksgiving 2025 patřila mezi historicky nejsilnější roky (EW průměr: DJIA **`+3.20 %`**, NASDAQ-100 **`+3.41 %`**, S&P 500 **`+2.61 %`**, úspěšnost `86–90 %`). Cyber Monday přinesl u vybraných lídrů `AMZN +5.09 %` a `MNST +5.19 %`. V Santa Rally 2025 zakončilo všech **7 ze 7** statisticky významných akcií DJIA v zisku (průměr `+2.40 %`, v čele s `CVX +8.96 %`).

---

## 📊 Souhrnné výsledky všech 3 oken (2000–2025, 26 let)

### A. Srovnání indexů a Equal-Weighted portfolií

| Okno & Index | Hodnocené akcie (`n ≥ min`) | Kladný medián (%) | EW Portfolio Medián / Průměr | EW Win Rate | EW Wilcoxon `p` | BH Signifikantní (`q < 0.05`) | Benchmark Medián (`p`) | EW Alfa beat rate (`p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Thanksgiving — DJIA** | 29 / 30 | 25 (86.2 %) | **+0.79 %** / +0.86 % | 73.1 % | **0.0110** | 0 | `^DJI` +0.72 % (`0.0907`) | **69.2 %** (`0.0167`) |
| **Thanksgiving — NASDAQ-100** | 81 / 98 | 73 (90.1 %) | **+1.28 %** / +1.01 % | 73.1 % | **0.0279** | 0 | `^NDX` +1.12 % (`0.0334`) | 61.5 % (`0.0825`) |
| **Thanksgiving — S&P 500** | 242 / 269 | 219 (90.5 %) | **+0.73 %** / +0.99 % | 73.1 % | **0.0279** | 0 | `^GSPC` +0.71 % (`0.0714`) | **69.2 %** (`0.0247`) |
| **Cyber Monday — DJIA** | 29 / 30 | 19 (65.5 %) | +0.53 % / +0.45 % | 61.5 % | 0.0582 | **1 (`AMZN`)** | `^DJI` +0.25 % (`0.3355`) | **65.4 %** (`0.0055`) |
| **Cyber Monday — NASDAQ-100** | 81 / 98 | 59 (72.8 %) | **+0.70 %** / +0.72 % | 69.2 % | **0.0279** | **2 (`AMZN`, `MNST`)** | `^NDX` +0.47 % (`0.1236`) | 50.0 % (`0.2187`) |
| **Cyber Monday — S&P 500** | 242 / 269 | 151 (62.4 %) | +0.40 % / +0.39 % | 61.5 % | 0.0750 | 0 (`AMZN` `0.0715`) | `^GSPC` +0.31 % (`0.2496`) | 61.5 % (`0.1135`) |
| **Santa Rally — DJIA** | 29 / 30 | 23 (79.3 %) | **+0.90 %** / +1.10 % | **80.8 %** | **0.0088** | **7 (24.1 %)** | `^DJI` +0.97 % (`0.0179`) | **73.1 %** (`0.0006`) |
| **Santa Rally — NASDAQ-100** | 72 / 98 | 50 (69.4 %) | +0.79 % / +1.09 % | 73.1 % | 0.0553 | 0 | `^NDX` +0.76 % (`0.1135`) | 53.8 % (`0.3264`) |
| **Santa Rally — S&P 500** | 227 / 269 | 169 (74.4 %) | **+0.87 %** / +0.93 % | **80.8 %** | **0.0167** | 0 | `^GSPC` +0.94 % (`0.0355`) | 61.5 % (`0.1638`) |

*Poznámka k minimálnímu počtu obchodů: `min_trades=15` pro DJIA a Santa Rally (všechny indexy), `min_trades=10` pro Thanksgiving a Cyber Monday u NASDAQ-100 / S&P 500. ETF benchmarky pro srovnání: `SPY` (Thanksgiving med `+0.62%`, WR `69.2%`, `p=0.0679`; Cyber med `+0.28%`, `p=0.1833`; Santa med `+0.98%`, WR `73.1%`, `p=0.0279`) a `QQQ` (Thanksgiving med `+1.06%`, `p=0.0376`; Cyber med `+0.71%`, `p=0.0994`; Santa med `+0.87%`, `p=0.0825`).*

---

## 🏆 Nejsilnější a nejslabší tituly napříč okny (2000–2025)

### 1. Thanksgiving (Po Open → Black Friday Close)
- **Nejvyšší konzistence / Sharpe napříč trhem (`n=26`, s výjimkou `GOOGL n=22`, `KHC n=11`):**
  - `MNST`: medián `+2.24 %`, průměr `+2.47 %`, **win rate `84.6 %`** (`22/26`), Sharpe `0.529`, `p_wilcox=0.0013`
  - `GOOGL`: medián `+1.52 %`, průměr `+1.79 %`, **win rate `81.8 %`** (`18/22`), Sharpe `0.470`, `p_wilcox=0.0126`
  - `SHW`: medián `+1.40 %`, průměr `+1.64 %`, **win rate `80.8 %`** (`21/26`), Sharpe `0.641`, `p_wilcox=0.0013`
  - `ASML`: medián `+1.62 %`, průměr `+1.39 %`, **win rate `80.8 %`** (`21/26`), Sharpe `0.336`, `p_wilcox=0.0102`
  - `KMB`: medián `+1.05 %`, průměr `+1.05 %`, win rate `76.9 %`, **Sharpe `0.712`** (nejvyšší v S&P 500), `p_wilcox=0.0008`
  - `AMZN`: medián `+1.78 %`, průměr `+2.22 %`, win rate `76.9 %`, Sharpe `0.490`, `p_wilcox=0.0095` (DJIA `q=0.0571`)
  - `HD` / `NKE`: oba `76.9 %` win rate, medián `+1.38 %` resp. `+1.16 %` (DJIA `q=0.0571`)
- **Nejvyšší mediány v indexech:** DJIA `AAPL +2.27 %`; NASDAQ-100 `ENPH +3.62 %` (`n=14`), `PANW +2.80 %` (`n=14`), `AVGO +2.49 %` (`n=17`), `AMAT +2.31 %`; S&P 500 `SHOP +3.87 %` (`n=11`), `DE +2.67 %` (`n=26`).
- **Dlouhodobě nejslabší tituly (doporučení vyhnout se):** `INTU` (`-0.80 %`, průměr `-1.54 %`), `PYPL` (`-1.38 %`, `n=11`), `JD` (`-0.59 %`, `n=12`), `CMCSA` (`-0.53 %`), `CRM` (`-0.33 %`, `n=22`), `JNJ` (`-0.20 %`, `34.6 %` WR).

### 2. Cyber Monday (Po Open → Cyber Monday Close, `days_after=2`)
- **Statisticky významné po FDR (`q < 0.05`):**
  - `AMZN` (`n=26`): medián `+1.72 %`, průměr `+3.70 %`, win rate `80.8 %`, Sharpe `0.557`, `p=0.0003` (DJIA `q=0.0086`, NDX `q=0.0239`).
  - `MNST` (`n=26`): medián `+1.68 %`, průměr `+2.02 %`, win rate `80.8 %`, Sharpe `0.597`, `p=0.0012` (NDX `q=0.0488`).
- **Další silní kandidáti bez FDR průkaznosti:** `PANW` (`+3.43 %`, `85.7 %` WR, `n=14`), `AVGO` (`+2.06 %`, `70.6 %` WR, `sh=0.590`, `n=17`), `NUE` (`+2.19 %`, `sh=0.571`, `n=26`), `AMAT` (`+1.45 %`, `73.1 %` WR, `sh=0.546`), `TMO` (`+1.28 %`, `76.9 %` WR, `sh=0.505`), `AAPL` (`+1.91 %`, `sh=0.491`).
- **Nejslabší na Cyber Monday:** `JD` (`-2.06 %`), `FANG` (`-1.81 %`), `DVN` (`-1.77 %`), `CRM` (`-1.17 %`), `INTU` (`-1.04 %`, průměr `-1.80 %`).

### 3. Santa Claus Rally (DJIA 7 významných titulů, `n=26` kromě `V n=18`)
- `DIS`: medián `+2.32 %`, průměr `+2.36 %`, WR `73.1 %`, Sharpe `0.627`, `q = 0.0257`
- `JPM`: medián `+2.13 %`, průměr `+2.40 %`, WR `73.1 %`, Sharpe `0.648`, `q = 0.0257`
- `V`: medián `+1.28 %`, průměr `+1.35 %`, WR `77.8 %`, Sharpe `0.597`, `q = 0.0489`
- `CVX`: medián `+1.27 %`, průměr `+1.78 %`, WR `76.9 %`, Sharpe `0.453`, `q = 0.0489`
- `VZ`: medián `+1.19 %`, průměr `+1.75 %`, WR `61.5 %`, Sharpe `0.545`, `q = 0.0489`
- `MRK`: medián `+1.03 %`, průměr `+1.29 %`, WR `73.1 %`, Sharpe `0.445`, `q = 0.0489`
- `WMT`: medián `+0.85 %`, průměr `+1.33 %`, WR `76.9 %`, Sharpe `0.387`, `q = 0.0489`
- V S&P 500 měly nejvyšší Sharpe bez dosažení `q < 0.05` (velká penalizace 227 testů): `KMI` (`n=15`, `sh=0.802`, `86.7 %` WR, `+2.31 %`), `JPM` (`0.648`), `DIS` (`0.627`), `WMB` (`0.598`, `+3.20 %`), `V` (`0.597`).

---

## 📈 Samostatné vyhodnocení sezóny 2025 (Out-of-Sample Validace)

Sezóna 2025 proběhla po publikaci původní 25leté studie a slouží jako čistý **out-of-sample test**:

| Okno 2025 (Přesná data) | Index | Počet akcií | EW Průměr | EW Medián | Win Rate | Benchmark 2025 | Nejlepší tituly 2025 | Nejslabší tituly 2025 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Thanksgiving**<br>`2025-11-24 → 2025-11-28` | DJIA | 30 | **+3.20 %** | **+2.90 %** | **90.0 %** | `^DJI` +2.94 % / `SPY` +3.12 % | `INTC` +15.99 %, `DOW` +9.03 %, `GS` +6.09 % | `PG` -1.29 %, `VZ` -0.58 %, `KO` -0.05 % |
| **Thanksgiving**<br>`2025-11-24 → 2025-11-28` | NASDAQ-100 | 95 | **+3.41 %** | **+2.71 %** | **86.3 %** | `^NDX` +3.97 % / `QQQ` +4.03 % | `INTC` +15.99 %, `AVGO` +15.88 %, `MRVL` +13.90 % | `ZS` -9.86 %, `INTU` -4.70 %, `WDAY` -4.48 % |
| **Thanksgiving**<br>`2025-11-24 → 2025-11-28` | S&P 500 | 260 | **+2.61 %** | **+2.18 %** | **86.5 %** | `^GSPC` +3.20 % / `SPY` +3.12 % | `INTC` +15.99 %, `AVGO` +15.88 %, `MRVL` +13.90 % | `ZS` -9.86 %, `DE` -4.94 %, `INTU` -4.70 % |
| **Cyber Monday**<br>`2025-11-24 → 2025-12-01` | DJIA | 30 | +2.54 % | +2.29 % | 80.0 % | `^DJI` +2.02 % / `SPY` +2.65 % | `INTC` +14.41 %, `DOW` +8.98 %, `WMT` +5.86 % | `PG` -1.77 %, `VZ` -1.48 %, `MCD` -1.16 % |
| **Cyber Monday**<br>`2025-11-24 → 2025-12-01` | NASDAQ-100 | 95 | +3.12 % | +2.41 % | 82.1 % | `^NDX` +3.60 % / `QQQ` +3.68 % | `MRVL` +16.07 %, `INTC` +14.41 %, `AMAT` +14.31 % | `ZS` -12.80 %, `WDAY` -5.48 %, `INTU` -5.07 % |
| **Cyber Monday**<br>`2025-11-24 → 2025-12-01` | S&P 500 | 260 | +1.94 % | +1.44 % | 70.4 % | `^GSPC` +2.65 % / `SPY` +2.65 % | `MRVL` +16.07 %, `INTC` +14.41 %, `AMAT` +14.31 % | `ZS` -12.80 %, `WDAY` -5.48 %, `INTU` -5.07 % |
| **Santa Rally**<br>`2025-12-24 → 2026-01-05` | DJIA | 30 | +1.57 % | +0.58 % | 56.7 % | `^DJI` +1.14 % / `SPY` -0.03 % | `INTC` +11.94 %, `NKE` +9.60 %, `CVX` +8.96 % | `MCD` -3.48 %, `AMGN` -3.02 %, `IBM` -2.89 % |
| **Santa Rally**<br>`2025-12-24 → 2026-01-05` | NASDAQ-100 | 95 | +0.35 % | -0.25 % | 47.4 % | `^NDX` -0.71 % / `QQQ` -0.64 % | `ASML` +15.89 %, `MU` +12.33 %, `INTC` +11.94 % | `PLTR` -9.90 %, `TSLA` -7.54 %, `GILD` -5.89 % |
| **Santa Rally**<br>`2025-12-24 → 2026-01-05` | S&P 500 | 260 | +0.82 % | +0.49 % | 57.7 % | `^GSPC` -0.04 % / `SPY` -0.03 % | `SLB` +14.75 %, `HAL` +13.31 %, `MU` +12.33 % | `PLTR` -9.90 %, `TSLA` -7.54 %, `DOCU` -6.43 % |

### Validace historických výběrů v roce 2025
- **Konzervativní koš Thanksgiving (`MNST, AMZN, HD, NKE, VEEV, SHW, GOOGL, ROST`):** průměr **`+2.62 %`**, medián `+3.15 %`, win rate **`87.5 %`** (`7/8`; pouze `VEEV -1.88 %`).
- **Dynamický koš Thanksgiving (`AVGO +15.88%, AMAT +13.19%, ENPH +7.45%, SHOP +6.46%, PANW +2.54%, DE -4.94%`):** win rate **`83.3 %`** (`5/6`).
- **Signifikantní lídři Cyber Monday (`AMZN +5.09%`, `MNST +5.19%`):** průměr **`+5.14 %`**, win rate **`100 %`** (`2/2`), přičemž překonali široký trh i navzdory poklesu celkového mediánu v pondělí.
- **Signifikantní lídři Santa Rally DJIA (7/7 kladných, `100 %` win rate):** `CVX +8.96 %`, `JPM +2.39 %`, `MRK +1.96 %`, `WMT +1.63 %`, `DIS +1.00 %`, `VZ +0.75 %`, `V +0.12 %` (průměr **`+2.40 %`**, medián `+1.63 %`, výrazně nad `SPY -0.03 %`).
- **Dlouhodobí poražení opět zklamali:** `INTU` spadl `-4.70 %` na Thanksgiving a `-5.07 %` na Cyber Monday; `PG` klesl `-1.29 %` / `-1.77 %`.

---

## 📅 Shrnutí a obchodní plán pro Thanksgiving 2026 (příští týden)

**Den díkůvzdání 2026 připadá na čtvrtek 26. listopadu 2026 (NYSE uzavřena).** Všechna obchodní okna dle platného NYSE kalendáře:

| Strategie / Okno | Vstup (Open) | Výstup (Close) | Poznámka k hodinám NYSE (ET) | Historický profil (2000–2025) |
| :--- | :---: | :---: | :--- | :--- |
| **1. Thanksgiving Rally** (`days_before=3, days_after=1`) | **Po 23. 11. 2026** (09:30 ET) | **Pá 27. 11. 2026** (13:00 ET) | Čtvrtek 26. 11. zavřeno; Black Friday zkrácená seance do 13:00 ET | Široká tržní anomálie: `^NDX` +1.12 % (`p=0.0334`), EW portfolia `p ≤ 0.0279` |
| **2. Cyber Monday Rally** (`days_before=3, days_after=2`) | **Po 23. 11. 2026** (09:30 ET) | **Po 30. 11. 2026** (16:00 ET) | Plné uzavření na konci pondělní seance Cyber Monday | Selektivní držení pouze pro `AMZN` a `MNST` (`q < 0.05`); indexy ztrácejí momentum |
| **3. Santa Claus Rally** (`5 před + 2 po`) | **Čt 24. 12. 2026** (09:30 ET) | **Út 5. 1. 2027** (16:00 ET) | Štědrý den zkrácen do 13:00 ET; Nový rok 1. 1. 2027 (pátek) zavřeno | Nejsilnější v DJIA: 7 BH-významných akcií, EW WR `80.8 %` |

### Praktické shrnutí pro týden od 23. 11. 2026
1. **Široká expozice (Po 23. 11. Open → Pá 27. 11. 13:00 ET):** Historicky dává největší smysl **ukončit širokou indexovou expozici (`QQQ` / `SPY` / rovnovážný koš) v pátek na Black Friday Close** — průměrné i mediánové výnosy všech tří indexů byly v období 2000–2025 na Black Friday vyšší než po víkendu na Cyber Monday (`^NDX` +1.12 % vs. +0.47 %, `^DJI` +0.72 % vs. +0.25 %).
2. **Selektivní držení do Cyber Monday (Po 23. 11. → Po 30. 11. 16:00 ET):** Statisicky obhajitelné po BH korekci je držet přes víkend do Cyber Monday především **`AMZN`** (`80.8 %` WR, med `+1.72 %`) a **`MNST`** (`80.8 %` WR, med `+1.68 %`), případně zvážit širší technologicko-spotřebitelské lídry (`AVGO`, `AAPL`, `AMAT`, `NUE`) s nižší váhou.
3. **Kvalita a konzistence pro Thanksgiving koš:**
   - *Konzistence / nízké drawdowny:* `MNST` (WR 84.6 %), `GOOGL` (81.8 %), `SHW` (80.8 %, `sh=0.641`), `KMB` (`sh=0.712`), `ASML` (80.8 %), `AMZN` / `HD` / `NKE` (76.9 %).
   - *Vyšší beta / růstový potenciál:* `AMAT` (+2.31 %, `n=26`), `AAPL` (+2.27 %, `n=26`), `AVGO` (+2.49 %, `n=17`), `DE` (+2.67 %, `n=26` — pozor na vyšší rozptyl, v roce 2025 `-4.94 %`).
4. **Rizika a realistická omezení:**
   - Data obsahují **survivorship bias** (dnešní složení indexů promítnuté zpět do roku 2000; 9 tickerů v S&P 500 a 3 v NASDAQ-100 nemají kompletní historii či jsou delistovány).
   - Sezónní výnosy nejsou imunní vůči makroekonomickým šokům (např. listopad 2021 při variantě Omikron: `QQQ` / NASDAQ-100 EW `-3.79 %`, pouze `8.6 %` akcií v zisku).
   - Black Friday končí ve **13:00 ET** s nižší likviditou a potenciálně širším bid-ask spreadem — při realizaci výstupu používejte limitní příkazy.

---

## ⚠️ Metodologické poznámky a zřeknutí se odpovědnosti

- **Tento dokument slouží výhradně k výzkumným a vzdělávacím účelům; nepředstavuje investiční doporučení.**
- Výpočty zohledňují zkrácené seance a svátky NYSE včetně Rule 7.2 (`sunday_to_monday`) a mimořádných uzavírek (`NYSE_SPECIAL_CLOSURES`), jednostranný Wilcoxonův test (medián > 0), t-test, Benjamini-Hochbergovu FDR korekci ($q < 0.05$) a 10 000 bootstrap vzorků pro intervaly spolehlivosti.
- Kompletní technické reporty naleznete v [`STATISTICAL_RESULTS_SUMMARY.md`](STATISTICAL_RESULTS_SUMMARY.md), [`EXECUTIVE_SUMMARY.md`](EXECUTIVE_SUMMARY.md) a podadresářích `_thanks/`, `_cyberm/`, `_santa/`.
