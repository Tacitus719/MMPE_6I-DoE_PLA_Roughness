# DoE — Drsnosť povrchu pri FDM 3D tlači PLA+ (`MMPE_6I`)

Semestrálna práca z predmetu **MMPVE_2026** (Plánovaný experiment typu $2^3$ s centrovými a kontrolnými bodmi) vypracovaná paralelne v **LibreOffice Calc** a **Python (NumPy / SciPy / Matplotlib)**.

## Cieľ a použité dáta

Skúmame vplyv troch procesných parametrov FDM 3D tlače materiálu **PLA+** (tlačiareň `closed`) na priemernú drsnosť povrchu **$R_a$ ($\mu\text{m}$)**:

| Faktor | Názov | Jednotka | Dolná ($-1$) | Stred ($0$) | Horná ($+1$) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| $x_1$ ($t_1$) | Výška vrstvy (`Layer Thickness`) | `mm` | `0,1` | `0,2` | `0,3` |
| $x_2$ ($t_2$) | Hustota výplne (`Infill Density`) | `%` | `20` | `50` | `80` |
| $x_3$ ($t_3$) | Rýchlosť tlače (`Speed`) | `mm/s` | `30` | `50` | `70` |

**Rozdelenie dát (`213` meraní):**
* **`64`** meraní v rohoch kocky $2^3$ ($m = 8$ replikácií na roh) — odhad modelu (`data/01_faktory_2na3_64.csv`)
* **`7`** centrových meraní $(0; 0; 0)$ — testy Lack of Fit a krivosti (`data/02_centrove_body_7.csv`)
* **`142`** vnútorných meraní — nezávislá validácia modelu (`data/03_kontrolne_merania_142.csv`)

**Zdroj dát:**  
Aktepe, E., & Ergün, U. (2026). *FDM 3D Printing Dataset: Printer Type, Materials, Process Parameters, and Tensile, Hardness and Roughness Test Results*. Mendeley Data, V2, DOI: [`10.17632/zd6td6svd6.2`](https://doi.org/10.17632/zd6td6svd6.2) (*Micromachines*, 2026).

---

## Priebežný stav spracovania (21 bodov zadania)

| Etapa | Body zadania | Dokumentácia | Stav |
| :---: | :--- | :--- | :---: |
| **Etapa 1** | Úvod + Bod 1 (dáta, kódovanie, CPLOT) | [01_Data_Kodovanie_CPLOT.md](01_Data_Kodovanie_CPLOT.md) | `hotovo` |
| **Etapa 2** | Body 2–5 (MNŠ, redukcia, hierarchickosť, rovnice) | [02_MNS_Redukcia_Rovnice.md](02_MNS_Redukcia_Rovnice.md) | `hotovo` |
| **Etapa 3** | Body 6–8 ($R^2$, $R^2_{\text{adj}}$, PRESS, $R^2_{\text{pred}}$) | [03_Kvalita_Modelu_R2_PRESS.md](03_Kvalita_Modelu_R2_PRESS.md) | `hotovo` |
| **Etapa 4** | Body 9–11 (celkový $F$-test, Lack of Fit, test krivosti) | [04_ANOVA_LackOfFit_Krivost.md](04_ANOVA_LackOfFit_Krivost.md) | `hotovo` |
| **Etapa 5** | Body 12–15 (rezíduá + testy, $t$-testy, čiastočný $F$-test) | [05_Rezidua_a_Testy_Hypotez.md](05_Rezidua_a_Testy_Hypotez.md) | `hotovo` |
| **Etapa 6** | Body 16–17 (grafy hlavných efektov a interakcií) | [06_Hlavne_Efekty_a_Interakcie.md](06_Hlavne_Efekty_a_Interakcie.md) | `hotovo` |
| **Etapa 7** | Body 18–21 (predikcia, validácia 1:1, optimalizácia, SW) | [07_Predikcia_Validacia_Optimalizacia.md](07_Predikcia_Validacia_Optimalizacia.md) | `hotovo` |

Podrobný zoznam všetkých 21 bodov je v [00_PREHLAD_ETAP.md](00_PREHLAD_ETAP.md).

---

## Hlavné výsledky (Etapy 1–7 — všetkých 21 bodov)

* **Kódovaný model:** $\hat{R}_a = 4{,}7766 + 2{,}2182\,t_1 + 0{,}1920\,t_2 + 0{,}5787\,t_3 + 0{,}2524\,t_1 t_3$
* **Pôvodný model:** $\hat{R}_a = -0{,}1643 + 15{,}8716\,x_1 + 0{,}00640\,x_2 + 0{,}00369\,x_3 + 0{,}12620\,x_1 x_3$
* **Kvalita:** $R^2 = 93{,}00\,\%$, $R^2_{\text{adj}} = 92{,}52\,\%$, $R^2_{\text{pred}} = 91{,}76\,\%$ (`PRESS = 30,37`)
* **Testy modelu ($\alpha = 0{,}05$):**
  * Celkový $F$-test: $F_0 = 195{,}88$, $p = 2{,}45 \times 10^{-33}$ (model je významný)
  * Lack of Fit: $F_0 = 0{,}91$, $p = 0{,}466$ (adekvátny model, *No LOF*)
  * Test krivosti: $F_0 = 0{,}17$, $p = 0{,}682$ (kvadratické členy nie sú potrebné)
  * Rezíduá a jednotlivé testy: Shapiro-Wilk $p = 0{,}519$, Brown-Forsythe $p = 0{,}449$; $b_2$: $t_0 = 2{,}322$ ($p = 0{,}0237$, $F_0 = 5{,}392$); $b_{13}$: $t_0 = 3{,}053$ ($p = 0{,}0034$)
* **Hlavné efekty a interakcie:** $\text{ef}(\text{LT}) = +4{,}44\;\mu\text{m}$ (dominantný) $>$ $\text{ef}(\text{Speed}) = +1{,}16\;\mu\text{m}$ $>$ $\text{ef}(\text{LT}\times\text{Speed}) = +0{,}50\;\mu\text{m}$ $>$ $\text{ef}(\text{Infill}) = +0{,}38\;\mu\text{m}$

---

## Štruktúra repozitára

```text
.
├── DoE_PLA_Roughness.ods             # Hlavný pracovný zošit LibreOffice Calc
├── 00_PREHLAD_ETAP.md                # Stavový prehľad etáp a 21 bodov zadania
├── todo1-5.md                        # Audit Etáp 1–5 oproti zadaniu MMPVE_2026
├── 01_Data_Kodovanie_CPLOT.md        # Etapa 1: dáta, kódovanie, CPLOT
├── 02_MNS_Redukcia_Rovnice.md        # Etapa 2: MNŠ, redukcia, rovnice
├── 03_Kvalita_Modelu_R2_PRESS.md     # Etapa 3: R², Adj R², PRESS, R²_pred
├── 04_ANOVA_LackOfFit_Krivost.md     # Etapa 4: F-test, Lack of Fit, krivosť
├── 05_Rezidua_a_Testy_Hypotez.md     # Etapa 5: rezíduá + testy, t-testy, F-test
├── 06_Hlavne_Efekty_a_Interakcie.md  # Etapa 6: hlavné efekty, Pareto, interakcie
├── 07_Predikcia_Validacia_Optimalizacia.md # Etapa 7: predikcia, validácia 1:1, optimalizácia, SW
├── data/                             # Vyfiltrované CSV tabuľky (64 / 7 / 142)
├── grafy/                            # Vygenerované grafy (300 DPI)
└── scripts/                          # Overovacie Python skripty (NumPy/SciPy/Matplotlib)
```

## Spustenie overovacích skriptov

Vyžaduje iba štandardné balíky `numpy`, `scipy`, `matplotlib`:

```bash
python3 scripts/01_prepare_data_and_cplot.py
python3 scripts/02_ols_reduction_equations.py
python3 scripts/03_r2_adj_pred.py
python3 scripts/04_anova_lof_curvature.py
python3 scripts/05_residuals_and_tests.py
python3 scripts/06_effects_and_interactions.py
python3 scripts/07_prediction_validation_optimization.py
```
