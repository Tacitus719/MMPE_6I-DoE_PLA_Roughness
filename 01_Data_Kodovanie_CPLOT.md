# Etapa 1: Formulácia problému, príprava dát, kódovanie a CPLOT (Úvod + Bod 1)

> **Predmet:** MMPVE_2026 — Semestrálna práca z DoE (Plánovaný experiment typu $2^3$)  
> **Cieľ tohto dokumentu:** Vysvetliť praktickú teóriu a pripraviť podklady na výpočet aj ústnu obhajobu.

---

## 1. Definícia problému a zdroj dát (Úvod zadania, ±10 bodov)

### Fyzikálny problém
Skúmame **drsnosť povrchu ($R_a$)** plastových výtlačkov z materiálu **PLA+** vyrobených metódou **FDM 3D tlače** (Fused Deposition Modeling) v uzavretej tlačiarni (`closed`). V praxi chceme zistiť, ktoré procesné parametre tlače najviac zhoršujú alebo zlepšujú kvalitu povrchu, či sa parametre navzájom ovplyvňujú (interakcia) a pri akom nastavení dosiahneme požadovanú drsnosť.

### Použitý zdroj (citácia do práce)
* **Publikácia:** Aktepe, E., & Ergün, U. (2026). *HMQ-ES-Stack-GBR: A Hybrid Ensemble Learning Model for Mechanical and Physical Quality Prediction in FDM 3D Printing*. **Micromachines**.
* **Dataset (Mendeley Data):** Aktepe, E., & Ergün, U. (2026). *FDM 3D Printing Dataset: Printer Type, Materials, Process Parameters, and Tensile, Hardness and Roughness Test Results*, Mendeley Data, V2, DOI: `10.17632/zd6td6svd6.2`.
* https://data.mendeley.com/datasets/zd6td6svd6/2

### Premenné experimentu
| Typ | Označenie | Názov faktora / odozvy | Jednotka | Dolná úroveň $(-1)$ | Stred $(0)$ | Horná úroveň $(+1)$ |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| Nezávislý faktor | $x_1$ ($A$) | Výška vrstvy (`Layer Thickness`, LT) | $\text{mm}$ | `0,1` | `0,2` | `0,3` |
| Nezávislý faktor | $x_2$ ($B$) | Hustota výplne (`Infill Density`) | $\%$ | `20` | `50` | `80` |
| Nezávislý faktor | $x_3$ ($C$) | Rýchlosť tlače (`Speed`) | $\text{mm/s}$ | `30` | `50` | `70` |
| **Závislá odozva** | **$y$** | **Priemerná drsnosť povrchu (`Roughness AVG`, $R_a$)** | **$\mu\text{m}$** | — | — | — |

---

## 2. Prečo sme dáta rozdelili na 3 časti? (Praktická teória)

Z pôvodného súboru (`500` vzoriek rôznych materiálov) sme vyfiltrovali jeden materiál a jeden typ tlačiarne: **`PLA+`, `closed`** (`213` meraní). Tieto merania pokrývajú celú kocku $3^3$ (všetkých 27 kombinácií) a prirodzene sa rozdelia na tri metodicky čisté bloky:

1. **Úplný faktoriálny plán $2^3$ (`data/01_faktory_2na3_64.csv` — 64 meraní):**
   * 8 vrcholov (rohov) experimentálnej kocky, v každom rohu $m = 8$ opakovaní ($8 \times 8 = 64$).
   * **Prečo sú rôzne vnútorné vzory výplne (`Infill Pattern`) legitímne replikácie?** Fyzikálne sa drsnosť $R_a$ meria na vonkajšej stene výtlačku, takže vnútorná štruktúra výplne ju neovplyvňuje. Overili sme to aj štatisticky jednofaktorovou ANOVOu na rezíduách ($F = 0{,}870;\; p = 0{,}588 \gg 0{,}05$) — vplyv vzoru výplne je štatisticky nulový.
   * **Pointa pre obhajobu:** Vďaka $m = 8$ replikáciám v každom rohu máme $df = 64 - 8 = 56$ stupňov voľnosti pre odhad čistej náhodnej chyby merania!
2. **Centrové body (`data/02_centrove_body_7.csv` — 7 meraní):**
   * 7 opakovaných meraní presne v strede experimentálneho priestoru $(x_1 = 0{,}2\text{ mm};\; x_2 = 50\,\%;\; x_3 = 50\text{ mm/s})$, t.j. v kódovanom bode $(0;\; 0;\; 0)$.
   * **Prečo ich potrebujeme?** Plán $2^3$ meria iba v rohoch (na 2 úrovniach), preto sám o sebe nevie rozlíšiť, či je plocha odozvy rovina alebo zakrivená plocha (parabola). Pridaním bodov do stredu vieme spraviť **test Lack of Fit (bod 10)** a **test krivosti (bod 11)**.
3. **Kontrolné merania (`data/03_kontrolne_merania_142.csv` — 142 meraní v 18 vnútorných bodoch):**
   * Zvyšné kombinácie ležiace na stenách a hranách kocky (vo vnútri rozsahu $\langle -1;\; +1 \rangle$), ktoré **nepoužijeme** pri výpočte regresného modelu.
   * **Prečo je to skvelé?** Odložíme si ich úplne bokom na **bod 19 (validácia modelu)** — presne tak, ako sa má model overovať na nezávislých dátach vo vnútri experimentálneho priestoru.

---

## 3. Kódovanie (transformácia) faktorov — prečo to robíme?

### Praktická teória
Naše faktory majú úplne rôzne fyzikálne jednotky a rády: výška vrstvy je `0,1–0,3 mm`, kým hustota výplne je `20–80 %`. Keby sme regresiu rátali priamo v pôvodných jednotkách:
1. Koeficient pri výške vrstvy by bol obrovské číslo (okolo `+22`), zatiaľ čo pri hustote výplne malinké (`+0,006`), takže **z veľkosti koeficientov by sa nedalo porovnať, ktorý faktor má silnejší vplyv**.
2. Stĺpce matice $\mathbf{X}$ (najmä interakcie $x_1 x_3$) by spolu silno korelovali (multikolinearita), čo by skreslilo testy významnosti.

Preto každý faktor $x_j$ prevedieme na bezrozmernú **kódovanú premennú** $t_j \in \langle -1;\; +1 \rangle$:

$$t_j = \frac{x_j - s_j}{\lambda_j}, \qquad \text{kde } s_j = \frac{x_{j,\max} + x_{j,\min}}{2} \text{ (stred)}, \quad \lambda_j = \frac{x_{j,\max} - x_{j,\min}}{2} \text{ (krok / polovica rozpätia)}$$

### Naše transformačné vzťahy
| Faktor | Stred $s_j$ | Krok $\lambda_j$ | Kódovací vzťah |
| :--- | :---: | :---: | :--- |
| $x_1$ — Výška vrstvy (`LT`) | `0,2 mm` | `0,1 mm` | $t_1 = \dfrac{x_1 - 0{,}2}{0{,}1}$ |
| $x_2$ — Hustota výplne (`Infill`) | `50 %` | `30 %` | $t_2 = \dfrac{x_2 - 50}{30}$ |
| $x_3$ — Rýchlosť tlače (`Speed`) | `50 mm/s` | `20 mm/s` | $t_3 = \dfrac{x_3 - 50}{20}$ |

> **Čo získaš kódovaním (otázka na obhajobe!):**  
> V kódovaných jednotkách sú všetky stĺpce matice plánu $2^3$ **vzájomne ortogonálne** (ich skalárny súčin je 0). To znamená, že odhady jednotlivých efektov sú na sebe **nezávislé** — keď neskôr v bode 3 vyhodíš nevýznamné interakcie, číselné hodnoty ponechaných koeficientov $b_j$ sa **vôbec nezmenia**!

---

## 4. Bod 1: CPLOT — priemerné odozvy v bodoch plánovaného experimentu (1 bod)

### Praktická teória
**CPLOT (Cube Plot)** zobrazí experimentálny priestor troch faktorov ako 3D kocku, kde pri každom z 8 vrcholov napíšeme **aritmetický priemer nameranej odozvy** $\bar{y}$ z replikácií v danom bode (a do stredu priemer centrových bodov). Už z prvého pohľadu na kocku vidíme smer rastu odozvy, najlepší/najhorší roh aj náznak zakrivenia.

### Tabuľka priemerných hodnôt drsnosti $R_a$ v Yatesovom poradí
| Yatesovo označenie | $t_1$ (`LT`) | $t_2$ (`Infill`) | $t_3$ (`Speed`) | Reálne nastavenie (`LT`; `Infill`; `Speed`) | Počet $n$ | Priemer $\bar{R}_a$ ($\mu\text{m}$) | Smer. odchýlka $s$ ($\mu\text{m}$) | Min–Max ($\mu\text{m}$) |
| :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| **(1)** | $-1$ | $-1$ | $-1$ | `0,1 mm; 20 %; 30 mm/s` | 8 | **1,979** | 0,555 | 1,284 – 2,579 |
| **a** | $+1$ | $-1$ | $-1$ | `0,3 mm; 20 %; 30 mm/s` | 8 | **6,026** | 0,544 | 5,049 – 6,510 |
| **b** | $-1$ | $+1$ | $-1$ | `0,1 mm; 80 %; 30 mm/s` | 8 | **2,485** | 0,737 | 1,891 – 4,022 |
| **ab** | $+1$ | $+1$ | $-1$ | `0,3 mm; 80 %; 30 mm/s` | 8 | **6,301** | 0,760 | 5,511 – 7,661 |
| **c** | $-1$ | $-1$ | $+1$ | `0,1 mm; 20 %; 70 mm/s` | 8 | **2,489** | 0,459 | 1,919 – 3,272 |
| **ac** | $+1$ | $-1$ | $+1$ | `0,3 mm; 20 %; 70 mm/s` | 8 | **7,845** | 0,994 | 6,460 – 8,917 |
| **bc** | $-1$ | $+1$ | $+1$ | `0,1 mm; 80 %; 70 mm/s` | 8 | **3,281** | 0,353 | 2,524 – 3,736 |
| **abc** | $+1$ | $+1$ | $+1$ | `0,3 mm; 80 %; 70 mm/s` | 8 | **7,807** | 0,655 | 6,622 – 8,580 |
| **Centrový bod (CP)** | $0$ | $0$ | $0$ | `0,2 mm; 50 %; 50 mm/s` | 7 | **4,669** | 0,617 | 3,710 – 5,283 |
| **Celkový priemer rohov** | — | — | — | priemer všetkých 64 rohových meraní | 64 | **4,777** | — | — |

### Grafické znázornenie (CPLOT)
![CPLOT priemernej drsnosti povrchu Ra](./grafy/01_cplot.png)

### Prvotná fyzikálna interpretácia z CPLOT-u (na obhajobu)
1. **Dominantný vplyv výšky vrstvy ($x_1$):** Pri prechode zľava doprava ($0{,}1\text{ mm} \rightarrow 0{,}3\text{ mm}$) vyskočí drsnosť dramaticky — z cca `2,0–3,3 μm` až na `6,0–7,8 μm` (schody medzi hrubšími vrstvami tvoria hrubší povrch).
2. **Vplyv rýchlosti tlače ($x_3$) a náznak interakcie `LT × Speed`:** Pri prechode zdola nahor ($30 \rightarrow 70\text{ mm/s}$) drsnosť rastie, pričom pri hrubšej vrstve (`0,3 mm`) je tento nárast výrazne prudší (`+1,5 až +1,8 μm`) než pri tenkej vrstve `0,1 mm` (`+0,5 až +0,8 μm`). To už vizuálne naznačuje **kladnú interakciu $t_1 t_3$**!
3. **Nájdené extrémy:** Najhladší povrch (`1,979 μm`) vzniká v rohu `(1)` (najtenšia vrstva `0,1 mm`, najnižšia výplň `20 %`, najpomalšia tlač `30 mm/s`); najdrsnejší (`~7,84 μm`) v rohoch `ac` a `abc` (`0,3 mm` + `70 mm/s`).
4. **Rýchly náznak krivosti ešte pred testom:** Priemer všetkých 8 rohov je **`4,777 μm`** a priemer 7 centrových bodov je **`4,669 μm`** — rozdiel je len `0,108 μm`, čo predbežne naznačuje, že vzťah je **takmer čisto lineárny** (čo presne overíme v bode 11).

---

## 5. Ako si túto etapu pripraviť v LibreOffice Calc / Exceli
1. Vytvor nový zošit (napr. `SP_PLA_Roughness/DoE_PLA_Roughness.ods`).
2. Na **1. hárok `1_Data_a_CPLOT`** importuj súbor `data/01_faktory_2na3_64.csv` (oddeľovač `;`) a pod neho (oddelene) `data/02_centrove_body_7.csv`.
3. Vedľa urob malú tabuľku stredov $s_j$ a krokov $\lambda_j$ a skontroluj kódovanie vzorcom `=(C2-$L$2)/$M$2` (pre $t_1, t_2, t_3$).
4. Pomocou `=AVERAGEIFS(...)` (alebo `PRIEMER.AK.VIAC`) spočítaj priemery pre 8 rohov kocky z tabuľky vyššie a vlož obrázok `grafy/01_cplot.png` (prípadne nakresli kocku tvarom ako vo vzore `Hárok1`).
