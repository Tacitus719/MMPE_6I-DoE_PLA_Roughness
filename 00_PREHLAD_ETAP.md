# Prehľad etáp a stavu spracovania SP (DoE — MMPVE_2026)

> **Téma:** Vplyv parametrov FDM 3D tlače materiálu **PLA+** (tlačiareň `closed`) na priemernú drsnosť povrchu **$R_a$ ($\mu\text{m}$)**  
> **Zdroj dát:** Aktepe & Ergün (2026), *Micromachines*, Mendeley Data DOI: `10.17632/zd6td6svd6.2`  
> **Pracovný zošit:** `SP_PLA_Roughness/DoE_PLA_Roughness.ods`  
> **Aktualizované:** 2026-12-23

---

## Rýchly prehľad etáp (stav `{hotovo | spracovať}`)

|    Etapa    | Body zadania                                                                                     | Počet bodov |                   Stav                    | Poznámky / výstupy                                                                                                     |
| :---------: | :----------------------------------------------------------------------------------------------- | :---------: | :---------------------------------------: | :--------------------------------------------------------------------------------------------------------------------- |
| **Etapa 1** | Úvod + Bod 1 (dáta, kódovanie, CPLOT)                                                            |  ±10 + 1 b  |               **`hotovo`**                | `01_Data_Kodovanie_CPLOT.md`, `grafy/01_cplot.png`, hárok `1_Data_a_CPLOT` (opravené `O18 = 64`, `P18 = 4,776646`)     |
| **Etapa 2** | Body 2, 3, 4, 5 (MNŠ, redukcia, hierarchickosť, rovnice)                                         |     6 b     |               **`hotovo`**                | `02_MNS_Redukcia_Rovnice.md`, hárok `2_MNS_Plny_a_Redukovany` (všetky 3 opravy skontrolované ✅)                       |
| **Etapa 3** | Body 6, 7, 8 ($R^2$, porovnanie $R^2_{\text{adj}}$, PRESS a $R^2_{\text{pred}}$)                 |     6 b     |               **`hotovo`**                | `03_Kvalita_Modelu_R2_PRESS.md`, hárok `3_Kvalita_R2_PRESS` (skontrolované ✅)                                         |
| **Etapa 4** | Body 9, 10, 11 (celkový $F$-test, Lack of Fit, test krivosti)                                    |     9 b     | **`hotovo`** *(doplniť hárok `4_ANOVA_LOF_Krivost`)* | `04_ANOVA_LackOfFit_Krivost.md`, `grafy/04_F_testy_graficke_riesenie.png`, `scripts/04_anova_lof_curvature.py`         |
| **Etapa 5** | Body 12, 13, 14, 15 (rezíduá + testy, $t$-test faktora, $F$-test príspevku, $t$-test interakcie) |    11 b     | **`hotovo`** *(2 bunky na doladenie v `5_Rezidua_a_Testy`)* | `05_Rezidua_a_Testy_Hypotez.md`, hárok `5_Rezidua_a_Testy` (`A1:E65`, `G1:I11`, `L:N`, `H16:H19` ✅; opraviť `H20`, `H22`) |
| **Etapa 6** | Body 16, 17 (grafy hlavných efektov a interakcií + interpretácia)                                |     5 b     |              **`spracovať`**              | Main effect plots + všetky párové interaction plots                                                                    |
| **Etapa 7** | Body 18, 19, 20, 21 (predikcia, kontrolné meranie, optimalizácia, porovnanie SW)                 |    12 b     |              **`spracovať`**              | Použijeme odložených `142` kontrolných meraní (`data/03_kontrolne_merania_142.csv`) a krížovú kontrolu Calc vs. Python |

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
| **16** | Grafy hlavných efektov (*main effect plots*) + interpretácia | 2 b | `spracovať` |
| **17** | Grafy interakcií (*interaction plots*) + interpretácia | 3 b | `spracovať` |
| **18** | Predikcia pre zvolené úrovne (overenie kódovane aj nekódovane) | 3 b | `spracovať` |
| **19** | Kontrolné meranie — štatistické vyhodnotenie zhody 1:1 | 3 b | `spracovať` |
| **20** | Optimalizácia — nastavenie pre požadovanú odozvu | 3 b | `spracovať` |
| **21** | Porovnanie výstupov Calc/Excel s iným SW (Python/SciPy) | 3 b | `spracovať` |

---

## Aktuálne na rade (po pauze)

1. Na hárku **`5_Rezidua_a_Testy`** opraviť 2 bunky v Bode 14:
   * **`H20`** (`F₀`): **`=H18/H19`** $\rightarrow$ `5,391772`
   * **`H22`** (`P-hodnota`): **`=F.DIST.RT(H20;1;cons_df_red)`** $\rightarrow$ `0,023703`
2. Na hárku **`4_ANOVA_LOF_Krivost`** doplniť `E2:G2` (Bod 9) a Časti C + D (Body 10 a 11) podľa `04_ANOVA_LackOfFit_Krivost.md`.
3. Prejsť na **Etapu 6** (Body 16 a 17: grafy hlavných efektov *main effect plots* a grafy interakcií *interaction plots*).

---

## Štruktúra priečinka `SP_PLA_Roughness/`

* `00_PREHLAD_ETAP.md` — tento prehľad (stav a plán)
* `01_Data_Kodovanie_CPLOT.md` — Etapa 1 (teória, dáta, kódovanie, CPLOT)
* `02_MNS_Redukcia_Rovnice.md` — Etapa 2 (MNŠ, redukcia, hierarchickosť, rovnice)
* `DoE_PLA_Roughness.ods` — pracovný zošit LibreOffice Calc
* `data/01_faktory_2na3_64.csv` — 64 rohových meraní ($2^3 \times 8$)
* `data/02_centrove_body_7.csv` — 7 centrových meraní $(0; 0; 0)$
* `data/03_kontrolne_merania_142.csv` — 142 vnútorných kontrolných meraní (pre bod 19)
* `grafy/01_cplot.png` — 3D CPLOT pre bod 1
* `scripts/01_prepare_data_and_cplot.py`, `scripts/02_ols_reduction_equations.py` — overovacie Python skripty
