# Etapa 7: Predikcia, validácia kontrolným meraním, optimalizácia a porovnanie SW (Body 18–21)

> **Téma:** Vplyv parametrov FDM 3D tlače materiálu **PLA+** (`closed`) na priemernú drsnosť povrchu **$R_a$ ($\mu\text{m}$)**  
> **Body zadania (`MMPVE_2026`):**  
> - **Bod 18 (3 body):** *Pomocou nájdeného regresného modelu predikujte hodnotu odozvy pre zvolené úrovne faktorov. Správnosť výsledku overte výpočtom cez model v pôvodných aj kódovaných jednotkách.*  
> - **Bod 19 (3 body):** *Na základe výsledkov kontrolného merania vykonajte štatistické vyhodnotenie správnosti nájdeného regresného modelu a posúďte zhodu predikovaných hodnôt s nameranými hodnotami.*  
> - **Bod 20 (3 body):** *Analyzujte pri akom nastavení faktorov možno dostať vami požadovanú odozvu.*  
> - **Bod 21 (3 body):** *Porovnajte výsledky softvérového riešenia DOE v Exceli s výstupom iného štatistického softvéru (Minitab, JMP alebo iné).*  
> **Overovací skript:** `scripts/07_prediction_validation_optimization.py`  
> **Grafy:** `grafy/07_validacia_142_merani.png`, `grafy/07_validacia_t_testy.png`, `grafy/07_optimalizacia_vrstevnice.png`

---

## 1. Bod 18 — Predikcia odozvy (overenie kódovane aj nekódovane)

### Praktická teória (čo a prečo rátame)
Keď máme oba zápisy regresnej rovnice (kódovaný z Bodu 4 a nekódovaný z Bodu 5), musia pre akýkoľvek bod vo vnútri experimentálnej kocky $\langle -1; +1 \rangle^3$ dať **na poslednú číslicu zhodnú predikciu** $\hat{R}_a$. Tým súčasne robíme finálnu kontrolu správnosti prevodu koeficientov z Etapy 2!

Navyše rozlišujeme dva 95 % intervaly okolo bodovej predikcie $\hat{y}_0$:
* **95 % interval spoľahlivosti (IS) pre strednú odozvu:** kde leží skutočný *priemer* drsnosti pri opakovanom tlačení s týmto nastavením: $\hat{y}_0 \pm t_{kv} \cdot s_e \sqrt{h_0}$.
* **95 % predikčný interval (PI) pre jedno nové meranie:** kde s 95 % pravdepodobnosťou spadne *jediný* nový výtlačok: $\hat{y}_0 \pm t_{kv} \cdot s_e \sqrt{1 + h_0}$ (je širší, lebo zahŕňa aj náhodný šum jedného kusu).

### Zvolený bod a výsledky
Zvolíme praktický vnútorný bod vnútri kocky (nie roh ani stred):
* **Pôvodné jednotky:** $x_1 = 0{,}15\;\text{mm}$ (`LT`), $x_2 = 40\;\%$ (`Infill`), $x_3 = 60\;\text{mm/s}$ (`Speed`).
* **Kódované jednotky:**
  $$t_1 = \frac{0{,}15 - 0{,}2}{0{,}1} = -0{,}5, \qquad t_2 = \frac{40 - 50}{30} = -\frac{1}{3} \approx -0{,}333333, \qquad t_3 = \frac{60 - 50}{20} = +0{,}5, \qquad t_1 t_3 = -0{,}25$$

| Spôsob výpočtu | Vzorec | Výsledok $\hat{R}_a$ ($\mu\text{m}$) |
| :--- | :--- | :---: |
| **Kódovaný model (Bod 4)** | $4{,}776646 + 2{,}218177(-0{,}5) + 0{,}191979(-1/3) + 0{,}578667(0{,}5) + 0{,}252406(-0{,}25)$ | **`3,829796`** |
| **Nekódovaný model (Bod 5)** | $-0{,}164309 + 15{,}871615(0{,}15) + 0{,}006399(40) + 0{,}003693(60) + 0{,}126203(0{,}15 \cdot 60)$ | **`3,829796`** |
| **Rozdiel** | $|\hat{R}_{a,\text{kod}} - \hat{R}_{a,\text{nekod}}|$ | **`0,000000`** *(zhoda na $10^{-15}$)* |

* **Leverage zvoleného bodu:** $h_0 = \mathbf{x}_0^\top (\mathbf{X}^\top \mathbf{X})^{-1} \mathbf{x}_0 = 0{,}026150$ ($t_{kv}(0{,}05;\;59) = 2{,}000995$, $s_e = 0{,}661422\;\mu\text{m}$).
* **95 % IS pre priemernú drsnosť:** **`(3,6158; 4,0438) μm`**
* **95 % PI pre jedno nové meranie:** **`(2,4891; 5,1705) μm`**

> **Slovná interpretácia:** Pri nastavení `LT = 0,15 mm`, `Infill = 40 %`, `Speed = 60 mm/s` model predikuje priemernú drsnosť povrchu **`3,83 μm`** (s 95 % istotou medzi `3,62` a `4,04 μm`). Oba modely (kódovaný aj nekódovaný) dávajú identický výsledok, čím potvrdzujú bezchybnosť transformácie.

---

## 2. Bod 19 — Validácia modelu na 142 nezávislých kontrolných meraniach

### Praktická teória (čo a prečo rátame)
Toto je **skúška ohňom** celého modelu! Na jeho odhad sme použili iba `64` rohových meraní. V súbore `data/03_kontrolne_merania_142.csv` máme odložených **`142` úplne nezávislých vnútorných meraní** (`18` unikátnych vnútorných kombinácií faktorov, ktoré model pri trénovaní nikdy nevidel).

Podľa vzorového príkladu (*nitridové leptanie*, hárok `9 "validacia modelu"`) zostrojíme lineárnu regresiu medzi skutočne nameranými kontrolnými hodnotami $y_{\text{control}}$ a hodnotami predikovanými naším modelom $\hat{y}_{\text{pred}}$:

$$y_{\text{control}} = b_0 + b_1 \cdot \hat{y}_{\text{pred}}$$

Ak model predikuje presne bez systematického posunu a skreslenia mierky, body musia ležať pozdĺž **ideálnej priamky zhody 1:1** ($y = 0 + 1 \cdot \hat{y}$). Preto formálne testujeme **dve nulové hypotézy** ($\alpha = 0{,}05$, $df = 142 - 2 = 140$, $t_{kv} = 1{,}9771$):
1. **Test posunu (biasu):** $H_0: b_0 = 0$ vs. $H_1: b_0 \neq 0$,
2. **Test sklonu (mierky):** $H_0: b_1 = 1$ vs. $H_1: b_1 \neq 1$.

### Súhrnné metriky validácie (`n = 142`)
* **Korelačný koeficient:** $r = \mathbf{0{,}9204}$ ($R^2_{\text{val}} = \mathbf{84{,}72\,\%}$; na priemeroch 18 unikátnych vnútorných bodov až $r = \mathbf{0{,}9936}$!).
* **Chyby predikcie:** $\text{RMSE} = 0{,}7986\;\mu\text{m}$, $\text{MAE} = 0{,}6264\;\mu\text{m}$, priemerná odchýlka (bias) $= +0{,}1155\;\mu\text{m}$ (párový $t$-test: $t = 1{,}736$, $p = 0{,}0847 > 0{,}05$ $\Rightarrow$ priemerná odchýlka nie je štatisticky významná).
* **Validačná regresná priamka:** $y_{\text{control}} = -0{,}2165 + 1{,}0695 \cdot \hat{y}_{\text{pred}}$.

### Formálne $t$-testy zhody 1:1 ($\alpha = 0{,}05$, $df = 140$, $W = (-\infty;\;-1{,}9771\rangle \cup \langle 1{,}9771;\;\infty)$)

| Test | Hypotézy | Odhad | $SE$ | $t_0$ | $p$-hodnota | 95 % interval spoľahlivosti | Rozhodnutie |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Posun ($b_0$)** | $H_0: b_0 = 0$ vs. $H_1: b_0 \neq 0$ | `-0,2165` | `0,1950` | **`-1,1101`** | **`0,2689`** | **`(-0,6021; 0,1691)`** *(obsahuje `0`)* | **Nezamietame $H_0$** ✅ |
| **Sklon ($b_1$)** | $H_0: b_1 = 1$ vs. $H_1: b_1 \neq 1$ | `1,0695` | `0,0384` | **`+1,8093`** | **`0,0726`** | **`(0,9936; 1,1454)`** *(obsahuje `1`)* | **Nezamietame $H_0$** ✅ |

![Validácia modelu na 142 nezávislých kontrolných meraniach](grafy/07_validacia_142_merani.png)
![Grafické riešenie t-testov validácie](grafy/07_validacia_t_testy.png)

> **Slovná interpretácia (Bod 19):** Na hladine významnosti $\alpha = 0{,}05$ **nezamietame ani jednu z nulových hypotéz** ($p = 0{,}2689 > 0{,}05$ pre posun $b_0 = 0$, $p = 0{,}0726 > 0{,}05$ pre sklon $b_1 = 1$; oba 95 % IS obsahujú ideálne hodnoty `0`, resp. `1`). Naš regresný model natrénovaný výlučne na 64 rohoch kocky teda **štatisticky spoľahlivo a bez systematického skreslenia predikuje drsnosť povrchu aj vo vnútri celého experimentálneho priestoru**.

---

## 3. Bod 20 — Optimalizácia nastavenia faktorov

### Praktická teória (čo a prečo rátame)
V praxi FDM 3D tlače chceme zvyčajne dosiahnuť buď:
1. **Najhladší možný povrch** (minimalizácia $R_a$), alebo
2. **Konkrétnu požadovanú drsnosť** (napr. technická požiadavka $R_a = 3{,}0\;\mu\text{m}$) pri **čo najvyššej produktivite** (najvyššej rýchlosti tlače a nižšej spotrebe materiálu).

Keďže všetky tri hlavné efekty aj interakcia `LT × Speed` sú kladné, dosiahnuteľný rozsah predikovanej drsnosti na kocke $\langle -1; +1 \rangle^3$ je **`2,04 μm` až `8,02 μm`**.

| Scenár optimalizácie | Cieľ | Výška vrstvy `LT` ($x_1$) | Hustota `Infill` ($x_2$) | Rýchlosť `Speed` ($x_3$) | Predikované $\hat{R}_a$ |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Globálne minimum** | $\min R_a$ v $\langle -1;+1 \rangle^3$ | `0,100 mm` ($-1$) | `20 %` ($-1$) | `30 mm/s` ($-1$) | **`2,040 μm`** |
| **Scenár A (stredné nast.)** | $R_a = 3{,}00\;\mu\text{m}$ | **`0,120 mm`** ($-0{,}801$) | `50 %` ($0$) | `50 mm/s` ($0$) | **`3,000 μm`** |
| **Scenár B (max. produktivita)** | $R_a = 3{,}00\;\mu\text{m}$, max. rýchlosť | **`0,112 mm`** ($-0{,}876$) | `20 %` ($-1$) | `70 mm/s` ($+1$) | **`3,000 μm`** |
| **Scenár C (50 % výplň, rýchlo)** | $R_a = 3{,}00\;\mu\text{m}$, pevný diel | **`0,105 mm`** ($-0{,}953$) | `50 %` ($0$) | `70 mm/s` ($+1$) | **`3,000 μm`** |

![Vrstevnicový graf optimalizácie drsnosti Ra](grafy/07_optimalizacia_vrstevnice.png)

> **Praktická interpretácia (Bod 20):** Z vrstevnicového grafu vidno, že **kľúčovým gombíkom na dosiahnutie hladkého povrchu je výška vrstvy `LT`** (izočiary sú takmer zvislé). Ak má výtlačok spĺňať požiadavku $R_a \le 3{,}0\;\mu\text{m}$ a zároveň sa má tlačiť rýchlo (`70 mm/s`, `20 %` výplň), stačí nastaviť výšku vrstvy na **`0,11 mm`**. Ak potrebujeme absolútne najhladší povrch (`~2,04 μm`), volíme `LT = 0,10 mm`, `Infill = 20 %`, `Speed = 30 mm/s`.

---

## 4. Bod 21 — Porovnanie softvérových riešení: LibreOffice Calc vs. Python (`NumPy`/`SciPy`)

Celá semestrálna práca bola paralelne vypočítaná v dvoch nezávislých prostrediach: **LibreOffice Calc** (`DoE_PLA_Roughness.ods`) a **Python 3 (`NumPy` / `SciPy` / `Matplotlib`)** (`scripts/01`–`07`).

| Parameter / Štatistika | Bod zadania | LibreOffice Calc | Python (`NumPy`/`SciPy`) | Absolútny rozdiel | Zhoda |
| :--- | :---: | :---: | :---: | :---: | :-: |
| Priemer rohov $\bar{y}_F$ ($\mu\text{m}$) | 1 | `4,776646` | `4,776646` | `0,000000` | ✅ |
| Koeficient $b_1$ (`LT`) | 2–4 | `2,218177` | `2,218177` | `0,000000` | ✅ |
| Koeficient $b_2$ (`Infill`) | 2–4 | `0,191979` | `0,191979` | `0,000000` | ✅ |
| Koeficient $b_3$ (`Speed`) | 2–4 | `0,578667` | `0,578667` | `0,000000` | ✅ |
| Koeficient $b_{13}$ (`LT×Speed`) | 2–4 | `0,252406` | `0,252406` | `0,000000` | ✅ |
| Nekódovaný $B_0$ / $B_1$ / $B_{13}$ | 5 | `-0,164309` / `15,871615` / `0,126203` | `-0,164309` / `15,871615` / `0,126203` | `0,000000` | ✅ |
| $R^2$ / $R^2_{\text{adj}}$ / $R^2_{\text{pred}}$ | 6–8 | `93,00 %` / `92,52 %` / `91,76 %` | `93,00 %` / `92,52 %` / `91,76 %` | `0,00 %` | ✅ |
| `PRESS` (redukovaný) | 8 | `30,371385` | `30,371385` | `0,000000` | ✅ |
| Celkový $F$-test ($F_0$ / $p$) | 9 | `195,876335` / `2,45E-33` | `195,876335` / `2,45E-33` | `0,000000` | ✅ |
| Lack of Fit ($F_0$ / $p$) | 10 | `0,905798` / `0,466215` | `0,905798` / `0,466215` | `0,000000` | ✅ |
| Test krivosti ($F_0$ / $p$) | 11 | `0,169872` / `0,681647` | `0,169872` / `0,681647` | `0,000000` | ✅ |
| $t$-test $b_2$ ($t_0$ / $p$) | 13 | `2,322019` / `0,023703` | `2,322019` / `0,023703` | `0,000000` | ✅ |
| Čiastočný $F$-test $t_2$ ($F_0$ / $p$) | 14 | `5,391772` / `0,023703` | `5,391772` / `0,023703` | `0,000000` | ✅ |
| $t$-test $b_{13}$ ($t_0$ / $p$) | 15 | `3,052894` / `0,003396` | `3,052894` / `0,003396` | `0,000000` | ✅ |
| Hlavné efekty `ef(A, B, C)` | 16 | `4,436354` / `0,383958` / `1,157333` | `4,436354` / `0,383958` / `1,157333` | `0,000000` | ✅ |
| Interakcia `ef(LT×Speed)` | 17 | `0,504812` | `0,504813` | `0,000001` *(zaokr.)* | ✅ |

> **Záver porovnania SW (Bod 21):** Všetky číselné výsledky sa zhodujú na **6 platných cifier** (až na hranicu strojovej presnosti). Výhodou **LibreOffice Calc** je priehľadnosť vzorcov v bunkách a jednoduché interaktívne hranie sa s predikciou či Riešiteľom (*Solver*); výhodou **Pythonu (`SciPy` + `Matplotlib`)** sú špecializované testy normality/homoskedasticity (Shapiro-Wilk, Anderson-Darling, Brown-Forsythe), automatická reprodukovateľnosť a publikačná kvalita grafov (3D CPLOT, Q-Q plot, vrstevnice, grafické riešenia rozdelení).

---

## 5. Návod na zajtra pre LibreOffice Calc — hárok `7_Predikcia_Validacia_Opt`

Premenuj si prázdny `Hárok7` na **`7_Predikcia_Validacia_Opt`** a postupuj v 3 prehľadných blokoch:

### Blok A — Bod 18: Predikcia kódovane vs. nekódovane (`A1:D9`)
1. Zadávané hodnoty v `B2:B4`: `x₁ = 0,15`, `x₂ = 40`, `x₃ = 60`.
2. Kódovanie v `C2:C4` (odkazom na tabuľku stredov a krokov z hárku 1):
   * `C2`: `=(B2-$'1_Data_a_CPLOT'.L4)/$'1_Data_a_CPLOT'.L5` $\rightarrow$ `-0,5`
   * `C3`: `=(B3-$'1_Data_a_CPLOT'.M4)/$'1_Data_a_CPLOT'.M5` $\rightarrow$ `-0,333333`
   * `C4`: `=(B4-$'1_Data_a_CPLOT'.N4)/$'1_Data_a_CPLOT'.N5` $\rightarrow$ `0,5`
3. Predikcia:
   * `B6` (**Kódovaný model**): `=cons_b0 + cons_t1*C2 + const_t2*C3 + const_t3*C4 + const_t13*C2*C4` $\rightarrow$ **`3,829796`**
   * `B7` (**Nekódovaný model**): `=$'2_MNS_Plny_a_Redukovany'.L27 + $'2_MNS_Plny_a_Redukovany'.L28*B2 + $'2_MNS_Plny_a_Redukovany'.L29*B3 + $'2_MNS_Plny_a_Redukovany'.L30*B4 + $'2_MNS_Plny_a_Redukovany'.L31*B2*B4` $\rightarrow$ **`3,829796`**
   * `B8` (**Rozdiel**): `=ABS(B6-B7)` $\rightarrow$ **`0,000000`**

### Blok B — Bod 19: Validácia na 142 kontrolných meraniach (`F1:N143` + súhrn `A12:D23`)
1. Importuj `data/03_kontrolne_merania_142.csv` (oddeľovač `;`) do stĺpcov `F1:N143` (alebo aspoň `t₁, t₂, t₃, y_control` do `F2:I143`).
2. Do vedľajšieho stĺpca **`J2`** napíš predikciu redukovaného modelu a potiahni dole po `J143`:  
   `=cons_b0 + cons_t1*F2 + const_t2*G2 + const_t3*H2 + const_t13*F2*H2`
3. Do bloku **`A13:B17`** zadaj maticový `=LINEST(I2:I143;J2:J143;1;1)` (`Ctrl+Shift+Enter`) — dostaneš:
   * `A13` (`b₁` = **`1,069459`**), `B13` (`b₀` = **`-0,216498`**),
   * `A14` (`SE(b₁)` = `0,038390`), `B14` (`SE(b₀)` = `0,195027`),
   * `A15` (`R²_val` = `0,847168`), `B16` (`df` = `140`).
4. Doplň dva $t$-testy pod to (`A19:D22`):
   * `t_kv`: `=T.INV.2T(0,05;140)` $\rightarrow$ `1,977054`
   * Pre $b_0 = 0$: `t₀ = B13/B14` (`-1,1101`), `p = T.DIST.2T(ABS(t₀);140)` (`0,2689`), 95 % IS `=B13 ± t_kv*B14`.
   * Pre $b_1 = 1$: `t₀ = (A13-1)/A14` (`1,8093`), `p = T.DIST.2T(ABS(t₀);140)` (`0,0726`), 95 % IS `=A13 ± t_kv*A14`.

### Blok C — Bod 20: Optimalizácia cez LibreOffice Calc Riešiteľ (*Nástroje → Riešiteľ / Solver*)
1. Skopíruj si malý blok `A2:C6` (vstupné $x_1, x_2, x_3$ + výstup $\hat{R}_a$) napríklad do `A26:C30`.
2. Otvor **Nástroje → Riešiteľ (Solver)**:
   * **Cieľová bunka:** bunka s $\hat{R}_a$,
   * **Optimalizovať výsledok na:** `Hodnota: 3` (pre cieľ $R_a = 3{,}0\;\mu\text{m}$) alebo `Minimum` (pre najhladší povrch),
   * **Zmenou buniek:** bunky s $x_1$ (prípadne $x_1, x_2, x_3$),
   * **Obmedzujúce podmienky:** `0,1 <= x₁ <= 0,3`, `20 <= x₂ <= 80`, `30 <= x₃ <= 70`.
3. Vlož grafy `grafy/07_validacia_142_merani.png`, `grafy/07_validacia_t_testy.png` a `grafy/07_optimalizacia_vrstevnice.png`.
