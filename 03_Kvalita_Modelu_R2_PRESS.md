# Etapa 3: Kvalita modelu — $R^2$, porovnanie $R^2_{\text{adj}}$, PRESS a $R^2_{\text{pred}}$ (Body 6, 7, 8)

> **Pokryté body zadania:** Bod 6 (2 b), Bod 7 (2 b), Bod 8 (2 b)  
> **Vstupné dáta:** Redukovaný a plný model z hárku `2_MNS_Plny_a_Redukovany` ($n = 64$ rohových meraní)  
> **Reprodukovateľný skript:** `scripts/03_r2_adj_pred.py`

---

## Prehľadová porovnávacia tabuľka (plný vs. redukovaný model)

| Štatistika | Plný model ($k = 7$ členov) | Redukovaný model ($k = 4$ členy) | Rozdiel (red. − plný) |
| :--- | ---: | ---: | ---: |
| Počet pozorovaní $n$ | 64 | 64 | 0 |
| Počet prediktorov $k$ (bez $b_0$) | 7 | 4 | −3 |
| Stupne voľnosti chyby $df = n - k - 1$ | 56 | 59 | +3 |
| $SSR$ (vysvetlená variabilita) | 344,2491 | 342,7667 | −1,4824 |
| $SSE$ (nevysvetlená / reziduálna) | 24,3288 | 25,8112 | +1,4824 |
| $SST$ (celková variabilita) | 368,5779 | 368,5779 | 0,0000 |
| Smer. chyba modelu $s_e$ ($\mu\text{m}$) | 0,6591 | 0,6614 | +0,0023 |
| Viacnásobná korelácia $R = \sqrt{R^2}$ | 0,9664 | 0,9644 | −0,0021 |
| **Index determinácie $R^2$ (Bod 6)** | **0,9340** (`93,40 %`) | **0,9300** (`93,00 %`) | **−0,0040** (`−0,40 p. b.`) |
| **Upravený $R^2_{\text{adj}}$ (Bod 7)** | **0,9257** (`92,57 %`) | **0,9252** (`92,52 %`) | **−0,0005** (`−0,05 p. b.`) |
| **PRESS** (predikčná suma štvorcov) | **31,7764** | **30,3714** | **−1,4050** |
| **Predikčný $R^2_{\text{pred}}$ (Bod 8)** | **0,9138** (`91,38 %`) | **0,9176** (`91,76 %`) | **+0,0038** (`+0,38 p. b.`) |

![Porovnanie R2, Adj R2 a Pred R2](./grafy/03_porovnanie_R2.png)

---

## 1. Bod 6: Index determinácie $R^2$ (2 body)

### Praktická teória
**Index determinácie $R^2$** hovorí, **koľko percent celkovej variability (rozptylu) nameraných dát dokáže náš regresný model vysvetliť**:

$$R^2 = \frac{SSR}{SST} = 1 - \frac{SSE}{SST}$$

* $R^2 = 0$: model nevysvetľuje nič (rovnako dobrý ako obyčajný priemer $\bar{y}$).
* $R^2 = 1$ (`100 %`): všetky body ležia presne na regresnej ploche bez jedinej chyby.
* **Hlavná pasca $R^2$:** Pridaním *ľubovoľného* nového prediktora do modelu (aj úplného šumu!) $R^2$ **vždy narastie alebo ostane rovnaké** — nikdy neklesne. Preto sa model nesmie hodnotiť iba podľa $R^2$!

### Výpočet pre redukovaný model
$$R^2 = \frac{342{,}7667}{368{,}5779} = 1 - \frac{25{,}8112}{368{,}5779} = \mathbf{0{,}929971 \approx 93{,}00\,\%}$$

### Slovná interpretácia (priamo do práce)
> Index determinácie redukovaného hierarchického modelu dosahuje hodnotu **$R^2 = 0{,}9300$ (`93,00 %`)**. Znamená to, že **93,00 % celkovej variability** nameranej drsnosti povrchu $R_a$ vieme vysvetliť vplyvom výšky vrstvy (`LT`), hustoty výplne (`Infill`), rýchlosti tlače (`Speed`) a interakcie `LT × Speed`. Iba zvyšných **`7,00 %`** variability zostáva modelom nevysvetlených (ide o náhodnú chybu merania, vplyv vonkajšieho prostredia a prípadný zanedbateľný vplyv ostatných faktorov, ako je vzor výplne).

---

## 2. Bod 7: Porovnanie upraveného indexu determinácie $R^2_{\text{adj}}$ (2 body)

### Praktická teória
**Upravený index determinácie ($R^2_{\text{adj}}$)** opravuje pascu obyčajného $R^2$ — **penalizuje model za každý zbytočný člen navyše**, ktorý nepridáva dosť informácie:

$$R^2_{\text{adj}} = 1 - (1 - R^2)\,\frac{n - 1}{n - k - 1} = 1 - \frac{SSE / df_{\text{chyby}}}{SST / df_{\text{celkovo}}} = 1 - \frac{s_e^2}{s_y^2}$$

* Všimni si, že v čitateli je $s_e^2 = MSE$ (priemerná chyba modelu)!
* Preto platí **užitočné matematické pravidlo:** vylúčením člena sa $R^2_{\text{adj}}$ zvýši vtedy, keď má tento člen $|t| < 1$ (resp. $F < 1$). Ak má niektorý vyhodený člen $1 < |t| < t_{kv}$ (hranične nevýznamný šum), môže $R^2_{\text{adj}}$ o maličký zlomok klesnúť, hoci na hladine $\alpha = 0{,}05$ nie je štatisticky významný.

### Výpočet
* **Plný model ($k = 7$, $df = 56$):**
  $$R^2_{\text{adj}} = 1 - (1 - 0{,}933993)\,\frac{63}{56} = \mathbf{0{,}925742 \approx 92{,}57\,\%}$$
* **Redukovaný model ($k = 4$, $df = 59$):**
  $$R^2_{\text{adj}} = 1 - (1 - 0{,}929971)\,\frac{63}{59} = \mathbf{0{,}925223 \approx 92{,}52\,\%}$$

### Interpretácia porovnania (skvelý bod na obhajobu!)
> Po vylúčení 3 štatisticky nevýznamných interakcií ($t_1 t_2, t_2 t_3, t_1 t_2 t_3$) klesol obyčajný $R^2$ o `0,40` percentuálneho bodu (`93,40 % → 93,00 %`). **Upravený $R^2_{\text{adj}}$ však zostal prakticky nezmenený** — rozdiel je len **`0,05` percentuálneho bodu** (`92,57 % → 92,52 %`).  
> *Prečo $R^2_{\text{adj}}$ mierne nestúpol ako v učebnicovom príklade?* Vyhodenie úplne nulových interakcií $t_2 t_3$ ($|t| = 0{,}04$) a $t_1 t_2 t_3$ ($|t| = 0{,}91$) $R^2_{\text{adj}}$ zvýšilo, ale interakcia $t_1 t_2$ mala $|t| = 1{,}61 > 1$ (aj keď pri $p = 0{,}113 > 0{,}05$ nie je významná). Keďže rozdiel je zanedbateľný (`0,0005`), **zjednodušenie modelu zo 7 na 4 prediktory je plne opodstatnené** — získali sme jednoduchší, prehľadnejší model s 3 dodatočnými stupňami voľnosti chyby bez straty kvality.

---

## 3. Bod 8: Kvalita modelu z hľadiska jeho predikcie — PRESS a $R^2_{\text{pred}}$ (2 body)

### Praktická teória — prečo nám nestačia $R^2$ a $R^2_{\text{adj}}$?
$R^2$ a $R^2_{\text{adj}}$ merajú iba to, ako dobre model „sedí“ na **tých istých dátach, z ktorých bol vypočítaný**. Pre prax však potrebujeme vedieť, ako presne dokáže predikovať **nové, vopred nepoznané meranie** (*nepretrénoval sa model?*).

Na to slúži krížová validácia **Leave-One-Out (`PRESS`)**:
1. Postupne vynecháme vždy jedno meranie $i$, zo zvyšných `63` meraní odhadneme model a skúsime predikovať toto vynechané meranie ($\hat{y}_{(i)}$).
2. Vypočítame tzv. **predikčné rezíduum** $e_{(i)} = y_i - \hat{y}_{(i)}$.
3. Šikovná maticová skratka (netreba púšťať regresiu 64×!) využíva **pákový efekt (*leverage*)** $h_{ii}$ z diagonály projekčnej matice $\mathbf{H} = \mathbf{X}(\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T$:
   $$e_{(i)} = \frac{e_i}{1 - h_{ii}}, \qquad \text{PRESS} = \sum_{i=1}^{n} e_{(i)}^2, \qquad R^2_{\text{pred}} = 1 - \frac{\text{PRESS}}{SST}$$

> **Elegantný trik pre ortogonálny $2^3$ plán (na obhajobu!):**  
> Keďže každý z 8 rohov má rovnakých `8` replikácií a matica $\mathbf{X}$ je ortogonálna, **každý bod má presne rovnaký leverage $h_{ii} = \dfrac{p}{n}$**, kde $p = k + 1$ je počet parametrov modelu vrátane $b_0$:
> * **Plný model ($p = 8$):** $h_{ii} = \dfrac{8}{64} = 0{,}125000$
> * **Redukovaný model ($p = 5$):** $h_{ii} = \dfrac{5}{64} = 0{,}078125$
>
> *(Overili sme to v Pythone aj hrubou silou — 64-krát opätovne prepočítanou regresiou bez jedného bodu; zhoda je $7{,}1 \times 10^{-15}$.)*

### Výsledky a porovnanie
* **Plný model:** $\text{PRESS} = 31{,}7764 \implies R^2_{\text{pred}} = 1 - \dfrac{31{,}7764}{368{,}5779} = \mathbf{0{,}9138\; (91{,}38\,\%)}$
* **Redukovaný model:** $\text{PRESS} = 30{,}3714 \implies R^2_{\text{pred}} = 1 - \dfrac{30{,}3714}{368{,}5779} = \mathbf{0{,}9176\; (91{,}76\,\%)}$

### Slovná interpretácia (priamo do práce)
> Redukovaný model dosahuje predikčný koeficient determinácie **$R^2_{\text{pred}} = 0{,}9176$ (`91,76 %`)**, ktorý je **dokonca o `0,38 p. b.` vyšší než pri plnom modeli (`91,38 %`)**, zatiaľ čo suma predikčných štvorcov `PRESS` klesla z `31,78` na `30,37`.  
> Toto je priamy dôkaz, že **vyhodenie 3 nevýznamných interakcií odstránilo šum a zlepšilo predikčnú schopnosť modelu na nových dátach!**  
> Navyše rozdiel medzi $R^2_{\text{adj}} = 92{,}52\,\%$ a $R^2_{\text{pred}} = 91{,}76\,\%$ je iba **`0,76 p. b.`** (a rozdiel $R^2 - R^2_{\text{pred}} = 1{,}24\text{ p. b.}$ — hlboko pod varovnou hranicou `20 p. b.`), čo potvrdzuje, že model **nie je pretrénovaný (*overfitted*)** a má vynikajúcu zovšeobecňovaciu schopnosť.

---

## 4. Ako si Etapu 3 zapísať do LibreOffice Calc (`DoE_PLA_Roughness.ods`)

Vytvor nový hárok **`3_Kvalita_R2_PRESS`** (bude sa pekne hodiť aj neskôr pre analýzu rezíduí v bode 12!):

### Časť A — Výpočet predikcií, rezíduí a `PRESS` (riadky `1:66`)
Hlavičky v **`A1:G1`**: `Beh`, `y_Ra`, `ŷ (predik.)`, `e = y - ŷ`, `hᵢᵢ (leverage)`, `e_(i) = e/(1-h)`, `e_(i)²`

Do riadku **`2`** zapíš vzorce a potiahni po riadok **`65`**:
* **`A2`**: `1` *(a potiahni postupnosť po `64`)*
* **`B2`**: `=$'2_MNS_Plny_a_Redukovany'.I2`
* **`C2`**: `=$'2_MNS_Plny_a_Redukovany'.$P$15 + $'2_MNS_Plny_a_Redukovany'.$O$15*$'2_MNS_Plny_a_Redukovany'.A69 + $'2_MNS_Plny_a_Redukovany'.$N$15*$'2_MNS_Plny_a_Redukovany'.B69 + $'2_MNS_Plny_a_Redukovany'.$M$15*$'2_MNS_Plny_a_Redukovany'.C69 + $'2_MNS_Plny_a_Redukovany'.$L$15*$'2_MNS_Plny_a_Redukovany'.D69`
* **`D2`**: `=B2-C2`
* **`E2`**: `=5/64` *(alebo dynamicky cez diagonálu `H = X·(XᵀX)⁻¹·Xᵀ` — `5/64 = 0,078125` platí presne pre každý bod vyváženého plánu $2^3$ s `p = 5` parametrami)*
* **`F2`**: `=D2/(1-E2)`
* **`G2`**: `=F2^2`

Kontrolný súčet do riadku **`66`**:
* **`D66`**: `=SUMSQ(D2:D65)` $\rightarrow$ musí vyjsť **`25,811228`** (= `SSE` z `LINEST`!)
* **`G66`**: `=SUM(G2:G65)` $\rightarrow$ musí vyjsť **`30,371385`** (= `PRESS`!)

*(Kontrola 1. riadku `2`: `y = 2,5790`, `ŷ = 2,0402`, `e = 0,5388`, `h = 0,0781`, `e_(1) = 0,5844`, `e_(1)² = 0,3416`.)*

### Časť B — Súhrnná tabuľka porovnania (Body 6, 7, 8) v `I1:L12`
| Riadok | `I` (`Štatistika`)     | `J` (`Plný model`)               | `K` (`Redukovaný model`)          | `L` (`Rozdiel`) |
| :----: | :--------------------- | :------------------------------- | :-------------------------------- | :-------------- |
| **1**  | `Štatistika`           | `Plný model (k=7)`               | `Redukovaný (k=4)`                | `Red. − Plný`   |
| **2**  | `Počet meraní n`       | `=COUNT(B2:B65)`                 | `=COUNT(B2:B65)`                  | `=K2-J2`        |
| **3**  | `Počet prediktorov k`  | `7`                              | `4`                               | `=K3-J3`        |
| **4**  | `df chyby`             | `=$'2_MNS_Plny_a_Redukovany'.M5` | `=$'2_MNS_Plny_a_Redukovany'.M18` | `=K4-J4`        |
| **5**  | `SSR`                  | `=$'2_MNS_Plny_a_Redukovany'.L6` | `=$'2_MNS_Plny_a_Redukovany'.L19` | `=K5-J5`        |
| **6**  | `SSE`                  | `=$'2_MNS_Plny_a_Redukovany'.M6` | `=$'2_MNS_Plny_a_Redukovany'.M19` | `=K6-J6`        |
| **7**  | `SST`                  | `=J5+J6`                         | `=K5+K6`                          | `=K7-J7`        |
| **8**  | `sₑ (μm)`              | `=$'2_MNS_Plny_a_Redukovany'.M4` | `=$'2_MNS_Plny_a_Redukovany'.M17` | `=K8-J8`        |
| **9**  | `R² (Bod 6)`           | `=$'2_MNS_Plny_a_Redukovany'.L4` | `=$'2_MNS_Plny_a_Redukovany'.L17` | `=K9-J9`        |
| **10** | `Adjusted R² (Bod 7)`  | `=1-(1-J9)*(J2-1)/J4`            | `=1-(1-K9)*(K2-1)/K4`             | `=K10-J10`      |
| **11** | `PRESS`                | `=J6/(1-(J3+1)/J2)^2`            | `=G66`                            | `=K11-J11`      |
| **12** | `Predicted R² (Bod 8)` | `=1-J11/J7`                      | `=1-K11/K7`                       | `=K12-J12`      |

*(Formát riadkov `9`, `10`, `12` nastav na percentá `0,00 %` — a vlož pod tabuľku obrázok `grafy/03_porovnanie_R2.png`!)*
