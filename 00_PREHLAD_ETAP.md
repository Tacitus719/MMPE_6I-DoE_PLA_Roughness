# Prehľad etáp a stavu spracovania SP (DoE — MMPVE_2026)

> **Téma:** Vplyv parametrov FDM 3D tlače materiálu **PLA+** (tlačiareň `closed`) na priemernú drsnosť povrchu **$R_a$ ($\mu\text{m}$)**  
> **Zdroj dát:** Aktepe & Ergün (2026), *Micromachines*, Mendeley Data DOI: `10.17632/zd6td6svd6.2`  
> **Pracovný zošit:** `SP_PLA_Roughness/DoE_PLA_Roughness.ods`  
> **Aktualizované:** 2026-12-27

---

## Rýchly prehľad etáp (stav `{hotovo | spracovať}`)

|    Etapa    | Body zadania                                                                                     | Počet bodov |                   Stav                    | Poznámky / výstupy                                                                                                     |
| :---------: | :----------------------------------------------------------------------------------------------- | :---------: | :---------------------------------------: | :--------------------------------------------------------------------------------------------------------------------- |
| **Etapa 1** | Úvod + Bod 1 (dáta, kódovanie, CPLOT)                                                            |  ±10 + 1 b  |               **`hotovo`**                | `01_Data_Kodovanie_CPLOT.md`, `grafy/01_cplot.png`, hárok `1_Data_a_CPLOT` (opravené `O18 = 64`, `P18 = 4,776646`)     |
| **Etapa 2** | Body 2, 3, 4, 5 (MNŠ, redukcia, hierarchickosť, rovnice)                                         |     6 b     |               **`hotovo`**                | `02_MNS_Redukcia_Rovnice.md`, hárok `2_MNS_Plny_a_Redukovany` (všetky 3 opravy skontrolované ✅)                       |
| **Etapa 3** | Body 6, 7, 8 ($R^2$, porovnanie $R^2_{\text{adj}}$, PRESS a $R^2_{\text{pred}}$)                 |     6 b     |               **`hotovo`**                | `03_Kvalita_Modelu_R2_PRESS.md`, hárok `3_Kvalita_R2_PRESS` (skontrolované ✅)                                         |
| **Etapa 4** | Body 9, 10, 11 (celkový $F$-test, Lack of Fit, test krivosti)                                    |     9 b     | **`hotovo`** *(hárok 4 100 % overený ✅)* | `04_ANOVA_LackOfFit_Krivost.md`, `grafy/04_F_testy_graficke_riesenie.png`, `scripts/04_anova_lof_curvature.py`         |
| **Etapa 5** | Body 12, 13, 14, 15 (rezíduá + testy, $t$-test faktora, $F$-test príspevku, $t$-test interakcie) |    11 b     | **`hotovo`** *(drobnosti v `todo1-5.md`)* | `05_Rezidua_a_Testy_Hypotez.md`, hárok `5_Rezidua_a_Testy` (`H20 = 5,391772`, `H22 = 0,023703` opravené ✅) |
| **Etapa 6** | Body 16, 17 (grafy hlavných efektov a interakcií + interpretácia)                                |     5 b     |               **`hotovo`** *(hárok 6 100 % overený ✅)* | `06_Hlavne_Efekty_a_Interakcie.md`, `grafy/06_hlavne_efekty.png`, `grafy/06_interakcie.png`, `scripts/06_effects_and_interactions.py` |
| **Etapa 7** | Body 18, 19, 20, 21 (predikcia, kontrolné meranie, optimalizácia, porovnanie SW)                 |    12 b     | **`hotovo`** *(hárok 7 100 % overený ✅)* | `07_Predikcia_Validacia_Optimalizacia.md`, 3 grafy `07_*.png`, `scripts/07_prediction_validation_optimization.py`        |

---

## Zoznam všetkých 21 bodov zadania

| Bod | Požiadavka zadania | Max. b | Stav |
| :---: | :--- | :---: | :---: |
| Úvod | Problém, ≥3 faktory na ≥3 úrovniach, reálne dáta + citácia zdroja | ±10 b | `hotovo` |
| **1** | CPLOT — priemerné odozvy v bodoch plánu $2^3$ | 1 b | `hotovo` |
| **2** | Odhad koeficientov transformovanej funkcie MNŠ | 2 b | `hotovo` |
| **3** | Výber významných členov ($\alpha = 0{,}05$) + hierarchickosť | 1 b | `hotovo` |
| **4** | Bodový odhad redukovanej transformovanej funkcie | 1 b | `hotovo` |
| **5** | Rovnica v pôvodných (nekódovaných) jednotkách | 2 b | `hotovo` |
| **6** | Index determinácie $R^2$ + slovná interpretácia | 2 b | `hotovo` |
| **7** | Porovnanie $R^2_{\text{adj}}$ (plný vs. redukovaný model) + interpretácia | 2 b | `hotovo` |
| **8** | Predikčná kvalita modelu (PRESS, $R^2_{\text{pred}}$) + interpretácia | 2 b | `hotovo` |
| **9** | Celkový $F$-test významnosti modelu *(kompletný postup)* | 3 b | `hotovo` |
| **10** | Test Lack of Fit *(kompletný postup)* | 3 b | `hotovo` |
| **11** | Test krivosti *(kompletný postup)* | 3 b | `hotovo` |
| **12** | Grafická analýza rezíduí + testy normality / predpokladov | 2 b | `hotovo` |
| **13** | $t$-test nulovosti regresného koeficientu vybraného faktora | 3 b | `hotovo` |
| **14** | $F$-test dodatočného príspevku vybraného faktora | 3 b | `hotovo` |
| **15** | $t$-test nulovosti koeficientu vybranej interakcie | 3 b | `hotovo` |
| **16** | Grafy hlavných efektov (*main effect plots*) + interpretácia | 2 b | `hotovo` |
| **17** | Grafy interakcií (*interaction plots*) + interpretácia | 3 b | `hotovo` |
| **18** | Predikcia pre zvolené úrovne (overenie kódovane aj nekódovane) | 3 b | `hotovo` |
| **19** | Kontrolné meranie — štatistické vyhodnotenie zhody 1:1 | 3 b | `hotovo` |
| **20** | Optimalizácia — nastavenie pre požadovanú odozvu | 3 b | `hotovo` |
| **21** | Porovnanie výstupov Calc/Excel s iným SW (Python/SciPy) | 3 b | `hotovo` |

---

## Aktuálny stav — všetkých 7 etáp (21/21 bodov) hotovo 🎉

1. Doladiť posledné kozmetické detaily v `DoE_PLA_Roughness.ods` (formátovanie desatinných miest, vloženie grafov na hárok 7, vyčistenie `#N/A` v `H4:H6` na hárku 5).
2. Urobiť finálny `git commit & push` na GitHub.
3. Zostaviť finálny odovzdávací súbor (Word/PDF z Markdownov `01`–`07` + `DoE_PLA_Roughness.ods` + `scripts/`).

---

## Štruktúra priečinka `SP_PLA_Roughness/`

* `00_PREHLAD_ETAP.md` — tento prehľad (stav a plán)
* `todo1-5.md` — audit Etáp 1–5 oproti zadaniu `MMPVE_2026`
* `01_Data_Kodovanie_CPLOT.md` — Etapa 1 (teória, dáta, kódovanie, CPLOT)
* `02_MNS_Redukcia_Rovnice.md` — Etapa 2 (MNŠ, redukcia, hierarchickosť, rovnice)
* `03_Kvalita_Modelu_R2_PRESS.md` — Etapa 3 ($R^2$, $R^2_{\text{adj}}$, PRESS, $R^2_{\text{pred}}$)
* `04_ANOVA_LackOfFit_Krivost.md` — Etapa 4 (celkový $F$-test, Lack of Fit, test krivosti)
* `05_Rezidua_a_Testy_Hypotez.md` — Etapa 5 (rezíduá + testy, $t$-test $b_2$, $F$-test $t_2$, $t$-test $b_{13}$)
* `06_Hlavne_Efekty_a_Interakcie.md` — Etapa 6 (hlavné efekty, Pareto diagram, interakcie)
* `DoE_PLA_Roughness.ods` — pracovný zošit LibreOffice Calc
* `data/` — `01_faktory_2na3_64.csv`, `02_centrove_body_7.csv`, `03_kontrolne_merania_142.csv`
* `grafy/` — `01_cplot.png`, `03_porovnanie_R2.png`, `04_F_testy_graficke_riesenie.png`, `05_diagnostika_rezidui.png`, `05_testy_t_F_b2_b13.png`, `06_hlavne_efekty.png`, `06_interakcie.png`
* `scripts/` — overovacie Python skripty `01`–`06`
