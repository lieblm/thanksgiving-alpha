# Exekutivní souhrn: Sezónní analýza amerických akcií kolem Dne díkůvzdání a Cyber Monday (2000–2026) & Santa Claus Rally (2000–2025)

**Období analýzy:** 27 let (**2000–2026**) pro Thanksgiving a Cyber Monday; 26 let (**2000–2025**) pro Santa Claus Rally  
**Datum aktualizace:** 2. prosince 2026  
**Analyzovaná univerza:** 297 unikátních definovaných akcií napříč indexy DJIA (30), NASDAQ-100 (98) a S&P 500 (269; 264 unikátních hodnocených v Thanksgiving/Cyber Monday)  
**Celkový objem dat:** 9 116 (Thanksgiving / Cyber Monday) a 8 742 (Santa Rally) pozorování akcie-rok

---

## 🎯 Hlavní závěry po započtení sezóny 2026

Doplnění čerstvě uzavřené sezóny **2026** (`2026-11-23 → 2026-11-30`) posunulo několik klíčových blue chips v indexu DJIA pod přísnou hranici Benjamini-Hochbergovy FDR korekce ($q < 0.05$) a současně potvrdilo statistickou významnost u všech tří rovnovážně vážených (EW) portfolií i pro okno Cyber Monday:

1. **Thanksgiving Rally (`days_before=3, days_after=1`, Po Open → Black Friday Close 13:00 ET, 2000–2026):**
   - **Průlom v DJIA — 6 individuálně významných titulů (`20.7 %`):** Silné zisky v roce 2026 u **`NKE`** (`+11.84 %`), **`UNH`** (`+9.03 %`), **`HD`** (`+5.74 %`), **`WMT`** (`+5.12 %`), **`MCD`** (`+3.99 %`) a **`AAPL`** (`+3.07 %`) posunuly všech šest akcií pod $q < 0.05$ (`AAPL, HD, NKE, MCD, WMT` mají $q = 0.0406$; `UNH` má $q = 0.0451$).
   - **Ještě silnější portfoliová významnost:** Kladný 27letý medián má **89.7 %** akcií v DJIA (`26/29`), **87.7 %** v NASDAQ-100 (`71/81`) a **91.4 %** v S&P 500 (`223/244`). Všechna tři EW portfolia drží úspěšnost **74.1 %** (`20 z 27` let) se silnějšími p-hodnotami: DJIA (**`p = 0.0065`**), NASDAQ-100 (**`p = 0.0205`**), S&P 500 (**`p = 0.0181`**).
   - **Silná rovnovážná alfa:** EW koše statisticky významně porážejí kapitalizačně/cenově vážené benchmarky `^DJI` (**`p = 0.0093`**, v `70.4 %` let) a `^GSPC` (**`p = 0.0140`**, v `70.4 %` let).

2. **Cyber Monday (`days_before=3, days_after=2`, Po Open → Cyber Monday Close 16:00 ET, 2000–2026):**
   - **Všechna 3 EW portfolia nyní významná (`p < 0.05`):** Mimořádně silný pondělní závěr v roce 2026 (`DJIA +3.44 %`, `S&P 500 +2.62 %`, `NDX +1.86 %`) dostal pod hladinu `p < 0.05` všechna tři EW portfolia (`p = 0.0346` DJIA, `p = 0.0170` NDX, `p = 0.0477` S&P 500), ačkoliv mediánové výnosy širokých indexů stále dosahují zhruba poloviny pátečních hodnot (`^DJI` +0.80 % → +0.26 %, `^NDX` +1.11 % → +0.60 %, `^GSPC` +0.76 % → +0.43 %).
   - **`AMZN` jediným FDR-signifikantním lídrem ($q < 0.05$):** I přes mírný pokles `-0.58 %` v roce 2026 si **`AMZN`** drží statistickou průkaznost v **DJIA ($q = 0.0133$)** i v **NASDAQ-100 ($q = 0.0373$)** (medián `+1.65 %`, průměr `+3.54 %`, win rate `77.8 %`, Wilcoxon `p = 0.0005`). `MNST` po ztrátě `-3.31 %` v roce 2026 klesl mimo FDR hranici ($q = 0.1512$ v NDX).

3. **Rok 2026 v praxi — rotace do hodnoty a šíře trhu (`2026-11-23 → 2026-11-30`):**
   - Na rozdíl od roku 2025 (taženého polovodiči) přinesl rok 2026 drtivou převahu DJIA a širokého rovnovážného koše nad váženým technologickým indexem: **DJIA EW vyskočil `+3.71 %`** (`86.7 %` WR, 2. nejlepší rok od r. 2000) a **S&P 500 EW `+2.78 %`** (`84.2 %` WR), zatímco **`^NDX` (`-0.61 %`) a `QQQ` (`-0.76 %`)** do Černého pátku ztrácely kvůli propadům čipů (`NVDA -9.91 %`, `LRCX -11.27 %`, `AMD -10.98 %`, `ADI -10.34 %`). Do pondělního Cyber Monday pak technologie část ztrát smazaly a DJIA zaznamenal **historicky #1 nejlepší Cyber Monday od r. 2000 (`+3.44 %`, `90.0 %` WR)**.

4. **Nadcházející Santa Claus Rally (`2026-12-24 → 2027-01-05`, základna 2000–2025):**
   - **7 z 29 akcií DJIA (`24.1 %`)** drží BH významnost ($q < 0.05$): `DIS` ($q=0.0257$), `JPM` ($q=0.0257$), `V`, `CVX`, `VZ`, `MRK`, `WMT` ($q=0.0489$), při úspěšnosti EW portfolia DJIA **`80.8 %`** (`p = 0.0088`).

---

## 📊 Souhrnné výsledky všech 3 oken

| Okno & Index | Hodnocené / Vesmír | Kladný medián (%) | EW Portfolio Med / Průměr | EW Win Rate | EW Wilcoxon `p` | BH Signifikantní ($q < 0.05$) | Benchmark Medián (`p`) | EW Alfa beat rate (`p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Thanksgiving — DJIA (27 let)** | 29 / 30 | 26 (89.7 %) | **+0.80 %** / +0.97 % | **74.1 %** | **0.0065** | **6** (`AAPL,HD,NKE,MCD,WMT,UNH`) | `^DJI` +0.80 % (`0.0613`) | **70.4 %** (**`0.0093`**) |
| **Thanksgiving — NASDAQ-100 (27 let)** | 81 / 98 | 71 (87.7 %) | **+1.29 %** / +1.04 % | **74.1 %** | **0.0205** | 0 (`MNST,AAPL,ROST` `0.0973`) | `^NDX` +1.11 % (**`0.0366`**) | 63.0 % (`0.0502`) |
| **Thanksgiving — S&P 500 (27 let)** | 244 / 269 | 223 (91.4 %) | **+0.76 %** / +1.06 % | **74.1 %** | **0.0181** | 0 (`KMB,SHW` `0.0845`) | `^GSPC` +0.76 % (`0.0555`) | **70.4 %** (**`0.0140`**) |
| **Cyber Monday — DJIA (27 let)** | 29 / 30 | 21 (72.4 %) | **+0.60 %** / +0.57 % | 63.0 % | **0.0346** | **1 (`AMZN`)** | `^DJI` +0.26 % (`0.2423`) | **66.7 %** (**`0.0038`**) |
| **Cyber Monday — NASDAQ-100 (27 let)** | 81 / 98 | 62 (76.5 %) | **+0.71 %** / +0.76 % | 70.4 % | **0.0170** | **1 (`AMZN`)** | `^NDX` +0.60 % (`0.1054`) | 51.9 % (`0.1450`) |
| **Cyber Monday — S&P 500 (27 let)** | 244 / 269 | 171 (70.1 %) | **+0.65 %** / +0.48 % | 63.0 % | **0.0477** | 0 (`AMZN` `0.1122`) | `^GSPC` +0.43 % (`0.1868`) | 63.0 % (`0.0741`) |
| **Santa Rally — DJIA (26 let)** | 29 / 30 | 23 (79.3 %) | **+0.90 %** / +1.10 % | **80.8 %** | **0.0088** | **7 (`DIS,JPM,V,CVX,VZ,MRK,WMT`)** | `^DJI` +0.97 % (**`0.0179`**) | **73.1 %** (**`0.0006`**) |
| **Santa Rally — NASDAQ-100 (26 let)** | 72 / 98 | 50 (69.4 %) | +0.79 % / +1.09 % | 73.1 % | 0.0553 | 0 | `^NDX` +0.76 % (`0.1135`) | 53.8 % (`0.3264`) |
| **Santa Rally — S&P 500 (26 let)** | 227 / 269 | 169 (74.4 %) | **+0.87 %** / +0.93 % | **80.8 %** | **0.0167** | 0 | `^GSPC` +0.94 % (**`0.0355`**) | 61.5 % (`0.1638`) |

*ETF benchmarky (`2000–2026`): `SPY` (Thanksgiving med `+0.59 %`, WR `70.4 %`, `p=0.0583`; Cyber med `+0.32 %`, `p=0.1396`) a `QQQ` (Thanksgiving med `+1.01 %`, **`p=0.0407`**; Cyber med `+0.63 %`, `p=0.0888`).*

---

## 🏆 Nejsilnější a nejslabší tituly (2000–2026)

- **6 BH-signifikantních titulů DJIA na Thanksgiving ($q < 0.05$, `n=27`):** `AAPL` (`+2.54 %`, WR `70.4 %`, `q=0.0406`), `HD` (`+1.50 %`, WR `77.8 %`, `q=0.0406`), `UNH` (`+1.40 %`, WR `74.1 %`, `q=0.0451`), `NKE` (`+1.18 %`, WR `77.8 %`, `q=0.0406`), `MCD` (`+0.92 %`, WR `74.1 %`, Sharpe `0.490`, `q=0.0406`), `WMT` (`+0.84 %`, WR `66.7 %`, `q=0.0406`).
- **Konzistence a Sharpe lídři (NDX / S&P 500):** `MNST` (`81.5 %` WR, `+2.02 %`), `SHW` (`81.5 %` WR, Sharpe `0.682`), `GOOGL` (`78.3 %` WR, `n=23`), `ROST` (`77.8 %` WR), `ASML` (`77.8 %` WR), `KMB` (`77.8 %` WR, Sharpe **`0.751`**), `LMT` (`74.1 %` WR, Sharpe `0.560`), `DE` (`+3.08 %`, Sharpe `0.511`), `NUE` (`+2.17 %`, Sharpe `0.518`), `SHOP` (`+4.26 %`, `n=12`), `ENPH` (`+3.61 %`, `n=15`).
- **Cyber Monday ($q < 0.05$):** **`AMZN`** (`+1.65 %` med, `+3.54 %` průměr, `77.8 %` WR, DJIA `q=0.0133`, NDX `q=0.0373`). Největší ne-FDR síla: `PANW` (`+3.92 %`, `86.7 %` WR), `DE` (`+2.44 %`), `NUE` (`+2.30 %`, Sharpe `0.606`), `AVGO` (`+1.93 %`, `72.2 %` WR, Sharpe `0.589`).
- **Dlouhodobý propadák:** `INTU` (`-0.76 %` Thanksgiving, `-1.18 %` Cyber Monday).

---

## 📈 Samostatné vyhodnocení sezóny 2026

| Okno 2026 | Index | Pozorováno | EW Průměr | EW Medián | Win Rate | Benchmark 2026 | Nejlepší tituly 2026 | Nejslabší tituly 2026 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **Thanksgiving**<br>`2026-11-23 → 2026-11-27` | DJIA | 30 | **+3.71 %** | **+3.41 %** | **86.7 %** | `^DJI` +3.12 % / `SPY` +0.55 % | `NKE` +11.84 %, `UNH` +9.03 %, `CRM` +8.13 % | `INTC` -2.83 %, `MSFT` -2.61 %, `AMZN` -2.36 % |
| **Thanksgiving**<br>`2026-11-23 → 2026-11-27` | NASDAQ-100 | 96 | **+1.81 %** | **+2.69 %** | 66.7 % | `^NDX` -0.61 % / `QQQ` -0.76 % | `CHTR` +20.66 %, `CSGP` +19.10 %, `MRNA` +11.37 % | `LRCX` -11.27 %, `AMD` -10.98 %, `ADI` -10.34 % |
| **Thanksgiving**<br>`2026-11-23 → 2026-11-27` | S&P 500 | 260 | **+2.78 %** | **+3.15 %** | **84.2 %** | `^GSPC` +0.97 % / `SPY` +0.55 % | `CHTR` +20.66 %, `NKE` +11.84 %, `TTWO` +9.78 % | `LRCX` -11.27 %, `AMD` -10.98 %, `ADI` -10.34 % |
| **Cyber Monday**<br>`2026-11-23 → 2026-11-30` | DJIA | 30 | **+3.44 %** | **+3.03 %** | **90.0 %** | `^DJI` +3.22 % / `SPY` +1.19 % | `UNH` +10.19 %, `DIS` +8.91 %, `NKE` +8.69 % | `MSFT` -3.73 %, `AMZN` -0.58 %, `GS` -0.06 % |
| **Cyber Monday**<br>`2026-11-23 → 2026-11-30` | NASDAQ-100 | 96 | +1.86 % | +2.07 % | 71.9 % | `^NDX` +0.66 % / `QQQ` +0.33 % | `MRNA` +18.75 %, `CHTR` +17.81 %, `CSGP` +13.71 % | `ANSS` -18.31 %, `AMD` -10.30 %, `SMCI` -9.48 % |
| **Cyber Monday**<br>`2026-11-23 → 2026-11-30` | S&P 500 | 260 | **+2.62 %** | **+2.55 %** | **85.4 %** | `^GSPC` +1.62 % / `SPY` +1.19 % | `CHTR` +17.81 %, `TTWO` +13.30 %, `PANW` +11.65 % | `AMD` -10.30 %, `ADI` -9.08 %, `LRCX` -8.79 % |

- **Validace konzistentních titulů v roce 2026:** Všech **6 nově BH-signifikantních titulů DJIA** rostlo (`NKE +11.84 %`, `UNH +9.03 %`, `HD +5.74 %`, `WMT +5.12 %`, `MCD +3.99 %`, `AAPL +3.07 %`), stejně jako **`SHW` (`+5.23 %`)**, **`DE` (`+5.20 %`)**, **`SHOP` (`+4.64 %`)**, **`NUE` (`+4.22 %`)**, **`ROST` (`+3.16 %`)**, **`KMB` (`+2.89 %`)** a **`PANW` (`+11.65 %` do Cyber Monday)**. Naopak zaostaly **`AMZN` (`-2.36 %` / `-0.58 %`)**, **`MNST` (`-2.81 %` / `-3.31 %`)**, **`INTU` (`-0.76 %` / `-1.27 %`)** a loňští čipoví vítězové (`AMAT -8.49 %`, `NVDA -9.91 %`).

---

## 📅 Další kalendářní okna (Santa Rally 2026 & Thanksgiving 2027)

| Strategie / Okno | Vstup (Open) | Výstup (Close) | Poznámka k hodinám NYSE (ET) |
| :--- | :---: | :---: | :--- |
| **Santa Claus Rally 2026–2027** (`5 před + 2 po`) | **Čt 24. 12. 2026** (09:30 ET) | **Út 5. 1. 2027** (16:00 ET) | 24. 12. zkráceno do 13:00 ET; 1. 1. 2027 zavřeno |
| **Thanksgiving Rally 2027** (`before=3, after=1`) | **Po 22. 11. 2027** (09:30 ET) | **Pá 26. 11. 2027** (13:00 ET) | Čt 25. 11. zavřeno; Black Friday do 13:00 ET |
| **Cyber Monday 2027** (`before=3, after=2`) | **Po 22. 11. 2027** (09:30 ET) | **Po 29. 11. 2027** (16:00 ET) | Plná pondělní seance Cyber Monday |

*Pouze pro výzkumné a vzdělávací účely; nejde o investiční doporučení.*
