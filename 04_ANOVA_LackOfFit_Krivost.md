# Etapa 4: Celkový $F$-test, test Lack of Fit a test krivosti (Body 9, 10, 11)

> **Pokryté body zadania:** Bod 9 (3 b), Bod 10 (3 b), Bod 11 (3 b)  
> **Zvolená hladina významnosti:** $\alpha = 0{,}05$ pri všetkých troch testoch  
> **Reprodukovateľný skript:** `scripts/04_anova_lof_curvature.py`  
> **Poznámka k formátu:** Pri každom teste uvádzame $H_0$, $H_1$, testovaciu štatistiku, vyhodnotenie cez **kritickú oblasť $W$** aj cez **$p$-hodnotu**, **grafické riešenie** a **slovnú interpretáciu** (presne podľa požiadavky v zadaní).

---

## Grafické riešenie všetkých troch $F$-testov

![Grafické riešenie Fisherových F-testov](./grafy/04_F_testy_graficke_riesenie.png)

> **Čo je dôležité vedieť o intervaloch spoľahlivosti pri $F$-testoch (na obhajobu!):**  
> Všetky tri $F$-testy sú **jednostranné (pravostranné)** — merajú pomer dvoch rozptylov ($F \ge 0$), kde malé hodnoty svedčia v prospech $H_0$ a veľké hodnoty v prospech $H_1$. Klasický obojstranný interval spoľahlivosti pre jednotlivý koeficient sa tu nepoužíva; preto vyhodnocujeme hypotézu dvoma ekvivalentnými spôsobmi: **cez kritickú oblasť $W$** a **cez $p$-hodnotu** spolu s grafickým znázornením hustoty rozdelenia $F(df_1;\; df_2)$.

---

## 1. Bod 9: Celkový $F$-test štatistickej významnosti regresného modelu (3 body)

### Praktická teória
Celkový $F$-test odpovedá na základnú otázku: **„Má náš regresný model vôbec zmysel, alebo vysvetľuje len náhodný šum?“**  
Porovnáva **priemernú variabilitu vysvetlenú modelom ($MS_R$)** s **priemernou nevysvetlenou chybou ($MS_E$)**:

$$F = \frac{SSR / k}{SSE / (n - k - 1)} = \frac{MS_R}{MS_E} \sim F(k;\; n - k - 1)$$

### Formulácia hypotéz ($\alpha = 0{,}05$)
* **$H_0$:** $\beta_1 = \beta_2 = \beta_3 = \beta_{13} = 0$ *(regresný model ako celok nie je štatisticky významný — žiadny z ponechaných členov nemá vplyv na $R_a$)*
* **$H_1$:** Aspoň jeden z koeficientov $\beta_j \ne 0$ *(regresný model je ako celok štatisticky významný)*

### Tabuľka ANOVA (redukovaný model, $n = 64$ rohových meraní)
| Zdroj variability | $df$ | Suma štvorcov $SS$ | Priemerný štvorec $MS$ | $F_0$ | $F_{kv}$ ($\alpha=0{,}05$) | $p$-hodnota |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| **Model (Regresia)** | `4` | `342,7667` | `85,6917` | **`195,8763`** | **`2,5279`** | **`2,45E-33`** |
| **Chyba (Rezíduá)** | `59` | `25,8112` | `0,4375` | — | — | — |
| **Celkovo** | `63` | `368,5779` | — | — | — | — |

### Vyhodnotenie
1. **Cez kritickú oblasť:**  
   Kritická hodnota: $F_{(4;\;59)}^{kv}(0{,}95) = \text{F.INV}(0{,}95;\; 4;\; 59) = \mathbf{2{,}5279}$  
   Kritická oblasť: $W = \langle 2{,}5279;\; \infty)$  
   Keďže realizácia **$F_0 = 195{,}8763 \in W$** (leží hlboko v kritickej oblasti vpravo), **zamietame $H_0$** a prijímame $H_1$.
2. **Cez $p$-hodnotu:**  
   $p = 1 - \text{F.DIST}(195{,}8763;\; 4;\; 59;\; 1) = \text{F.DIST.RT}(195{,}8763;\; 4;\; 59) = \mathbf{2{,}45 \times 10^{-33}} \ll 0{,}05 = \alpha$  
   Preto **zamietame $H_0$** a prijímame $H_1$.
3. **Grafické riešenie:** Ľavý panel obrázku vyššie — šípka ukazuje, že $F_0 = 195{,}88$ leží extrémne ďaleko vpravo v červenej kritickej oblasti $W$.

### Slovná interpretácia
> Na hladine významnosti $\alpha = 0{,}05$ je redukovaný regresný model **vysoko štatisticky významný ako celok**. Zvolené procesné parametre tlače (`LT`, `Infill`, `Speed` a interakcia `LT × Speed`) vysvetľujú skutočný fyzikálny vplyv na drsnosť povrchu $R_a$, nie náhodný šum.

---

## 2. Rozklad čistej chyby (*Pure Error*) — spoločný základ pre Body 10 a 11

### Praktická teória
Aby sme zistili, či model „nekriví“ skutočné dáta, rozdelíme celkovú reziduálnu chybu $SSE$ na dve nezávislé zložky:

$$SSE = SS_{PE} + SS_{LOF}$$

* **Čistá chyba ($SS_{PE}$, *Pure Error*):** rozptyl medzi **opakovanými meraniami v tom istom bode** experimentu. Za túto chybu model nemôže — to je prirodzená nepresnosť tlačiarne a merania!
* **Nedostatočné prispôsobenie ($SS_{LOF}$, *Lack of Fit*):** odchýlka priemerov jednotlivých bodov od predikovanej regresnej plochy. Toto je časť chyby, za ktorú *môže* neúplný alebo nesprávny tvar modelu (chýbajúce interakcie alebo zakrivenie).

### Tabuľka čistej chyby (8 rohov × 8 + centrový bod × 7, spolu $n = 71$)
| Bod experimentu | $(t_1;\; t_2;\; t_3)$ | Počet $n_i$ | $df_i = n_i - 1$ | Priemer $\bar{y}_i$ ($\mu\text{m}$) | $SS_{PE,i} = \sum (y_{ij} - \bar{y}_i)^2$ |
| :---: | :---: | :---: | :---: | ---: | ---: |
| `(1)` | `(-1; -1; -1)` | 8 | 7 | 1,9790 | 2,1522 |
| `a` | `(+1; -1; -1)` | 8 | 7 | 6,0264 | 2,0732 |
| `b` | `(-1; +1; -1)` | 8 | 7 | 2,4854 | 3,8020 |
| `ab` | `(+1; +1; -1)` | 8 | 7 | 6,3011 | 4,0445 |
| `c` | `(-1; -1; +1)` | 8 | 7 | 2,4888 | 1,4729 |
| `ac` | `(+1; -1; +1)` | 8 | 7 | 7,8445 | 6,9091 |
| `bc` | `(-1; +1; +1)` | 8 | 7 | 3,2807 | 0,8736 |
| `abc` | `(+1; +1; +1)` | 8 | 7 | 7,8073 | 3,0014 |
| **CP (stred)** | `(0; 0; 0)` | 7 | 6 | 4,6691 | 2,2865 |
| **Spolu (rohy + CP)** | — | **71** | **$df_{PE} = 62$** | — | **$SS_{PE} = 26{,}6153$** |

$$MS_{PE} = \frac{SS_{PE}}{df_{PE}} = \frac{26{,}615281}{62} = \mathbf{0{,}429279}$$

*(Všimni si skvelú kontrolu: súčet $SS_{PE}$ iba z 8 rohov je `24,3288` — to je presne $SSE$ nášho plného $2^3$ modelu z Etapy 2!)*

---

## 3. Bod 10: Test kvality modelu *Lack of Fit* (3 body)

### Praktická teória
Test *Lack of Fit* porovnáva, či je systematická chyba modelu ($MS_{LOF}$) výrazne väčšia než prirodzená náhodná chyba merania ($MS_{PE}$):

$$F = \frac{SS_{LOF} / df_{LOF}}{SS_{PE} / df_{PE}} = \frac{MS_{LOF}}{MS_{PE}} \sim F(df_{LOF};\; df_{PE})$$

Pre náš redukovaný model (s $p = 5$ parametrami: $b_0, b_1, b_2, b_3, b_{13}$) odhadnutý na všetkých $n = 71$ bodoch (64 rohových + 7 centrových):
* $SSE_{71} = 28{,}1706$, $df_{E,71} = 71 - 5 = 66$
* $SS_{LOF} = SSE_{71} - SS_{PE} = 28{,}1706 - 26{,}6153 = \mathbf{1{,}5554}$
* $df_{LOF} = df_{E,71} - df_{PE} = 66 - 62 = \mathbf{4}$ *(presne: 3 vyhodené interakcie + 1 stupeň voľnosti pre krivosť!)*

### Formulácia hypotéz ($\alpha = 0{,}05$)
* **$H_0$:** Regresný model **nie je nedostatočný** (*No Lack of Fit* — t.j. $\sigma^2_{LOF} = \sigma^2_{PE}$, lineárny model s interakciou $t_1 t_3$ adekvátne vystihuje dáta).
* **$H_1$:** Regresný model **je nedostatočný** (*Lack of Fit* — t.j. $\sigma^2_{LOF} > \sigma^2_{PE}$, v dátach zostal nevysvetlený systematický vzor).

### Rozšírená tabuľka ANOVA (s rozkladom Lack of Fit, $n = 71$)
| Zdroj variability | $df$ | Suma štvorcov $SS$ | Priemerný štvorec $MS$ | $F_0$ | $F_{kv}$ ($\alpha=0{,}05$) | $p$-hodnota |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| Model (Regresia) | `4` | `342,7667` | `85,6917` | `200,7639` | — | — |
| Reziduá celkom ($SSE_{71}$) | `66` | `28,1706` | `0,4268` | — | — | — |
| **↳ Lack of Fit ($SS_{LOF}$)** | **`4`** | **`1,5554`** | **`0,3888`** | **`0,9058`** | **`2,5201`** | **`0,4662`** |
| **↳ Pure Error ($SS_{PE}$)** | **`62`** | **`26,6153`** | **`0,4293`** | — | — | — |

### Vyhodnotenie
1. **Cez kritickú oblasť:**  
   $F_{(4;\;62)}^{kv}(0{,}95) = \text{F.INV}(0{,}95;\; 4;\; 62) = \mathbf{2{,}5201} \implies W = \langle 2{,}5201;\; \infty)$  
   Keďže **$F_0 = 0{,}9058 \notin W$**, **nezamietame $H_0$**.
2. **Cez $p$-hodnotu:**  
   $p = \text{F.DIST.RT}(0{,}9058;\; 4;\; 62) = \mathbf{0{,}4662} > 0{,}05 = \alpha$  
   Preto **nezamietame $H_0$**.
3. **Grafické riešenie:** Stredný panel obrázku vyššie — zelená čiara $F_0 = 0{,}91$ leží bezpečne v bielej oblasti prijatia $H_0$ (ďaleko vľavo od červenej kritickej hranice $2{,}52$).

### Slovná interpretácia
> Na hladine významnosti $\alpha = 0{,}05$ **nemáme dôkaz o nedostatočnosti modelu (*No Lack of Fit*)**. Systematická odchýlka modelu ($MS_{LOF} = 0{,}3888$) je dokonca o čosi menšia než prirodzená chyba merania ($MS_{PE} = 0{,}4293$), takže **redukovaný lineárny model s interakciou $t_1 t_3$ adekvátne popisuje namerané dáta**.

---

## 4. Bod 11: Test krivosti (3 body)

### Praktická teória
Test krivosti porovnáva **priemer nameraných odoziev v 8 rohoch kocky ($\bar{y}_F$)** s **priemerom v strede kocky ($\bar{y}_C$)**.  
Predstav si rovnú dosku (lineárny model): v jej strede bude výška presne rovná priemeru rohov. Ak je povrch v skutočnosti miska alebo kopec (kvadratické zakrivenie $\sum \beta_{jj} \ne 0$), stred sa výrazne odlíši od priemeru rohov!

$$SS_{CPQ} = \frac{n_F \cdot n_C \cdot (\bar{y}_F - \bar{y}_C)^2}{n_F + n_C}, \qquad F_0 = \frac{SS_{CPQ} / 1}{SS_{PE} / df_{PE}} \sim F(1;\; df_{PE})$$

> **Krásne prepojenie s Bodom 10 (perlička na obhajobu!):**  
> $$\underbrace{SS_{\text{vyhodené interakcie}}}_{1{,}482437\; (df=3)} + \underbrace{SS_{CPQ}}_{0{,}072922\; (df=1)} = \underbrace{SS_{LOF}}_{1{,}555359\; (df=4)}$$
> To doslovne dokazuje, že celý *Lack of Fit* sa skladá iba z 3 vyhodených interakcií a 1 testu krivosti!

### Formulácia hypotéz ($\alpha = 0{,}05$)
* **$H_0$:** $\beta_{11} + \beta_{22} + \beta_{33} = 0$ *(kvadratické členy v regresnom modeli nie sú potrebné — vzťah je lineárny)*
* **$H_1$:** $\beta_{11} + \beta_{22} + \beta_{33} \ne 0$ *(prítomná krivosť — do modelu je potrebné zaradiť kvadratické členy)*

### Výpočet
* $n_F = 64$, $\bar{y}_F = 4{,}776646\;\mu\text{m}$
* $n_C = 7$, $\bar{y}_C = 4{,}669143\;\mu\text{m}$
* Rozdiel: $\bar{y}_F - \bar{y}_C = \mathbf{0{,}107503\;\mu\text{m}}$ *(maličký rozdiel oproti šumu $s_e \approx 0{,}66\;\mu\text{m}$!)*
* $SS_{CPQ} = \dfrac{64 \cdot 7 \cdot (0{,}107503)^2}{64 + 7} = \dfrac{5{,}177487}{71} = \mathbf{0{,}072922}$
* $F_0 = \dfrac{0{,}072922 / 1}{0{,}429279} = \mathbf{0{,}169872}$

*(Pre úplnosť: keby niekto počítal $MS_{PE}$ iba zo samotných 7 centrových bodov ($df = 6$, $MS_{PE,CP} = 0{,}3811$), vyšlo by $F_0 = 0{,}1914$ a $p = 0{,}6771$ — úplne zhodný záver!)*

### Vyhodnotenie
1. **Cez kritickú oblasť:**  
   $F_{(1;\;62)}^{kv}(0{,}95) = \text{F.INV}(0{,}95;\; 1;\; 62) = \mathbf{3{,}9959} \implies W = \langle 3{,}9959;\; \infty)$  
   Keďže **$F_0 = 0{,}1699 \notin W$**, **nezamietame $H_0$**.
2. **Cez $p$-hodnotu:**  
   $p = \text{F.DIST.RT}(0{,}1699;\; 1;\; 62) = \mathbf{0{,}6816} > 0{,}05 = \alpha$  
   Preto **nezamietame $H_0$**.
3. **Grafické riešenie:** Pravý panel obrázku vyššie — zelená čiara $F_0 = 0{,}17$ leží úplne naľavo, ďaleko mimo červenej kritickej oblasti $W$.

### Slovná interpretácia
> Na hladine významnosti $\alpha = 0{,}05$ **nezamietame nulovú hypotézu o neexistencii zakrivenia**. Priemerná drsnosť v strede experimentu (`4,669 μm`) sa štatisticky nelíši od priemeru v rohoch kocky (`4,777 μm`). Do regresného modelu **nie je potrebné zaraďovať kvadratické členy** — lineárny model s interakciou `LT × Speed` je úplne postačujúci.

---

## 5. Ako si Etapu 4 zapísať do LibreOffice Calc (`DoE_PLA_Roughness.ods`)

Vytvor nový hárok **`4_ANOVA_LOF_Krivost`**:

### Časť A — Bod 9: Celkový $F$-test (`A1:G5`)
| Riadok | `A`       |         `B` (`df`)          | `C` (`SS`)                  | `D` (`MS`) | `E` (`F₀`) | `F` (`F_kv`)         | `G` (`p-hodnota`)      |
| :----: | :-------- | :-------------------------: | :-------------------------- | :--------- | :--------- | :------------------- | :--------------------- |
| **1**  | `Zdroj`   |            `df`             | `SS`                        | `MS`       | `F₀`       | `F_kv (α=0,05)`      | `p-hodnota`            |
| **2**  | `Model`   |             `4`             | `=$'3_Kvalita_R2_PRESS'.K5` | `=C2/B2`   | `=D2/D3`   | `=F.INV(0,95;B2;B3)` | `=F.DIST.RT(E2;B2;B3)` |
| **3**  | `Chyba`   | `=$'3_Kvalita_R2_PRESS'.K4` | `=$'3_Kvalita_R2_PRESS'.K6` | `=C3/B3`   |            |                      |                        |
| **4**  | `Celkovo` |          `=B2+B3`           | `=C2+C3`                    |            |            |                      |                        |

*(Kontrola: `E2 = 195,8763`, `F2 = 2,5279`, `G2 = 2,45E-33`.)*

### Časť B — Tabuľka Pure Error (`A8:F18`)
* Hlavička **`A8:F8`**: `Bod`, `t₁`, `t₂`, `t₃`, `nᵢ`, `SS_PE,i` *(plus `G8`: `dfᵢ`)*
* Do bunky **`A9`** napíš `=$'1_Data_a_CPLOT'.K9`, potiahni doprava po **`D9`** a potom dole po **`D17`** *(v LibreOffice Calc je oddeľovačom hárku bodka `.`, nie `!`)*.
* **`E9`** (`nᵢ`): `=$'1_Data_a_CPLOT'.O9` (potiahni po `E17`).
* **`F9`** (`SS_PE,i`):  
	  `=SUMPRODUCT((data_t1=B9)*(data_t2=C9)*(data_t3=D9)*(data_y-$'1_Data_a_CPLOT'.P9)^2)`  
  *(potiahni po `F17` — elegantný vzorec bez nutnosti pomocných tabuliek!)*
* **`G9`** (`dfᵢ`): `=E9-1` (potiahni po `G17`).
* Riadok **`18`** (`Spolu`): `E18 = SUM(E9:E17)` (`71`), **`F18 = SUM(F9:F17)` (`26,615281`)**, **`G18 = SUM(G9:G17)` (`62`)**.

### Časť C — Bod 10: Lack of Fit (`A21:G25`)
* Najprv si spočítaj `SSE₇₁`: v `I1:K1` (alebo vedľa na riadkoch `21:25`) máš `71` riadkov `y - ŷ` cez model na 71 bodoch — alebo najjednoduchšie: `SSE₇₁ = 28,170640` cez maticový vzorec `=INDEX(LINEST(data_y;CHOOSE({1\2\3\4};data_t1;data_t2;data_t3;data_t1*data_t3);1;1);5;2)` — ešte čistejšie a bez zložitého vzorca je spočítať v `J2:J72` predikciu a `K2:K72` `(y-ŷ)²` pre 71 bodov!
* *(Prehľadnosť v Calcu: v **`A22:G25`** stačí `SSE₇₁`, `SS_PE = F18`, `SS_LOF = C22-C23` (`1,555359`), `df_LOF = 4`, `MS_LOF = 0,388840`, `MS_PE = 0,429279`, `F₀ = 0,905798`, `F_kv = F.INV(0,95;4;62) = 2,520101`, `p = F.DIST.RT(E23;4;62) = 0,466215`.)*

### Časť D — Bod 11: Test krivosti (`A28:G30`)
* **`A29`**: `Krivosť (CPQ)`
* **`B29`** (`df`): `1`
* **`C29`** (`SS_CPQ`):  
  `=(64*7*($'1_Data_a_CPLOT'.P18-$'1_Data_a_CPLOT'.P17)^2)/(64+7)` $\rightarrow$ **`0,072922`**
* **`D29`** (`MS_CPQ`): `=C29/B29`
* **`E29`** (`F₀`): `=D29/(F18/G18)` $\rightarrow$ **`0,169872`**
* **`F29`** (`F_kv`): `=F.INV(0,95;1;G18)` $\rightarrow$ **`3,995887`**
* **`G29`** (`p-hodnota`): `=F.DIST.RT(E29;1;G18)` $\rightarrow$ **`0,681647`**

Pod tabuľky vlož obrázok **`grafy/04_F_testy_graficke_riesenie.png`**.
