
# Etapa 7: Predikcia, validácia a optimalizácia drsnosti (Body 18, 19 a 20)

> **Predmet:** MMPVE 2026 – Semestrálna práca DOE  
> **Experiment:** Faktoriálny plán 2³ pre parametre FDM tlače PLA+  
> **Odozva:** Priemerná drsnosť povrchu Ra [µm]  
> **Trénovacie údaje:** 64 pozorovaní vo faktoriálnych rohoch  
> **Kontrolné údaje:** 142 odložených pozorovaní  
> **Hladina významnosti:** α = 0,05  
> **Podklad výpočtov:** `DoE_PLA_Roughness.ods`, hárky `2_MNS_Plny_a_Redukovany` a `7_Predikcia_Validacia_Opt`

## Použitý regresný model

V celej etape používame **redukovaný hierarchický regresný model** zostavený v predchádzajúcich etapách, ktorý obsahuje hlavné efekty výšky vrstvy, hustoty výplne, rýchlosti tlače a interakciu výšky vrstvy s rýchlosťou tlače.

**Kódovaný model:**

$$
\hat R_a = 4{,}776645833 + 2{,}218177083\,t_1 + 0{,}191979167\,t_2 + 0{,}578666667\,t_3 + 0{,}252406250\,t_1t_3
$$

**Model v pôvodných jednotkách:**

$$
\hat R_a = -0{,}164309028 + 15{,}871614583\,x_1 + 0{,}006399306\,x_2 + 0{,}003692708\,x_3 + 0{,}126203125\,x_1x_3
$$

kde:

- **x₁** – výška vrstvy v mm,
- **x₂** – hustota výplne v %,
- **x₃** – rýchlosť tlače v mm/s.

Pri výpočtoch v Calcu sa používajú nezaokrúhlené koeficienty.

### Kódovanie faktorov

$$
t_1=\frac{x_1-0{,}20}{0{,}10}
$$

$$
t_2=\frac{x_2-50}{30}
$$

$$
t_3=\frac{x_3-50}{20}
$$

---

## Bod 18 – Predikcia odozvy pri zvolených úrovniach faktorov (3 body)

### Teoretický základ

Predikcia je hodnota, ktorú vypočíta odhadnutý regresný model pre konkrétne nastavenie parametrov tlače.

**Nejde o nové meranie**, ale o odhad očakávanej drsnosti povrchu.

Zadanie vyžaduje overenie, že výpočet v kódovaných aj pôvodných jednotkách vedie k rovnakému výsledku.

### Výber nastavenia podľa výpočtového zošita

| Faktor | Pôvodná hodnota | Kódovaná hodnota |
|---|---:|---:|
| Výška vrstvy x₁ | **0,15 mm** | −0,5 |
| Hustota výplne x₂ | **40 %** | −0,333333 |
| Rýchlosť tlače x₃ | **60 mm/s** | +0,5 |

Všetky zvolené hodnoty ležia v rámci skúmaných intervalov.

Ide o predikciu pre vnútorné nastavenie experimentálneho priestoru.

### Výpočet podľa kódovaného modelu

Použijeme rovnicu:

$$
\hat R_a = b_0+b_1t_1+b_2t_2+b_3t_3+b_{13}t_1t_3
$$

Po dosadení:

$$
\begin{aligned}
\hat R_a &= 4{,}776645833 + 2{,}218177083(-0{,}5)\\
&+0{,}191979167(-1/3)+0{,}578666667(0{,}5)\\
&+0{,}252406250(-0{,}5)(0{,}5)
\end{aligned}
$$

**Výsledok:**

$$
\boxed{\hat R_a=3{,}829796\ \mu m}
$$

### Kontrola podľa modelu v pôvodných jednotkách

Použijeme rovnicu:

$$
\hat R_a=B_0+B_1x_1+B_2x_2+B_3x_3+B_{13}x_1x_3
$$

Po dosadení:

$$
\begin{aligned}
\hat R_a &= -0{,}164309028+15{,}871614583(0{,}15)\\
&+0{,}006399306(40)+0{,}003692708(60)\\
&+0{,}126203125(0{,}15)(60)
\end{aligned}
$$

**Výsledok:**

$$
\boxed{\hat R_a=3{,}829796\ \mu m}
$$

### Porovnanie výsledkov

| Spôsob výpočtu | Predikovaná drsnosť |
|---|---:|
| Kódovaný model | **3,829796 µm** |
| Model v pôvodných jednotkách | **3,829796 µm** |
| Absolútny rozdiel | **0 µm pri uvedenej presnosti** |

Oba výpočty sa zhodujú.

### Záver k bodu 18

Pre výšku vrstvy **0,15 mm**, hustotu výplne **40 %** a rýchlosť tlače **60 mm/s** model predikuje drsnosť povrchu približne **3,83 µm**.

Zhoda oboch výpočtov potvrdzuje správnosť transformácie regresnej rovnice medzi kódovanými a pôvodnými jednotkami.

> **Na obhajobu:**
>
> - **Čo sme zisťovali?** Odhad drsnosti povrchu pri konkrétnom nastavení parametrov 3D tlače.
> - **Ako sme vypočítali predikciu?** Dosadili sme zvolené hodnoty faktorov do redukovanej regresnej rovnice.
> - **Čo je kódovaný model?** Model, v ktorom sú faktory prevedené na bezrozmernú škálu. Dolná úroveň je −1, stredná 0 a horná +1.
> - **Aký je rozdiel oproti nekódovanému modelu?** Nekódovaný model pracuje so skutočnými fyzikálnymi jednotkami, napríklad mm, % a mm/s.
> - **Prečo sa oba výsledky zhodujú?** Ide o dve algebraické podoby tej istej regresnej rovnice.
> - **Je hodnota 3,8298 µm skutočne nameraná?** Nie. Ide o predikovanú hodnotu, ktorej presnosť overujeme v ďalšom bode.
>
> **Hlavný výsledok:** Pri nastavení **0,15 mm / 40 % / 60 mm/s** je predikovaná drsnosť **Ra = 3,8298 µm**.

---

## Bod 19 – Štatistické overenie predikcie kontrolnými meraniami (3 body)

### Teoretický základ

Regresný model bol vytvorený zo **64 pozorovaní**.

Na overenie jeho predikčnej schopnosti sa použilo ďalších **142 odložených pozorovaní**, ktoré neboli použité pri výpočte regresných koeficientov.

Kontrolné údaje sa nachádzajú v súbore:

`data/03_kontrolne_merania_142.csv`

V hárku `7_Predikcia_Validacia_Opt` sú kontrolné merania uvedené v stĺpcoch J:R a predikcie v stĺpci S, v riadkoch 2 až 143.

Pri každom pozorovaní porovnávame:

- skutočne nameranú drsnosť y,
- predikovanú drsnosť ŷ.

**Poznámka:** Kontrolné údaje pochádzajú z rovnakého publikovaného datasetu, iba boli vyčlenené mimo trénovacieho súboru. Nie sú to merania nového, samostatne uskutočneného experimentu.

Nastavenie z bodu 18 nie je priamo zastúpené medzi kontrolnými meraniami. Preto overujeme model na celom odloženom kontrolnom súbore.

### Grafické porovnanie predikovaných a nameraných hodnôt

![Porovnanie predikovaných a nameraných hodnôt](./grafy/07_validacia_142_merani.png)

Prerušovaná priamka predstavuje ideálnu zhodu:

$$
y=\hat y
$$

Čím bližšie sú body k tejto priamke, tým menšia je chyba predikcie.

Plná priamka predstavuje pomocnú kalibračnú regresiu odhadnutú z kontrolných údajov.

### Kalibračná regresia

Na kontrolných údajoch zostavíme pomocnú regresiu:

$$
y_i=\beta_0+\beta_1\hat y_i+\varepsilon_i
$$

Pri ideálne kalibrovanom modeli by malo platiť:

$$
\beta_0=0,\qquad \beta_1=1
$$

Z funkcie LINEST v Calcu vychádza:

$$
\boxed{y=-0{,}216498+1{,}069459\hat y}
$$

### Výsledky kalibračnej regresie

| Ukazovateľ | Hodnota |
|---|---:|
| Sklon b₁ | **1,069459** |
| Absolútny člen b₀ | **−0,216498** |
| SE(b₁) | 0,038390 |
| SE(b₀) | 0,195027 |
| R² kalibračnej regresie | **0,847168 = 84,72 %** |
| Reziduálna smerodajná odchýlka | 0,786671 µm |
| F(1, 140) | 776,038133 |

Hodnota **84,72 %** predstavuje index determinácie pomocnej kalibračnej regresie.

Nie je totožná s priamym validačným R² pôvodného modelu.

### Test 1 – Je sklon kalibračnej regresie rovný 1?

**Hypotézy:**

$$
H_0:\beta_1=1
$$

$$
H_1:\beta_1\ne1
$$

Nulová hypotéza predpokladá, že sklon sa neodlišuje od ideálnej hodnoty.

**Hladina významnosti:**

$$
\alpha=0{,}05
$$

**Počet stupňov voľnosti:**

$$
df=n-2=142-2=140
$$

**Testovacia štatistika:**

$$
t_0=\frac{b_1-1}{SE(b_1)}
$$

Dosadenie:

$$
t_0=\frac{1{,}069459-1}{0{,}038390}
$$

$$
\boxed{t_0=1{,}809281}
$$

Kritická hodnota obojstranného testu:

$$
t_{krit}=1{,}977054
$$

Kritická oblasť:

$$
W=(-\infty,-1{,}977054)\cup(1{,}977054,\infty)
$$

**Porovnanie:**

$$
|1{,}809281|<1{,}977054
$$

Testovacia štatistika neleží v kritickej oblasti.

**p-hodnota:**

$$
p=0{,}072553
$$

Keďže:

$$
p>0{,}05
$$

**Nulovú hypotézu nezamietame.**

95 % interval spoľahlivosti pre sklon:

$$
\beta_1\in(0{,}993559,1{,}145359)
$$

Interval obsahuje hodnotu 1.

### Grafické riešenie testu sklonu

![Grafické riešenie t-testu sklonu](./grafy/07_ttest_sklon.png)

**Záver testu 1:**

Na hladine významnosti 0,05 sa nepreukázala štatisticky významná odchýlka sklonu kalibračnej regresie od ideálnej hodnoty 1.

### Test 2 – Je absolútny člen kalibračnej regresie rovný 0?

**Hypotézy:**

$$
H_0:\beta_0=0
$$

$$
H_1:\beta_0\ne0
$$

Nulová hypotéza predpokladá nulový absolútny člen kalibračnej regresie.

**Testovacia štatistika:**

$$
t_0=\frac{b_0}{SE(b_0)}
$$

Dosadenie:

$$
t_0=\frac{-0{,}216498}{0{,}195027}
$$

$$
\boxed{t_0=-1{,}110093}
$$

Kritická hodnota:

$$
t_{krit}=1{,}977054
$$

Kritická oblasť:

$$
W=(-\infty,-1{,}977054)\cup(1{,}977054,\infty)
$$

**Porovnanie:**

$$
|-1{,}110093|<1{,}977054
$$

Testovacia štatistika neleží v kritickej oblasti.

**p-hodnota:**

$$
p=0{,}268862
$$

Keďže:

$$
p>0{,}05
$$

**Nulovú hypotézu nezamietame.**

95 % interval spoľahlivosti:

$$
\beta_0\in(-0{,}602076,0{,}169081)
$$

Interval obsahuje hodnotu 0.

### Grafické riešenie testu absolútneho člena

![Grafické riešenie t-testu absolútneho člena](./grafy/07_ttest_absolutny_clen.png)

**Záver testu 2:**

Na hladine významnosti 0,05 sa nepreukázal štatisticky významný nenulový absolútny člen kalibračnej regresie.

### Priama presnosť predikcií

Na kontrolnom súbore vyhodnotíme aj priame chyby predikcie pôvodného modelu.

**Priemerná absolútna chyba (MAE):**

$$
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|
$$

**Odmocnina strednej kvadratickej chyby (RMSE):**

$$
RMSE=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}
$$

**Validačný index determinácie:**

$$
R^2_{kontrola}=1-\frac{\sum_{i=1}^{n}(y_i-\hat y_i)^2}{\sum_{i=1}^{n}(y_i-\bar y)^2}
$$

### Výsledky kontroly predikcií

| Ukazovateľ | Hodnota |
|---|---:|
| Počet kontrolných pozorovaní | **142** |
| MAE | **0,626438 µm** |
| RMSE | **0,798591 µm** |
| Priemerná chyba y − ŷ | **+0,115530 µm** |
| Priamy validačný R² | **0,840251 = 84,03 %** |

### Interpretácia výsledkov

Priemerná absolútna chyba predikcie dosahuje približne **0,63 µm**.

RMSE je približne **0,80 µm**, čo znamená, že jednotlivé predikcie sa od skutočných meraní odlišujú.

Kladná priemerná chyba znamená, že model v kontrolnom súbore drsnosť v priemere mierne podhodnocuje.

Priamy validačný R² dosiahol približne **84,03 %**, čo naznačuje dobrú, ale nie dokonalú predikčnú schopnosť.

**Rozdiel medzi dvoma hodnotami R²:**

- **84,72 %** – index determinácie pomocnej kalibračnej regresie.
- **84,03 %** – priamy validačný index pôvodného regresného modelu.

Na posúdenie presnosti pôvodného modelu na kontrolných údajoch používame predovšetkým druhú hodnotu.

### Záver k bodu 19

Na základe štatistických testov pri hladine významnosti α = 0,05 nezamietame hypotézy, že:

- sklon kalibračnej regresie je rovný 1,
- absolútny člen kalibračnej regresie je rovný 0.

Nezistili sme teda štatisticky významnú odchýlku kalibračných parametrov od ich ideálnych hodnôt.

To však nedokazuje úplnú zhodu predikcií a meraní.

Priamy validačný index determinácie dosiahol približne **84,03 %** a RMSE približne **0,80 µm**.

> **Na obhajobu:**
>
> - **Prečo sme použili iné údaje než na vytvorenie regresie?** Aby sme model nehodnotili iba na údajoch, z ktorých boli vypočítané jeho koeficienty.
> - **Koľko údajov sme použili?** Model vznikol zo 64 pozorovaní a validácia prebehla na ďalších 142 odložených pozorovaniach.
> - **Čo znamená ideálny sklon 1 a absolútny člen 0?** Pri ideálne kalibrovanom modeli sa nameraná hodnota rovná predikovanej hodnote bez násobného alebo konštantného posunu.
> - **Čo sme testovali?** Dve nulové hypotézy: β₁ = 1 a β₀ = 0.
> - **Aké boli výsledky?** Pre sklon p = 0,0726 a pre absolútny člen p = 0,2689.
> - **Aký bol záver testov?** Keďže obe p-hodnoty sú väčšie ako 0,05, nulové hypotézy nezamietame.
> - **Dokazuje to dokonalú presnosť?** Nie. Znamená to iba, že sme nepreukázali štatisticky významnú odchýlku od ideálnych kalibračných parametrov.
> - **Čo je MAE?** Priemerná absolútna chyba predikcie. Vyšla 0,6264 µm.
> - **Čo je RMSE?** Odmocnina priemernej štvorcovej chyby, ktorá viac zvýrazňuje väčšie odchýlky. Vyšla 0,7986 µm.
> - **Prečo máme dve rôzne hodnoty R²?** Hodnota 84,72 % patrí pomocnej kalibračnej regresii a 84,03 % priamemu hodnoteniu pôvodného modelu.
> - **Sú kontrolné údaje nové fyzické merania?** Nie. Sú to odložené pozorovania z publikovaného datasetu.
>
> **Hlavný výsledok:** Model sme overili na **142 kontrolných pozorovaniach**. Testy nepreukázali štatisticky významný kalibračný posun. **MAE = 0,6264 µm**, **RMSE = 0,7986 µm** a **priamy validačný R² = 84,03 %**.

---

## Bod 20 – Nastavenie faktorov pre požadovanú odozvu (3 body)

### Teoretický základ

Optimalizácia hľadá kombináciu vstupných faktorov, pri ktorej regresný model predpovedá požadovanú hodnotu odozvy.

V našom prípade sledujeme dva ciele:

1. Minimalizovať predikovanú drsnosť povrchu.
2. Dosiahnuť požadovanú drsnosť 3,0 µm pri vysokej rýchlosti tlače.

Pri optimalizácii používame regresný model v pôvodných jednotkách.

### Skúmané intervaly faktorov

| Faktor | Dolná hranica | Horná hranica |
|---|---:|---:|
| Výška vrstvy | 0,10 mm | 0,30 mm |
| Hustota výplne | 20 % | 80 % |
| Rýchlosť tlače | 30 mm/s | 70 mm/s |

### Úloha A – Minimálna predikovaná drsnosť

Podľa regresného modelu bolo minimum dosiahnuté pri dolných hraniciach všetkých troch faktorov.

| Faktor | Optimálna hodnota |
|---|---:|
| Výška vrstvy | **0,10 mm** |
| Hustota výplne | **20 %** |
| Rýchlosť tlače | **30 mm/s** |

Kontrolný výpočet:

$$
\begin{aligned}
\hat R_a &= -0{,}164309028+15{,}871614583(0{,}10)\\
&+0{,}006399306(20)+0{,}003692708(30)\\
&+0{,}126203125(0{,}10)(30)
\end{aligned}
$$

**Výsledok:**

$$
\boxed{\hat R_{a,min}=2{,}040229\ \mu m}
$$

### Interpretácia minima

V našom regresnom modeli sa predikovaná drsnosť v skúmaných intervaloch zvyšuje so všetkými tromi faktormi.

Preto model dosahuje najnižšiu hodnotu drsnosti pri ich dolných hraniciach.

**Minimálna predikovaná drsnosť je približne 2,04 µm.**

Ide o minimum regresného modelu v rámci skúmaného experimentálneho priestoru, nie o zaručenú najnižšiu drsnosť skutočnej tlačiarne.

### Úloha B – Cieľová drsnosť 3,0 µm pri vysokej rýchlosti

Predpokladajme, že chceme dosiahnuť:

$$
R_{a,cieľ}=3{,}0\ \mu m
$$

Pri rýchlosti tlače:

$$
x_3=70\ \mathrm{mm/s}
$$

A hustote výplne:

$$
x_2=20\%
$$

Potrebujeme vypočítať požadovanú výšku vrstvy x₁.

Vychádzame z nekódovaného modelu:

$$
\hat R_a=B_0+B_1x_1+B_2x_2+B_3x_3+B_{13}x_1x_3
$$

Vyjadríme výšku vrstvy:

$$
x_1=\frac{R_{a,cieľ}-B_0-B_2x_2-B_3x_3}{B_1+B_{13}x_3}
$$

Po dosadení:

$$
x_1=\frac{3-(-0{,}164309028)-0{,}006399306(20)-0{,}003692708(70)}{15{,}871614583+0{,}126203125(70)}
$$

**Výsledok:**

$$
\boxed{x_1=0{,}112436\ \mathrm{mm}}
$$

### Výsledné nastavenie pre cieľovú drsnosť

| Faktor | Vypočítané nastavenie |
|---|---:|
| Výška vrstvy | **0,112436 mm** |
| Hustota výplne | **20 %** |
| Rýchlosť tlače | **70 mm/s** |
| Predikovaná drsnosť | **3,000000 µm** |

### Interpretácia cieľového nastavenia

Regresný model naznačuje, že aj pri maximálnej uvažovanej rýchlosti 70 mm/s možno teoreticky dosiahnuť drsnosť približne 3,0 µm, ak sa zvolí dostatočne nízka výška vrstvy.

Vypočítaná výška vrstvy 0,112436 mm predstavuje teoretické nastavenie.

Jeho praktickú realizovateľnosť treba overiť podľa možností konkrétnej 3D tlačiarne.

### Záver k bodu 20

Podľa použitého regresného modelu bola najnižšia predikovaná drsnosť:

$$
\boxed{R_{a,min}=2{,}040229\ \mu m}
$$

Pri nastavení:

**0,10 mm / 20 % / 30 mm/s**

Pre cieľovú drsnosť 3,0 µm pri vyššej rýchlosti tlače model navrhuje:

**0,112436 mm / 20 % / 70 mm/s**

Obidva výsledky sú výpočtovými predikciami a je potrebné ich overiť reálnym meraním.

> **Na obhajobu:**
>
> - **Čo je cieľ optimalizácie?** Nájsť také nastavenie faktorov, pri ktorom model predikuje minimálnu alebo požadovanú drsnosť povrchu.
> - **Pri ktorých parametroch je minimálna drsnosť?** Pri výške vrstvy 0,10 mm, hustote výplne 20 % a rýchlosti 30 mm/s.
> - **Aká je minimálna predikovaná drsnosť?** Približne 2,0402 µm.
> - **Prečo minimum vyšlo na dolných hraniciach faktorov?** Pretože náš regresný model predikuje v skúmanom rozsahu rast drsnosti pri zvyšovaní každého z troch parametrov.
> - **Ako sme našli nastavenie pre cieľovú drsnosť 3 µm?** Zvolili sme hustotu výplne 20 % a rýchlosť 70 mm/s. Potom sme z regresnej rovnice vyjadrili výšku vrstvy.
> - **Prečo sme zvolili vysokú rýchlosť 70 mm/s?** Aby sme ukázali možnosť dosiahnutia požadovanej drsnosti aj pri preferencii rýchlejšej tlače.
> - **Aká výška vrstvy vyšla pre cieľ 3 µm?** Približne 0,112436 mm.
> - **Zaručuje model presne 3 µm na skutočnej tlačiarni?** Nie. Ide o predikciu, ktorú je potrebné experimentálne overiť.
>
> **Hlavný výsledok:** Najnižšiu predikovanú drsnosť **2,0402 µm** dosiahneme pri nastavení **0,10 mm / 20 % / 30 mm/s**. Pre cieľových **3,0 µm pri 70 mm/s** model navrhuje výšku vrstvy **0,112436 mm** a hustotu výplne **20 %**.

---

## Spoločný záver etapy 7

### Bod 18 – Predikcia

Pri zvolených parametroch **0,15 mm / 40 % / 60 mm/s** vychádza predikovaná drsnosť **3,829796 µm**.

Výpočty v kódovaných aj pôvodných jednotkách poskytli rovnaký výsledok.

### Bod 19 – Validácia

Model sme overili na **142 odložených pozorovaniach**.

Individuálne kalibračné testy nepreukázali štatisticky významné odchýlky od ideálnych parametrov.

Priamy validačný R² dosiahol **84,03 %** a RMSE **0,7986 µm**.

### Bod 20 – Optimalizácia

Regresný model predikuje minimum **2,040229 µm** pri najnižších úrovniach faktorov.

Pri požadovanej drsnosti **3,0 µm** a rýchlosti **70 mm/s** vychádza potrebná výška vrstvy približne **0,112436 mm**.

---

### Poznámka k metodike

Údaje pochádzajú z publikovaného súboru a pri rovnakých hodnotách troch skúmaných faktorov sa mohol meniť aj vzor výplne (*Infill Pattern*).

Kontrolná časť preto predstavuje odložené pozorovania z publikovaného datasetu, nie nové nezávislé fyzické merania identického nastavenia z bodu 18.

Závery o štatistickej významnosti a presnosti sú viazané na toto zjednodušenie a na predpoklady regresného modelu.

### Použité súbory

- Výpočtový zošit: `DoE_PLA_Roughness.ods`
- Trénovacie údaje: `data/01_faktory_2na3_64.csv`
- Kontrolné údaje: `data/03_kontrolne_merania_142.csv`

### Zdroj údajov

Aktepe, E., Ergün, U. (2026): *FDM 3D Printing Dataset: Printer Type, Materials, Process Parameters, and Tensile, Hardness and Roughness Test Results*. Mendeley Data, verzia 2.

DOI: https://doi.org/10.17632/zd6td6svd6.2
