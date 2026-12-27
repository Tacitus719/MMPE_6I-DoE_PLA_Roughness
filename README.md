
# DoE – Drsnosť povrchu pri FDM 3D tlači PLA+

Semestrálna práca z predmetu **MMPVE 2026**.

V práci sme skúmali, ako nastavenie parametrov FDM 3D tlače materiálu PLA+ ovplyvňuje drsnosť vytlačeného povrchu.

Na vyhodnotenie sme použili **faktoriálny plán 2³ s meraniami v centrálnom bode**, regresnú analýzu a štatistické testy.

Výpočty sme spracovali v **LibreOffice Calc** a nezávisle overili v **Pythone**.

Práca obsahuje všetkých **21 bodov zadania**, rozdelených do ôsmich etáp.

---

## 1. Cieľ práce a použité údaje

Cieľom bolo zistiť, ktoré parametre tlače najviac ovplyvňujú drsnosť povrchu a aké nastavenie by mohlo viesť k jej zníženiu.

Sledovali sme tri faktory:

| Faktor | Parameter | Jednotka | Dolná úroveň (−1) | Stred (0) | Horná úroveň (+1) |
|---|---|---|---:|---:|---:|
| A (t₁) | Výška vrstvy | mm | 0,1 | 0,2 | 0,3 |
| B (t₂) | Hustota výplne | % | 20 | 50 | 80 |
| C (t₃) | Rýchlosť tlače | mm/s | 30 | 50 | 70 |

Sledovanou odozvou bola **drsnosť povrchu Ra [µm]**.

Údaje sme získali z publikovaného datasetu FDM 3D tlače, z ktorého sme vybrali pozorovania materiálu PLA+ pri type tlačiarne označenom ako `closed`.

### Rozdelenie údajov

| Skupina | Počet pozorovaní | Použitie |
|---|---:|---|
| Faktoriálne body | 64 | Výpočet regresného modelu |
| Centrálne body | 7 | Test krivosti a Lack of Fit |
| Odložené kontrolné údaje | 142 | Overenie predikcií |
| **Spolu** | **213** | |

Kontrolné údaje pochádzajú z rovnakého publikovaného datasetu, ale neboli použité pri výpočte regresných koeficientov.

### Zdroj údajov

Aktepe, E., Ergün, U. (2026): *FDM 3D Printing Dataset: Printer Type, Materials, Process Parameters, and Tensile, Hardness and Roughness Test Results*. Mendeley Data, verzia 2.

DOI: https://doi.org/10.17632/zd6td6svd6.2

---

## 2. Spracovanie semestrálnej práce

Prácu sme rozdelili do ôsmich etáp.

| Etapa | Body zadania | Obsah | Dokumentácia | Stav |
|---|---|---|---|---|
| 1 | Bod 1 | Údaje, kódovanie, CPLOT | [Etapa 1](01_Data_Kodovanie_CPLOT.md) | Hotovo |
| 2 | Body 2–5 | MNŠ, redukcia modelu, regresné rovnice | [Etapa 2](02_MNS_Redukcia_Rovnice.md) | Hotovo |
| 3 | Body 6–8 | R², upravené R², PRESS, predikčné R² | [Etapa 3](03_Kvalita_Modelu_R2_PRESS.md) | Hotovo |
| 4 | Body 9–11 | ANOVA, F-test, Lack of Fit, krivosť | [Etapa 4](04_ANOVA_LackOfFit_Krivost.md) | Hotovo |
| 5 | Body 12–15 | Rezíduá a testy hypotéz | [Etapa 5](05_Rezidua_a_Testy_Hypotez.md) | Hotovo |
| 6 | Body 16–17 | Hlavné efekty a interakcie | [Etapa 6](06_Hlavne_Efekty_a_Interakcie.md) | Hotovo |
| 7 | Body 18–20 | Predikcia, validácia a optimalizácia | [Etapa 7](07_Predikcia_Validacia_Optimalizacia.md) | Hotovo |
| 8 | Bod 21 | Porovnanie Calcu a Pythonu | [Etapa 8](08_Porovnanie_Softverov.md) | Hotovo |

Podrobný zoznam jednotlivých bodov sa nachádza v dokumente [00_PREHLAD_ETAP.md](00_PREHLAD_ETAP.md).

---

## 3. Hlavné výsledky

### Regresný model

Po vyhodnotení štatistickej významnosti členov sme zostavili redukovaný regresný model.

**Model v kódovaných jednotkách:**

$$
\hat R_a=4{,}776646+2{,}218177t_1+0{,}191979t_2+0{,}578667t_3+0{,}252406t_1t_3
$$

**Model v pôvodných jednotkách:**

$$
\hat R_a=-0{,}164309+15{,}871615x_1+0{,}006399x_2+0{,}003693x_3+0{,}126203x_1x_3
$$

Model obsahuje všetky tri hlavné faktory a interakciu medzi výškou vrstvy a rýchlosťou tlače.

### Kvalita modelu

| Ukazovateľ | Výsledok |
|---|---:|
| R² redukovaného modelu | 93,00 % |
| Upravené R² | 92,52 % |
| Predikčné R² | 91,76 % |
| PRESS | 30,371385 |
| Celkový F-test | 195,876335 |
| p-hodnota celkového F-testu | ≈ 2,45 × 10⁻³³ |

Regresný model vysvetľuje približne 93 % variability odozvy v analyzovaných faktoriálnych údajoch.

### Hlavné efekty

Najväčší hlavný efekt mala **výška vrstvy**, nasledovala rýchlosť tlače a hustota výplne.

| Faktor | Hlavný efekt |
|---|---:|
| Výška vrstvy | +4,4364 µm |
| Rýchlosť tlače | +1,1573 µm |
| Hustota výplne | +0,3840 µm |

Zo skúmaných dvojfaktorových interakcií sa ako štatisticky významná preukázala interakcia **výšky vrstvy a rýchlosti tlače**.

### Predikcia a validácia

Pre nastavenie **0,15 mm / 40 % / 60 mm/s** sme vypočítali predikovanú drsnosť:

$$
\boxed{\hat R_a=3{,}829796\ \mu m}
$$

Model sme následne overili na 142 odložených pozorovaniach.

| Ukazovateľ validácie | Výsledok |
|---|---:|
| MAE | 0,626438 µm |
| RMSE | 0,798591 µm |
| Priamy validačný R² | 84,03 % |

### Optimalizácia

Podľa regresného modelu sme najnižšiu predikovanú drsnosť získali pri nastavení:

- Výška vrstvy: **0,10 mm**
- Hustota výplne: **20 %**
- Rýchlosť tlače: **30 mm/s**

Predikovaná drsnosť:

$$
\boxed{R_{a,\min}=2{,}040229\ \mu m}
$$

Ide o minimum použitého regresného modelu v skúmanom rozsahu faktorov.

---

## 4. Porovnanie softvérov

Na nezávislé overenie výpočtov sme použili Python s knižnicami `numpy` a `scipy`.

Program načítava údaje z CSV súborov, vypočíta regresné modely a porovná výsledky s hodnotami uloženými v LibreOffice Calc.

**Výsledok kontroly:**

| Kontrola | Výsledok |
|---|---:|
| Porovnané hodnoty | 26 |
| Zhodné hodnoty | 26 |
| Nezhodné hodnoty | 0 |

Najväčší zistený numerický rozdiel bol približne `9,5 × 10⁻¹³`.

Výpočty v oboch programoch sa teda zhodovali v zvolenej numerickej tolerancii.

Podrobné porovnanie je spracované v [Etape 8](08_Porovnanie_Softverov.md).

---

## 5. Štruktúra repozitára

```text
.
├── README.md
├── 00_PREHLAD_ETAP.md
├── 01_Data_Kodovanie_CPLOT.md
├── 02_MNS_Redukcia_Rovnice.md
├── 03_Kvalita_Modelu_R2_PRESS.md
├── 04_ANOVA_LackOfFit_Krivost.md
├── 05_Rezidua_a_Testy_Hypotez.md
├── 06_Hlavne_Efekty_a_Interakcie.md
├── 07_Predikcia_Validacia_Optimalizacia.md
├── 08_Porovnanie_Softverov.md
├── 08_vysledok_porovnania.txt
├── DoE_PLA_Roughness.ods
├── data/
│   ├── 01_faktory_2na3_64.csv
│   ├── 01_faktory_2na3_64.ods
│   ├── 02_centrove_body_7.csv
│   ├── 02_centrove_body_7.ods
│   └── 03_kontrolne_merania_142.csv
├── grafy/
└── scripts/
    ├── 01_prepare_data_and_cplot.py
    ├── 02_ols_reduction_equations.py
    ├── 03_r2_adj_pred.py
    ├── 04_anova_lof_curvature.py
    ├── 05_residuals_and_tests.py
    └── 08_porovnanie_softverov.py
```

Priečinok `grafy` obsahuje grafy jednotlivých štatistických analýz.

Priečinok `scripts` obsahuje Python programy použité na prípravu údajov a overenie výpočtov.

---

## 6. Spustenie Python programov

Na spustenie overovacích skriptov sú potrebné knižnice:

```bash
python -m pip install numpy scipy matplotlib
```

Jednotlivé programy môžeme spustiť z hlavného priečinka projektu:

```bash
python scripts/02_ols_reduction_equations.py
python scripts/03_r2_adj_pred.py
python scripts/04_anova_lof_curvature.py
python scripts/05_residuals_and_tests.py
python scripts/08_porovnanie_softverov.py
```

Program na porovnanie softvérov pracuje aj so súborom `DoE_PLA_Roughness.ods`. Preto musí byť v projekte jeho aktuálna verzia so všetkými siedmimi hárkami.

**Poznámka k skriptu etapy 1:** Program `01_prepare_data_and_cplot.py` slúži na prvotnú prípravu údajov z originálneho datasetu. Vyžaduje externý zdrojový súbor `3d printing parametres dataset.xlsx` v priečinku `Dataset` o jednu úroveň vyššie než hlavný priečinok projektu. Tento zdrojový XLSX nie je súčasťou repozitára.

Pripravené CSV súbory potrebné na ďalšie výpočty sa už v repozitári nachádzajú.

---

## 7. Obmedzenia použitých údajov

Pri zostavovaní modelu sme sledovali tri parametre tlače. V publikovaných údajoch sa však mohol meniť aj vzor výplne (*Infill Pattern*).

Pozorovania pri rovnakej kombinácii našich troch faktorov preto nemusia predstavovať úplne identické experimentálne opakovania.

Toto obmedzenie treba zohľadniť najmä pri interpretácii štatistických testov a pri prenášaní výsledkov na reálnu 3D tlač.

---

## Záver

V semestrálnej práci sme spracovali všetkých **21 bodov zadania**.

Zostavili sme regresný model drsnosti, vyhodnotili významnosť faktorov a ich interakcií, preverili kvalitu modelu a využili ho na predikciu a optimalizáciu parametrov tlače.

Výsledky sme zároveň nezávisle prepočítali v Pythone a porovnali s výpočtami v LibreOffice Calc.

Tým sme získali ucelené vyhodnotenie vybraného experimentu aj podklady na obhajobu jednotlivých postupov.
