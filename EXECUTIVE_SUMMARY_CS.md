# Shrnutí analýzy: Sezónnost amerických akcií kolem Thanksgiving a Cyber Monday (2000-2026) a Santa Claus Rally (2000-2025)

**Období:** 27 let (2000-2026) pro Thanksgiving a Cyber Monday; 26 let (2000-2025) pro Santa Claus Rally  
**Aktualizováno:** 2. prosince 2026  
**Univerza:** 297 unikátních tickerů napříč DJIA (30), NASDAQ-100 (98) a S&P 500 (269; z toho 264 unikátních hodnocených v oknech Thanksgiving/Cyber Monday)  
**Objem dat:** 9 116 pozorování akcie-rok (Thanksgiving / Cyber Monday) a 8 742 pozorování (Santa Rally)

---

## Hlavní závěry (2000-2026)

Po započtení výsledků z listopadu 2026 vychází sezónní efekt kolem Dne díkůvzdání statisticky průkazně hlavně na úrovni rovnovážně vážených (EW) portfolií. U jednotlivých akcií projde přísnou Benjamini-Hochbergovou korekcí na mnohonásobné testování (FDR, $q < 0.05$) jen menší část titulů z indexu DJIA.

- **Thanksgiving (`days_before=3, days_after=1`, pondělí Open -> Black Friday Close 13:00 ET):** po silném listopadu 2026 nově splňuje hranici $q < 0.05$ šest akcií z DJIA (`AAPL`, `HD`, `NKE`, `MCD`, `WMT` s $q = 0.0406$ a `UNH` s $q = 0.0451$). Kladný 27letý medián má 89.7 % titulů v DJIA (26/29), 87.7 % v NASDAQ-100 (71/81) a 91.4 % v S&P 500 (223/244). Všechna tři EW portfolia dosahují úspěšnosti 74.1 % (20 z 27 let) a jsou statisticky významná (DJIA `p = 0.0065`, NASDAQ-100 `p = 0.0205`, S&P 500 `p = 0.0181`). Zároveň EW koše překonávají benchmarky `^DJI` (`p = 0.0093`) i `^GSPC` (`p = 0.0140`) v 70.4 % let.
- **Cyber Monday (`days_before=3, days_after=2`, pondělí Open -> Cyber Monday Close 16:00 ET):** díky výrazně kladnému pondělnímu závěru v roce 2026 (DJIA EW +3.44 %, S&P 500 EW +2.62 %, NASDAQ-100 EW +1.86 %) se pod hladinu `p < 0.05` dostala všechna tři EW portfolia (`p = 0.0346` DJIA, `p = 0.0170` NDX, `p = 0.0477` S&P 500). Mediánové výnosy vážených indexů však proti pátku nadále klesají zhruba na polovinu (`^DJI` +0.80 % -> +0.26 %, `^NDX` +1.11 % -> +0.60 %, `^GSPC` +0.76 % -> +0.43 %). Jedinou jednotlivou akcií pod hranicí $q < 0.05$ zůstává `AMZN` - v DJIA ($q = 0.0133$) i NASDAQ-100 ($q = 0.0373$), s mediánem +1.65 %, průměrem +3.54 %, win rate 77.8 % a Wilcoxon `p = 0.0005`. Titul `MNST` po ztrátě -3.31 % v roce 2026 klesl mimo FDR ($q = 0.1512$ v NDX).
- **Rotace v roce 2026 (`2026-11-23 -> 2026-11-30`):** na rozdíl od roku 2025, který táhly polovodiče, v roce 2026 výrazně lépe fungovaly DJIA a rovnovážně vážený S&P 500 než vážený technologický index. DJIA EW posílil o +3.71 % (86.7 % úspěšnost, druhý nejlepší výsledek od roku 2000) a S&P 500 EW o +2.78 % (84.2 % úspěšnost). Naproti tomu `^NDX` (-0.61 %) a `QQQ` (-0.76 %) do Černého pátku ztrácely kvůli poklesům čipových titulů (`NVDA -9.91 %`, `LRCX -11.27 %`, `AMD -10.98 %`, `ADI -10.34 %`). Do pondělního Cyber Monday technologie část ztrát umazaly a DJIA zaznamenal nejlepší Cyber Monday za 27 let (+3.44 %, 90.0 % úspěšnost).
- **Santa Claus Rally (`2026-12-24 -> 2027-01-05`, základna 2000-2025):** z 29 hodnocených akcií DJIA drží sedm titulů (24.1 %) BH významnost pod $q < 0.05$ - konkrétně `DIS` ($q = 0.0257$), `JPM` ($q = 0.0257$), `V`, `CVX`, `VZ`, `MRK` a `WMT` ($q = 0.0489$). EW portfolio DJIA v tomto okně vyhrává v 80.8 % let (`p = 0.0088`).

---

## Souhrnné výsledky všech 3 oken

| Okno a index | Hodnocené / vesmír | Kladný medián (%) | EW portfolio med / průměr | EW win rate | EW Wilcoxon `p` | BH signifikantní ($q < 0.05$) | Benchmark medián (`p`) | EW alfa beat rate (`p`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Thanksgiving - DJIA (27 let)** | 29 / 30 | 26 (89.7 %) | **+0.80 %** / +0.97 % | **74.1 %** | **0.0065** | **6** (`AAPL,HD,NKE,MCD,WMT,UNH`) | `^DJI` +0.80 % (`0.0613`) | **70.4 %** (`0.0093`) |
| **Thanksgiving - NASDAQ-100 (27 let)** | 81 / 98 | 71 (87.7 %) | **+1.29 %** / +1.04 % | **74.1 %** | **0.0205** | 0 (`MNST,AAPL,ROST` `0.0973`) | `^NDX` +1.11 % (`0.0366`) | 63.0 % (`0.0502`) |
| **Thanksgiving - S&P 500 (27 let)** | 244 / 269 | 223 (91.4 %) | **+0.76 %** / +1.06 % | **74.1 %** | **0.0181** | 0 (`KMB,SHW` `0.0845`) | `^GSPC` +0.76 % (`0.0555`) | **70.4 %** (`0.0140`) |
| **Cyber Monday - DJIA (27 let)** | 29 / 30 | 21 (72.4 %) | **+0.60 %** / +0.57 % | 63.0 % | **0.0346** | **1 (`AMZN`)** | `^DJI` +0.26 % (`0.2423`) | **66.7 %** (`0.0038`) |
| **Cyber Monday - NASDAQ-100 (27 let)** | 81 / 98 | 62 (76.5 %) | **+0.71 %** / +0.76 % | 70.4 % | **0.0170** | **1 (`AMZN`)** | `^NDX` +0.60 % (`0.1054`) | 51.9 % (`0.1450`) |
| **Cyber Monday - S&P 500 (27 let)** | 244 / 269 | 171 (70.1 %) | **+0.65 %** / +0.48 % | 63.0 % | **0.0477** | 0 (`AMZN` `0.1122`) | `^GSPC` +0.43 % (`0.1868`) | 63.0 % (`0.0741`) |
| **Santa Rally - DJIA (26 let)** | 29 / 30 | 23 (79.3 %) | **+0.90 %** / +1.10 % | **80.8 %** | **0.0088** | **7 (`DIS,JPM,V,CVX,VZ,MRK,WMT`)** | `^DJI` +0.97 % (`0.0179`) | **73.1 %** (`0.0006`) |
| **Santa Rally - NASDAQ-100 (26 let)** | 72 / 98 | 50 (69.4 %) | +0.79 % / +1.09 % | 73.1 % | 0.0553 | 0 | `^NDX` +0.76 % (`0.1135`) | 53.8 % (`0.3264`) |
| **Santa Rally - S&P 500 (26 let)** | 227 / 269 | 169 (74.4 %) | **+0.87 %** / +0.93 % | **80.8 %** | **0.0167** | 0 | `^GSPC` +0.94 % (`0.0355`) | 61.5 % (`0.1638`) |

*ETF benchmarky (2000-2026): `SPY` (Thanksgiving med +0.59 %, WR 70.4 %, `p=0.0583`; Cyber med +0.32 %, `p=0.1396`) a `QQQ` (Thanksgiving med +1.01 %, `p=0.0407`; Cyber med +0.63 %, `p=0.0888`).*

---

## Nejsilnější a nejslabší tituly (2000-2026)

- **Šest BH signifikantních titulů DJIA na Thanksgiving ($q < 0.05$, `n=27`):** `AAPL` (+2.54 %, WR 70.4 %, `q=0.0406`), `HD` (+1.50 %, WR 77.8 %, `q=0.0406`), `UNH` (+1.40 %, WR 74.1 %, `q=0.0451`), `NKE` (+1.18 %, WR 77.8 %, `q=0.0406`), `MCD` (+0.92 %, WR 74.1 %, Sharpe 0.490, `q=0.0406`), `WMT` (+0.84 %, WR 66.7 %, `q=0.0406`).
- **Konzistence a Sharpe v NDX / S&P 500:** `MNST` (81.5 % WR, +2.02 %), `SHW` (81.5 % WR, Sharpe 0.682), `GOOGL` (78.3 % WR, `n=23`), `ROST` (77.8 % WR), `ASML` (77.8 % WR), `KMB` (77.8 % WR, Sharpe 0.751), `LMT` (74.1 % WR, Sharpe 0.560), `DE` (+3.08 %, Sharpe 0.511), `NUE` (+2.17 %, Sharpe 0.518), `SHOP` (+4.26 %, `n=12`), `ENPH` (+3.61 %, `n=15`).
- **Cyber Monday ($q < 0.05$):** `AMZN` (+1.65 % med, +3.54 % průměr, 77.8 % WR, DJIA `q=0.0133`, NDX `q=0.0373`). Další silné tituly bez splnění FDR korekce: `PANW` (+3.92 %, 86.7 % WR), `DE` (+2.44 %), `NUE` (+2.30 %, Sharpe 0.606), `AVGO` (+1.93 %, 72.2 % WR, Sharpe 0.589).
- **Dlouhodobý propadák:** `INTU` (-0.76 % Thanksgiving, -1.18 % Cyber Monday).

---

## Samostatné vyhodnocení sezóny 2026

| Okno 2026 | Index | Pozorováno | EW průměr | EW medián | Win rate | Benchmark 2026 | Nejlepší tituly 2026 | Nejslabší tituly 2026 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **Thanksgiving**<br>`2026-11-23 -> 2026-11-27` | DJIA | 30 | **+3.71 %** | **+3.41 %** | **86.7 %** | `^DJI` +3.12 % / `SPY` +0.55 % | `NKE` +11.84 %, `UNH` +9.03 %, `CRM` +8.13 % | `INTC` -2.83 %, `MSFT` -2.61 %, `AMZN` -2.36 % |
| **Thanksgiving**<br>`2026-11-23 -> 2026-11-27` | NASDAQ-100 | 96 | **+1.81 %** | **+2.69 %** | 66.7 % | `^NDX` -0.61 % / `QQQ` -0.76 % | `CHTR` +20.66 %, `CSGP` +19.10 %, `MRNA` +11.37 % | `LRCX` -11.27 %, `AMD` -10.98 %, `ADI` -10.34 % |
| **Thanksgiving**<br>`2026-11-23 -> 2026-11-27` | S&P 500 | 260 | **+2.78 %** | **+3.15 %** | **84.2 %** | `^GSPC` +0.97 % / `SPY` +0.55 % | `CHTR` +20.66 %, `NKE` +11.84 %, `TTWO` +9.78 % | `LRCX` -11.27 %, `AMD` -10.98 %, `ADI` -10.34 % |
| **Cyber Monday**<br>`2026-11-23 -> 2026-11-30` | DJIA | 30 | **+3.44 %** | **+3.03 %** | **90.0 %** | `^DJI` +3.22 % / `SPY` +1.19 % | `UNH` +10.19 %, `DIS` +8.91 %, `NKE` +8.69 % | `MSFT` -3.73 %, `AMZN` -0.58 %, `GS` -0.06 % |
| **Cyber Monday**<br>`2026-11-23 -> 2026-11-30` | NASDAQ-100 | 96 | +1.86 % | +2.07 % | 71.9 % | `^NDX` +0.66 % / `QQQ` +0.33 % | `MRNA` +18.75 %, `CHTR` +17.81 %, `CSGP` +13.71 % | `ANSS` -18.31 %, `AMD` -10.30 %, `SMCI` -9.48 % |
| **Cyber Monday**<br>`2026-11-23 -> 2026-11-30` | S&P 500 | 260 | **+2.62 %** | **+2.55 %** | **85.4 %** | `^GSPC` +1.62 % / `SPY` +1.19 % | `CHTR` +17.81 %, `TTWO` +13.30 %, `PANW` +11.65 % | `AMD` -10.30 %, `ADI` -9.08 %, `LRCX` -8.79 % |

Chování sledovaných titulů v roce 2026: všech šest nově BH signifikantních titulů DJIA rostlo (`NKE +11.84 %`, `UNH +9.03 %`, `HD +5.74 %`, `WMT +5.12 %`, `MCD +3.99 %`, `AAPL +3.07 %`), stejně jako `SHW` (+5.23 %), `DE` (+5.20 %), `SHOP` (+4.64 %), `NUE` (+4.22 %), `ROST` (+3.16 %), `KMB` (+2.89 %) a `PANW` (+11.65 % do Cyber Monday). Naopak zaostaly `AMZN` (-2.36 % / -0.58 %), `MNST` (-2.81 % / -3.31 %), `INTU` (-0.76 % / -1.27 %) a předchozí čipoví vítězové (`AMAT -8.49 %`, `NVDA -9.91 %`).

---

## Další kalendářní okna (Santa Rally 2026 a Thanksgiving 2027)

| Strategie / okno | Vstup (Open) | Výstup (Close) | Poznámka k hodinám NYSE (ET) |
| :--- | :---: | :---: | :--- |
| **Santa Claus Rally 2026-2027** (`5 před + 2 po`) | **Čt 24. 12. 2026** (09:30 ET) | **Út 5. 1. 2027** (16:00 ET) | 24. 12. zkráceno do 13:00 ET; 1. 1. 2027 zavřeno |
| **Thanksgiving Rally 2027** (`before=3, after=1`) | **Po 22. 11. 2027** (09:30 ET) | **Pá 26. 11. 2027** (13:00 ET) | Čt 25. 11. zavřeno; Black Friday do 13:00 ET |
| **Cyber Monday 2027** (`before=3, after=2`) | **Po 22. 11. 2027** (09:30 ET) | **Po 29. 11. 2027** (16:00 ET) | Plná pondělní seance Cyber Monday |

## Limity dat

Analýza pracuje se současným složením indexů promítnutým zpětně do roku 2000, takže výsledky jsou zatížené survivorship biasem. Sezónní tendence také nejsou odolné vůči makroekonomickým šokům - příkladem je listopad 2021 při variantě omikron, kdy NASDAQ-100 EW ztratil -3.79 %. Na Black Friday navíc burza zavírá už ve 13:00 ET při nižší likviditě. Text shrnuje empirická data pro výzkumné účely a nejde o investiční doporučení.
