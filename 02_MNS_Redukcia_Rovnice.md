# Etapa 2: Odhad MNŠ, redukcia modelu (hierarchickosť) a rovnice (Body 2, 3, 4, 5)

> **Pokryté body zadania:** Bod 2 (2 b), Bod 3 (1 b), Bod 4 (1 b), Bod 5 (2 b)  
> **Vstupné dáta:** `data/01_faktory_2na3_64.csv` ($n = 64$ meraní v 8 rohoch kocky $2^3$, $m = 8$ replikácií na roh)  
> **Reprodukovateľný skript:** `scripts/02_ols_reduction_equations.py`

---

## 1. Bod 2: Odhad koeficientov transformovanej regresnej funkcie MNŠ (2 body)

### Praktická teória — čo vlastne robí metóda najmenších štvorcov (MNŠ)?
Hľadáme rovnicu lineárneho typu s interakciami (v kódovaných jednotkách $t_1, t_2, t_3 \in \langle -1;\; +1 \rangle$):

$$(f_L)_t(t_1, t_2, t_3) = b_0 + b_1 t_1 + b_2 t_2 + b_3 t_3 + b_{12} t_1 t_2 + b_{13} t_1 t_3 + b_{23} t_2 t_3 + b_{123} t_1 t_2 t_3$$

**Metóda najmenších štvorcov (MNŠ / OLS)** nájde také čísla $\hat{b}_0, \hat{b}_1, \dots, \hat{b}_{123}$, aby súčet štvorcov chýb (rezíduí) $SSE = \sum_{i=1}^{64} (y_i - \hat{y}_i)^2$ bol **čo najmenší**.

Všeobecný maticový vzorec MNŠ je $\hat{\mathbf{b}} = (\mathbf{X}^T \mathbf{X})^{-1} \mathbf{X}^T \mathbf{Y}$.  
Pri vyváženom úplnom $2^k$ pláne s $m$ replikáciami je však matica $\mathbf{X}$ **ortogonálna**, takže $\mathbf{X}^T \mathbf{X} = (m \cdot 2^k)\,\mathbf{I} = 64\,\mathbf{I}$, a vzorec sa zjednoduší na presne rovnaký tvar ako vo vzorovom príklade:

$$\hat{\mathbf{b}} = \frac{1}{m \cdot 2^k}\,\mathbf{X}^T \mathbf{Y} = \frac{1}{64}\,\mathbf{X}^T \mathbf{Y}$$

> **Pointa na obhajobu (čo znamenajú čísla $b_j$):**
> * $\hat{b}_0 = 4{,}7766\;\mu\text{m}$ je presne **celkový aritmetický priemer** všetkých 64 rohových meraní.
> * Každý koeficient $\hat{b}_j$ je presne **polovica efektu** daného faktora (pretože $t_j$ ide od $-1$ po $+1$, čo je skok o $2$ jednotky). Napr. zmena výšky vrstvy z `0,1 mm` na `0,3 mm` zvýši drsnosť v priemere o $2 \times 2{,}2182 = 4{,}4364\;\mu\text{m}$!
> * Všetkých 8 koeficientov v plnom modeli má **úplne rovnakú štandardnú chybu** $SE(\hat{b}_j) = \dfrac{s_e}{\sqrt{n}} = \dfrac{0{,}659123}{\sqrt{64}} = 0{,}082390$ (dôsledok vyváženosti a ortogonality).

### Výsledky MNŠ pre plný model $2^3$ ($n = 64$, $df_{\text{chyby}} = 64 - 8 = 56$, $s_e = 0{,}6591\;\mu\text{m}$, $t_{56}^{kv}(0{,}975) = 2{,}0032$)

| Člen modelu | Bodový odhad $\hat{b}$ | Chyba $SE(\hat{b})$ | $t$-štatistika | $p$-hodnota | 95 % IS dolná | 95 % IS horná | Obsahuje IS nulu? | Významný ($\alpha=0{,}05$)? |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |
| **Intercept ($b_0$)** | **4,7766** | 0,0824 | 57,976 | `1,09E-51` | 4,6116 | 4,9417 | NIE | **ÁNO** |
| **$t_1$ (`LT`)** | **2,2182** | 0,0824 | 26,923 | `9,98E-34` | 2,0531 | 2,3832 | NIE | **ÁNO** |
| **$t_2$ (`Infill`)** | **0,1920** | 0,0824 | 2,330 | `0,0234` | 0,0269 | 0,3570 | NIE | **ÁNO** |
| **$t_3$ (`Speed`)** | **0,5787** | 0,0824 | 7,024 | `3,17E-09` | 0,4136 | 0,7437 | NIE | **ÁNO** |
| $t_1 t_2$ | −0,1326 | 0,0824 | −1,609 | `0,1132` | −0,2976 | 0,0325 | ÁNO | **NIE (vylúčiť)** |
| **$t_1 t_3$** | **0,2524** | 0,0824 | 3,064 | `0,0034` | 0,0874 | 0,4175 | NIE | **ÁNO** |
| $t_2 t_3$ | −0,0033 | 0,0824 | −0,040 | `0,9683` | −0,1683 | 0,1618 | ÁNO | **NIE (vylúčiť)** |
| $t_1 t_2 t_3$ | −0,0747 | 0,0824 | −0,906 | `0,3686` | −0,2397 | 0,0904 | ÁNO | **NIE (vylúčiť)** |

*(Kontrola v Pythone: maticový vzorec $\frac{1}{64}\mathbf{X}^T\mathbf{Y}$ a funkcia OLS sa zhodujú s presnosťou $2{,}66 \times 10^{-15}$.)*

---

## 2. Bod 3: Rozhodnutie o vylúčení nevýznamných členov a hierarchickosť (1 bod)

### Praktická teória — čo znamená „hierarchický model“?
* Na hladine významnosti $\alpha = 0{,}05$ je člen štatisticky **nevýznamný**, ak má **$p > 0{,}05$** (ekvivalentne: jeho **95 % interval spoľahlivosti obsahuje nulu**). Takéto členy reprezentujú iba náhodný šum a v modeli zbytočne komplikujú rovnicu.
* **Pravidlo hierarchickosti:** Ak v modeli zostáva významná interakcia (napr. $t_1 t_3$), musíme v modeli **vždy ponechať aj jej hlavné faktory** ($t_1$ aj $t_3$) — aj keby jeden z nich sám osebe nemal $p < 0{,}05$. Prečo? Pretože inak by rovnica pri prevode do pôvodných jednotiek strácala geometrickú zmysluplnosť (posunutie počiatku súradníc by menilo tvar modelu).

### Aplikácia na naše dáta ($\alpha = 0{,}05$)
1. **Štatisticky nevýznamné členy ($p > 0{,}05$, 95 % IS obsahuje 0):**
   * $t_2 t_3$ ($p = 0{,}9683$),
   * $t_1 t_2 t_3$ ($p = 0{,}3686$),
   * $t_1 t_2$ ($p = 0{,}1132$).
2. **Štatisticky významné členy ($p < 0{,}05$, 95 % IS neobsahuje 0):**
   * všetky tri hlavné faktory: **$t_1$** ($p = 9{,}98\times 10^{-34}$), **$t_3$** ($p = 3{,}17\times 10^{-9}$), **$t_2$** ($p = 0{,}0234$),
   * dvojfaktorová interakcia **$t_1 t_3$** ($p = 0{,}0034$).
3. **Overenie hierarchickosti:** Jediná ponechaná interakcia je $t_1 t_3$ a oba jej rodičovské faktory ($t_1$ aj $t_3$) sú v modeli prítomné (a samy osebe vysoko významné). Vylúčením členov $t_1 t_2$, $t_2 t_3$ a $t_1 t_2 t_3$ teda získame **plne hierarchický model**.

---

## 3. Bod 4: Bodový odhad redukovanej transformovanej funkcie (1 bod)

Po vylúčení 3 nevýznamných interakcií **spustíme regresiu nanovo** iba so 4 prediktormi ($t_1, t_2, t_3, t_1 t_3$).

### Čo sa zmenilo a čo ostalo rovnaké? (Častá otázka na obhajobe!)
* **Ostali úplne rovnaké:** bodové odhady koeficientov $\hat{b}_0, \hat{b}_1, \hat{b}_2, \hat{b}_3, \hat{b}_{13}$ — vďaka **ortogonalite** vyváženého plánu $2^3$!
* **Zmenili sa:**
  * stupne voľnosti chyby stúpli z $df = 56$ na **$df = 64 - 5 = 59$** (získali sme 3 stupne voľnosti),
  * $SSE$ stúplo z `24,3288` na `25,8112` (suma štvorcov troch vyhodených členov sa presunula do reziduálnej chyby),
  * preto sa mierne prepočítali $s_e = 0{,}6614\;\mu\text{m}$, $SE(\hat{b}_j) = 0{,}08268$, $t$-štatistiky a $p$-hodnoty.

### Výsledná tabuľka redukovaného modelu ($n = 64$, $df = 59$, $s_e = 0{,}6614\;\mu\text{m}$, $t_{59}^{kv}(0{,}975) = 2{,}0010$)

| Člen | Bodový odhad $\hat{b}$ | Chyba $SE(\hat{b})$ | $t$-štatistika | $p$-hodnota | 95 % IS dolná | 95 % IS horná |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Intercept ($b_0$)** | **4,776646** | 0,082678 | 57,7743 | `1,23E-53` | 4,6112 | 4,9421 |
| **$t_1$ (`LT`)** | **2,218177** | 0,082678 | 26,8292 | `9,42E-35` | 2,0527 | 2,3836 |
| **$t_2$ (`Infill`)** | **0,191979** | 0,082678 | 2,3220 | `0,0237` | 0,0265 | 0,3574 |
| **$t_3$ (`Speed`)** | **0,578667** | 0,082678 | 6,9991 | `2,72E-09` | 0,4132 | 0,7441 |
| **$t_1 t_3$ (`LT × Speed`)** | **0,252406** | 0,082678 | 3,0529 | `0,0034` | 0,0870 | 0,4178 |

### Zápis bodového odhadu transformovanej regresnej funkcie (kódované jednotky)
$$(\hat{f}_L)_t(t_1, t_2, t_3) = 4{,}7766 + 2{,}2182\,t_1 + 0{,}1920\,t_2 + 0{,}5787\,t_3 + 0{,}2524\,t_1 t_3$$

*(S týmto redukovaným modelom pracujeme vo všetkých ďalších bodoch zadania.)*

---

## 4. Bod 5: Rovnica pôvodnej regresnej funkcie v nekódovaných jednotkách (2 body)

### Praktická teória — prečo prevádzame rovnicu späť?
* **Kódovaná rovnica** slúži na štatistické testy a porovnanie sily efektov (vidíme hneď, že $t_1$ s koeficientom `+2,22` je 4× silnejší ako $t_3$ s `+0,58` a 11× silnejší ako $t_2$ s `+0,19`).
* **Nekódovaná (pôvodná) rovnica** slúži pre technika v dielni — dosadí priamo `LT` v `mm`, `Infill` v `%` a `Speed` v `mm/s` a rovno dostane predikovanú drsnosť $R_a$ v $\mu\text{m}$.

### Postup spätného dosadenia (algebra krok za krokom)
Dosadíme transformačné vzťahy $t_1 = \dfrac{x_1 - 0{,}2}{0{,}1}$, $t_2 = \dfrac{x_2 - 50}{30}$, $t_3 = \dfrac{x_3 - 50}{20}$ do kódovanej rovnice:

$$\hat{f}_L(x_1, x_2, x_3) = 4{,}776646 + 2{,}218177\,\frac{x_1 - 0{,}2}{0{,}1} + 0{,}191979\,\frac{x_2 - 50}{30} + 0{,}578667\,\frac{x_3 - 50}{20} + 0{,}252406\,\frac{x_1 - 0{,}2}{0{,}1}\cdot\frac{x_3 - 50}{20}$$

Roznásobíme a zlúčime rovnaké členy:
* **Člen pri $x_1 x_3$:**  
  $B_{13} = \dfrac{b_{13}}{\lambda_1 \lambda_3} = \dfrac{0{,}252406}{0{,}1 \times 20} = \mathbf{0{,}126203}$
* **Člen pri $x_1$:**  
  $B_1 = \dfrac{b_1}{\lambda_1} - \dfrac{b_{13}\,s_3}{\lambda_1 \lambda_3} = \dfrac{2{,}218177}{0{,}1} - 0{,}126203 \times 50 = 22{,}18177 - 6{,}31016 = \mathbf{15{,}871615}$
* **Člen pri $x_2$:**  
  $B_2 = \dfrac{b_2}{\lambda_2} = \dfrac{0{,}191979}{30} = \mathbf{0{,}006399}$
* **Člen pri $x_3$:**  
  $B_3 = \dfrac{b_3}{\lambda_3} - \dfrac{b_{13}\,s_1}{\lambda_1 \lambda_3} = \dfrac{0{,}578667}{20} - 0{,}126203 \times 0{,}2 = 0{,}028933 - 0{,}025241 = \mathbf{0{,}003693}$
* **Konštanta $B_0$:**  
  $B_0 = b_0 - b_1\dfrac{s_1}{\lambda_1} - b_2\dfrac{s_2}{\lambda_2} - b_3\dfrac{s_3}{\lambda_3} + b_{13}\dfrac{s_1 s_3}{\lambda_1 \lambda_3}$  
  $B_0 = 4{,}776646 - 4{,}436354 - 0{,}319965 - 1{,}446667 + 1{,}262031 = \mathbf{-0{,}164309}$

### Výsledná rovnica v pôvodných (nekódovaných) jednotkách
$$\hat{R}_a(x_1, x_2, x_3) = -0{,}1643 + 15{,}8716\,x_1 + 0{,}00640\,x_2 + 0{,}00369\,x_3 + 0{,}12620\,x_1 x_3$$

### Skúška správnosti prevodu (dosadenie do oboch rovníc)
| Kontrolný bod | Pôvodné jednotky $(x_1;\; x_2;\; x_3)$ | Kódované $(t_1;\; t_2;\; t_3)$ | Kódovaná rovnica | Pôvodná rovnica | Rozdiel |
| :--- | :---: | :---: | ---: | ---: | ---: |
| Roh `(1)` | `(0,1; 20; 30)` | `(-1; -1; -1)` | `2,040229 μm` | `2,040229 μm` | `0,000000` |
| Stred `CP` | `(0,2; 50; 50)` | `(0; 0; 0)` | `4,776646 μm` | `4,776646 μm` | `0,000000` |
| Roh `abc` | `(0,3; 80; 70)` | `(+1; +1; +1)` | `8,017875 μm` | `8,017875 μm` | `0,000000` |

---

## 5. Ako si Etapu 2 zapísať do LibreOffice Calc (`DoE_PLA_Roughness.ods`)

1. **Vytvor nový hárok `2_MNS_Plny_a_Redukovany`**:
   * V stĺpcoch `A:H` priprav maticu plánu **plného modelu** pre 64 rohových meraní (`1`, `t₁`, `t₂`, `t₃`, `t₁t₂`, `t₁t₃`, `t₂t₃`, `t₁t₂t₃`) a v stĺpci `I` odozvu `y` (odkazom z `1_Data_a_CPLOT`).
   * **Maticový odhad (Bod 2):** označ 8 buniek pod sebou a zadaj maticový vzorec (`Ctrl+Shift+Enter`):  
     `=MMULT(TRANSPOSE(A2:H65); I2:I65) / 64`
   * **Regresia plného modelu (`LINEST`):** označ oblasť `8 stĺpcov × 5 riadkov` a zadaj (`Ctrl+Shift+Enter`):  
     `=LINEST(I2:I65; B2:H65; 1; 1)` *(pozor: `LINEST` vracia koeficienty v obrátenom poradí sprava doľava, Intercept `b₀` je vpravo!)*
   * Pod výstup `LINEST` dopíš riadky:
     * `t-stat` = `=b / SE`
     * `p-hodnota` = `=T.DIST.2T(ABS(t); 56)`
     * `95% IS dolná` = `=b - T.INV.2T(0,05; 56)*SE`
     * `95% IS horná` = `=b + T.INV.2T(0,05; 56)*SE`
     * `Významný` = `=IF(p < 0,05; "ÁNO"; "NIE")`
2. **Redukovaný model (Bod 4):** vedľa skopíruj súvislú oblasť len 4 ponechaných prediktorov (`t₁`, `t₂`, `t₃`, `t₁t₃`) a spusti druhýkrát `=LINEST(y; X_red; 1; 1)` (tentokrát s `df = 59`).
3. **Nekódovaná rovnica (Bod 5):** pod redukovanú tabuľku daj 5 vzorcov pre `B₀, B₁, B₂, B₃, B₁₃` presne podľa sekcie 4 vyššie (odkazom na `b` a na stredy `s` / kroky `λ` z 1. hárku) — potom bude celý zošit 100 % dynamický!
