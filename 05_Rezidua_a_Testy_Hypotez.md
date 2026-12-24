# Etapa 5: Analýza rezíduí, $t$-test faktora, $F$-test príspevku a $t$-test interakcie (Body 12, 13, 14, 15)

> **Pokryté body zadania:** Bod 12 (2 b), Bod 13 (3 b), Bod 14 (3 b), Bod 15 (3 b)  
> **Zvolená hladina významnosti:** $\alpha = 0{,}05$  
> **Reprodukovateľný skript:** `scripts/05_residuals_and_tests.py`

---

## 1. Bod 12: Analýza rezíduí — graficky aj testami (2 body)

### Praktická teória — prečo musíme kontrolovať rezíduá?
Regresný model a všetky $t$/$F$-testy predpokladajú, že **rezíduá** $e_i = y_i - \hat{y}_i$ sú len čistý náhodný šum, ktorý spĺňa 3 podmienky (* Gauss-Markovove predpoklady + normalita *):
1. **Normalita:** rezíduá majú približne normálne rozdelenie $N(0;\; \sigma^2)$ (kontrolujeme Q-Q grafom, histogramom a testami normality).
2. **Homoskedasticita (konštantný rozptyl):** veľkosť chýb je rovnaká pre malé aj veľké hodnoty $\hat{y}$ — žiadny „lievik“ v grafe *Rezíduá vs. predikované* (kontrolujeme Brown-Forsythe / Bartlettovým testom).
3. **Nezávislosť (bez autokorelácie):** chyba jedného merania nesúvisí s chybou predchádzajúceho (kontrolujeme grafom *Rezíduá vs. poradie* a Durbin-Watsonovou štatistikou).
4. **Bez odľahlých hodnôt (*outliers*):** štandardizované rezíduá $s_{rez,i} = \dfrac{e_i}{s_e\sqrt{1 - h_{ii}}}$ by nemali presahovať $\pm 3$.

### Grafická analýza rezíduí
![Grafická diagnostika rezíduí](./grafy/05_diagnostika_rezidui.png)

### Štatistické testy predpokladov ($\alpha = 0{,}05$)

| Testovaný predpoklad | Použitý test | $H_0$ | Test. štatistika | $p$-hodnota / hranica | Záver |
| :--- | :--- | :--- | ---: | ---: | :---: |
| **Normalita** | **Shapiro-Wilk** *(odporúčaný pre $n \le 50\text{–}100$)* | Rezíduá pochádzajú z $N(0; \sigma^2)$ | $W = 0{,}9829$ | **`p = 0,5189`** | ✅ **Prijímame $H_0$** |
| **Normalita** | Anderson-Darling | Rezíduá pochádzajú z $N(0; \sigma^2)$ | $A^2 = 0{,}4445$ | $A^2_{kv} = 0{,}7450$ | ✅ **Prijímame $H_0$** |
| **Normalita** | Kolmogorov-Smirnov | Rezíduá pochádzajú z $N(0; \sigma^2)$ | $D = 0{,}0821$ | **`p = 0,7503`** | ✅ **Prijímame $H_0$** |
| **Homoskedasticita** | **Brown-Forsythe** (Levene, medián) | Rozptyly v 8 rohoch sú zhodné | $F = 0{,}9882$ | **`p = 0,4493`** | ✅ **Prijímame $H_0$** |
| **Homoskedasticita** | Bartlettov test | Rozptyly v 8 rohoch sú zhodné | $\chi^2 = 9{,}2043$ | **`p = 0,2383`** | ✅ **Prijímame $H_0$** |
| **Nezávislosť** | Durbin-Watson (`Sample_No`) | Žiadna autokorelácia (`DW ≈ 2`) | $DW = 1{,}4191$ | $r_1 = 0{,}287$ ($p = 0{,}023$) | ⚠️ Mierny posun sérií |

### Úprimná interpretácia (skvelý bod na obhajobu!)
> * **Normalita je jednoznačne splnená** — v Q-Q grafe ležia body tesne na diagonálnej priamke ($r = 0{,}992$) a všetky tri testy normality majú $p \gg 0{,}05$ (Shapiro-Wilk $p = 0{,}519$).
> * **Homoskedasticita je splnená** — v grafe *Rezíduá vs. predikované* je rozptyl rovnomerný bez lievikovitého tvaru (Brown-Forsythe $p = 0{,}449$, Bartlett $p = 0{,}238$).
> * **Žiadne extrémne odľahlé hodnoty** — štandardizované rezíduá sa pohybujú od **`−2,20`** do **`+2,52`** (`0` bodov nad `±3σ`, len `4` z `64` = `6,2 %` mierne nad `±2σ`, čo presne zodpovedá očakávaným `~5 %` z normálneho rozdelenia).
> * **Poznámka k Durbin-Watsonovi (`DW = 1,42`):** Mierna kladná autokorelácia podľa `Sample_No` vzniká tým, že autori publikovaného datasetu netlačili vzorky v náhodnom poradí, ale **po dvoch výrobných sériách** (`Sample_No ≤ 81`: priemer rezíduí **`−0,135 μm`**; `Sample_No > 81`: priemer rezíduí **`+0,081 μm`** — zrejme drobný posun medzi tlačiarenskými sériami alebo vzormi výplne). Pri vlastnom experimente sa tomu predchádza náhodným poradím behov (*randomizáciou*).

---

## Grafické riešenie testov hypotéz a 95 % IS (Body 13, 14, 15)

![Grafické riešenie testov hypotéz a 95 % IS](./grafy/05_testy_t_F_b2_b13.png)

> **Prečo sme pre Body 13 a 14 vybrali práve faktor $t_2$ (`Infill Density`)?**  
> Zadanie umožňuje vybrať si ľubovoľný faktor. Faktor $t_2$ má najmenší (ale stále jasne štatisticky významný!) vplyv zo všetkých troch faktorov ($t_0 = 2{,}322$, $p = 0{,}0237$), takže na grafe hustoty krásne vidieť všetky tri prvky naraz — krivku rozdelenia, červenú kritickú oblasť $W$ aj zelenú realizáciu $t_0 / F_0$. Navyše výber **rovnakého faktora** pre Bod 13 a Bod 14 priamo demonštruje teoretickú identitu **$F_0 = t_0^2$**!

---

## 2. Bod 13: $t$-test nulovosti regresného koeficientu vybraného faktora $t_2$ (`Infill Density`) (3 body)

### Praktická teória
$t$-test overuje, či samostatný účinok vybraného faktora ($t_2$) v transformovanom modeli nie je iba náhodný šum (t.j. či skutočný populačný koeficient $\beta_2$ nie je rovný nule):

$$t(b_2) = \frac{\hat{b}_2}{SE(\hat{b}_2)} \sim t(n - k - 1) = t(59)$$

### Formulácia hypotéz ($\alpha = 0{,}05$)
* **$H_0$:** $\beta_2 = 0$ *(samostatný vplyv faktora hustota výplne `Infill Density` na drsnosť povrchu $R_a$ nie je štatisticky významný)*
* **$H_1$:** $\beta_2 \ne 0$ *(samostatný vplyv faktora hustota výplne `Infill Density` na drsnosť povrchu $R_a$ je štatisticky významný)*

### Údaje z redukovaného modelu (`2_MNS_Plny_a_Redukovany`, $n = 64$, $df = 59$)
* $\hat{b}_2 = \mathbf{0{,}191979}\;\mu\text{m}$
* $SE(\hat{b}_2) = \mathbf{0{,}082678}\;\mu\text{m}$
* $t_0(b_2) = \dfrac{0{,}191979}{0{,}082678} = \mathbf{2{,}322019}$

### Vyhodnotenie všetkými 3 spôsobmi
1. **Cez kritickú oblasť:**  
   $t_{59}^{kv}(0{,}975) = \text{T.INV}(0{,}975;\; 59) = \mathbf{2{,}0010}$  
   Obojstranná kritická oblasť: $W = (-\infty;\; -2{,}0010\rangle \cup \langle 2{,}0010;\; \infty)$  
   Keďže $|t_0| = 2{,}3220 > 2{,}0010$, teda **$t_0 \in W$**, **zamietame $H_0$** a prijímame $H_1$.
2. **Cez $p$-hodnotu:**  
   $p = \text{T.DIST.2T}(2{,}322019;\; 59) = \mathbf{0{,}023703} < 0{,}05 = \alpha$  
   Preto **zamietame $H_0$** a prijímame $H_1$.
3. **Cez 95 % interval spoľahlivosti:**  
   $\Delta = SE(\hat{b}_2) \cdot t_{59}^{kv}(0{,}975) = 0{,}082678 \times 2{,}000995 = \mathbf{0{,}165438}$  
   $95\,\%\;\text{IS}(\beta_2) = (0{,}191979 - 0{,}165438;\; 0{,}191979 + 0{,}165438) = \mathbf{(0{,}0265;\; 0{,}3574)}$  
   Keďže **`0 ∉ (0,0265; 0,3574)`**, **zamietame $H_0$** a prijímame $H_1$.

*(Grafické riešenie: ľavý horný a ľavý dolný panel obrázku vyššie.)*

### Slovná interpretácia
> Na hladine významnosti $\alpha = 0{,}05$ je samostatný vplyv **hustoty výplne (`Infill Density`)** na drsnosť povrchu $R_a$ **štatisticky významný**. Zvýšenie hustoty výplne z `20 %` na `80 %` spôsobí v priemere nárast drsnosti o $2 \times 0{,}192 = \mathbf{0{,}384\;\mu\text{m}}$ (čo je síce štatisticky preukázané, no prakticky takmer 12× menší vplyv ako výška vrstvy).

---

## 3. Bod 14: $F$-test dodatočného príspevku vybraného faktora $t_2$ (`Infill Density`) (3 body)

### Praktická teória
Čiastočný $F$-test sa pýta: **„Ak už v modeli máme `LT`, `Speed` a `LT × Speed`, o koľko sa zlepší vysvetlená variabilita $SSR$, keď tam pridáme ešte `Infill Density`?“**  
Test je **pravostranný** (chceme, aby dodatočný príspevok bol čo najväčší):

$$F_0(t_2) = \frac{\bigl(SSR_{\text{s } t_2} - SSR_{\text{bez } t_2}\bigr) / 1}{SSE_{\text{s } t_2} / (n - k - 1)} \sim F(1;\; 59)$$

### Formulácia hypotéz ($\alpha = 0{,}05$)
* **$H_0$:** Dodatočný príspevok faktora $t_2$ (`Infill Density`) na vysvetlenie variability drsnosti $R_a$ **nie je štatisticky významný** (za predpokladu, že model už obsahuje $t_1, t_3, t_1 t_3$).
* **$H_1$:** Dodatočný príspevok faktora $t_2$ (`Infill Density`) na vysvetlenie variability drsnosti $R_a$ **je štatisticky významný**.

### Výpočet
* $SSR_{\text{s } t_2}$ (model $b_0, t_1, t_2, t_3, t_1 t_3$) $= \mathbf{342{,}766694}$
* $SSR_{\text{bez } t_2}$ (model $b_0, t_1, t_3, t_1 t_3$) $= \mathbf{340{,}407910}$
* Dodatočný príspevok: $\Delta SSR(t_2) = 342{,}766694 - 340{,}407910 = \mathbf{2{,}358784}$ ($df = 1$)
* $SSE_{\text{s } t_2} = 25{,}811228$, $df = 59$, $MS_E = 0{,}437478$
* $$F_0(t_2) = \frac{2{,}358784 / 1}{0{,}437478} = \mathbf{5{,}391772}$$

> **Učebnicová kontrola zhody Bodu 13 a Bodu 14:**  
> $$\bigl[t_0(b_2)\bigr]^2 = (2{,}322019)^2 = \mathbf{5{,}391772} = F_0(t_2)$$
> Pri jednom pridávanom prediktore ($df_1 = 1$) majú $t$-test aj čiastočný $F$-test **na 15 desatinných miest rovnakú $p$-hodnotu (`0,023703`)**!

### Vyhodnotenie
1. **Cez kritickú oblasť:**  
   $F_{(1;\;59)}^{kv}(0{,}95) = \text{F.INV}(0{,}95;\; 1;\; 59) = \mathbf{4{,}0040} \implies W = \langle 4{,}0040;\; \infty)$  
   Keďže **$F_0 = 5{,}3918 \in W$**, **zamietame $H_0$** a prijímame $H_1$.
2. **Cez $p$-hodnotu:**  
   $p = \text{F.DIST.RT}(5{,}391772;\; 1;\; 59) = \mathbf{0{,}023703} < 0{,}05 = \alpha$  
   Preto **zamietame $H_0$** a prijímame $H_1$.
3. **Grafické riešenie:** Stredný horný a stredný dolný panel obrázku vyššie.

### Slovná interpretácia
> Na hladine významnosti $\alpha = 0{,}05$ možno za predpokladu, že model už obsahuje faktory `LT`, `Speed` a interakciu `LT × Speed`, považovať dodatočný príspevok faktora **`Infill Density`** za **štatisticky významný**. Záver je totožný s výsledkom $t$-testu z Bodu 13.

---

## 4. Bod 15: $t$-test nulovosti koeficientu vybranej interakcie $t_{13}$ (`LT × Speed`) (3 body)

### Praktická teória
Overujeme, či vzájomné pôsobenie výšky vrstvy (`LT`) a rýchlosti tlače (`Speed`) je štatisticky významné — t.j. či účinok rýchlosti tlače na drsnosť **závisí od toho, akú výšku vrstvy máme práve nastavenú**:

$$t(b_{13}) = \frac{\hat{b}_{13}}{SE(\hat{b}_{13})} \sim t(59)$$

### Formulácia hypotéz ($\alpha = 0{,}05$)
* **$H_0$:** $\beta_{13} = 0$ *(interakcia medzi výškou vrstvy `LT` a rýchlosťou tlače `Speed` nie je štatisticky významná)*
* **$H_1$:** $\beta_{13} \ne 0$ *(interakcia medzi výškou vrstvy `LT` a rýchlosťou tlače `Speed` je štatisticky významná)*

### Výpočet
* $\hat{b}_{13} = \mathbf{0{,}252406}\;\mu\text{m}$, $SE(\hat{b}_{13}) = \mathbf{0{,}082678}\;\mu\text{m}$
* $t_0(b_{13}) = \dfrac{0{,}252406}{0{,}082678} = \mathbf{3{,}052894}$

### Vyhodnotenie všetkými 3 spôsobmi
1. **Cez kritickú oblasť:**  
   $W = (-\infty;\; -2{,}0010\rangle \cup \langle 2{,}0010;\; \infty)$  
   Keďže $|t_0| = 3{,}0529 > 2{,}0010$, teda **$t_0 \in W$**, **zamietame $H_0$** a prijímame $H_1$.
2. **Cez $p$-hodnotu:**  
   $p = \text{T.DIST.2T}(3{,}052894;\; 59) = \mathbf{0{,}003396} < 0{,}05 = \alpha$  
   Preto **zamietame $H_0$** a prijímame $H_1$.
3. **Cez 95 % interval spoľahlivosti:**  
   $95\,\%\;\text{IS}(\beta_{13}) = 0{,}252406 \pm 0{,}165438 = \mathbf{(0{,}0870;\; 0{,}4178)}$  
   Keďže **`0 ∉ (0,0870; 0,4178)`**, **zamietame $H_0$** a prijímame $H_1$.

*(Grafické riešenie: pravý horný a pravý dolný panel obrázku vyššie.)*

### Slovná interpretácia
> Na hladine významnosti $\alpha = 0{,}05$ je kladná interakcia **`LT × Speed`** **štatisticky významná** ($p = 0{,}0034$). Fyzikálne to znamená, že **zvýšenie rýchlosti tlače zhoršuje drsnosť povrchu výrazne viac pri hrubšej vrstve (`0,3 mm`) než pri tenkej vrstve (`0,1 mm`)** (preto bude graf interakcie v Etape 6 jasne rôznobežný).

---

## 5. Rýchly prehľad pre doplnenie hárku `5_Rezidua_a_Testy` v LibreOffice Calc
1. **Stĺpce `A:E` (64 riadkov pre rezíduá):** `Beh`, `y_Ra`, `ŷ`, `e` (odkazom na `$'3_Kvalita_R2_PRESS'.A2:D65`), a štandardizované rezíduum `srez`:  
   `=D2 / ($'3_Kvalita_R2_PRESS'.$K$8 * SQRT(1 - $'3_Kvalita_R2_PRESS'.E2))`
2. **Blok pre Body 13, 14, 15 (vpravo od `G1`):**
   * `Bod 13 (b₂)`: priamo odkaz na bunky `N15:N23` z `$'2_MNS_Plny_a_Redukovany'` (`t₀ = 2,3220`, `p = 0,0237`, `95% IS = (0,0265; 0,3574)`).
   * `Bod 14 (F₀ príspevku t₂)`: `SSR(s t₂) = $'4_ANOVA_LOF_Krivost'.C2` (`342,7667`), `SSR(bez t₂)` cez `=INDEX(LINEST(yRa_full; X_bez_t2; 1; 1); 5; 1)` (`340,4079`), `ΔSSR = 2,3588`, `F₀ = ΔSSR / MS_E` (`5,3918`), `F_kv = F.INV(0,95;1;59)` (`4,0040`), `p = F.DIST.RT(F₀;1;59)` (`0,0237`).
   * `Bod 15 (b₁₃)`: priamo odkaz na bunky `L15:L23` z `$'2_MNS_Plny_a_Redukovany'` (`t₀ = 3,0529`, `p = 0,0034`, `95% IS = (0,0870; 0,4178)`).
3. Vlož pod tabuľky oba obrázky: `grafy/05_diagnostika_rezidui.png` a `grafy/05_testy_t_F_b2_b13.png` (Calc sám nemá Shapiro-Wilk, Anderson-Darling ani Q-Q plot — preto sa do práce prikladajú z Pythonu / Minitabu rovnako ako vo vzorovom príklade!).

### Stav kontroly v `DoE_PLA_Roughness.ods` (`5_Rezidua_a_Testy`)
* `A1:E65` (rezíduá + `srez`), `G1:I11` (Body 13 a 15), matica `L1:N65` (`t₁, t₃, t₁₃`) aj `H16:H19`, `H21`, `H23` sú **100 % správne** (`H17 = 340,407910`, `H18 = 2,358784`).
* Po pauze ešte opraviť 2 bunky v Bode 14:
  * **`H20`** (`F₀`): zmeniť na **`=H18/H19`** $\rightarrow$ `5,391772` (= `H23`)
  * **`H22`** (`P-hodnota`): zmeniť na **`=F.DIST.RT(H20;1;cons_df_red)`** $\rightarrow$ `0,023703`
