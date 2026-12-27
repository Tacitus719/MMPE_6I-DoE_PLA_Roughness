
# Etapa 7: Predikcia, validácia a optimalizácia drsnosti (Body 18, 19 a 20)

> **Predmet:** MMPVE 2026 – Semestrálna práca DOE  
> **Experiment:** Faktoriálny plán 2³ pre FDM tlač PLA+  
> **Odozva:** Drsnosť povrchu Ra [µm]  
> **Údaje pre model:** 64 pozorovaní  
> **Kontrolné údaje:** 142 pozorovaní  
> **Hladina významnosti:** α = 0,05  
> **Výpočtový súbor:** `DoE_PLA_Roughness.ods`

## Regresný model použitý v tejto etape

Na predikciu a optimalizáciu sme použili redukovaný regresný model z predchádzajúcich častí práce.

V modeli sme ponechali tri hlavné faktory a významnú interakciu medzi výškou vrstvy a rýchlosťou tlače.

**Model v kódovaných jednotkách:**

$$
\hat R_a=4{,}776645833+2{,}218177083t_1+0{,}191979167t_2+0{,}578666667t_3+0{,}252406250t_1t_3
$$

**Model v pôvodných jednotkách:**

$$
\hat R_a=-0{,}164309028+15{,}871614583x_1+0{,}006399306x_2+0{,}003692708x_3+0{,}126203125x_1x_3
$$

Použité označenia:

- **x₁** – výška vrstvy v mm
- **x₂** – hustota výplne v %
- **x₃** – rýchlosť tlače v mm/s

Prevod na kódované hodnoty:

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

## Bod 18 – Predikcia drsnosti pri zvolených parametroch (3 body)

### Výber parametrov

Najprv sme si zvolili konkrétne nastavenie 3D tlače a pomocou regresného modelu sme vypočítali očakávanú drsnosť.

Použili sme rovnaké parametre ako v kolegovom výpočtovom zošite.

| Parameter | Zvolená hodnota | Kódovaná hodnota |
|---|---:|---:|
| Výška vrstvy | 0,15 mm | −0,5 |
| Hustota výplne | 40 % | −0,333333 |
| Rýchlosť tlače | 60 mm/s | +0,5 |

Všetky hodnoty sú v skúmanom rozsahu, takže nejde o predikciu mimo hraníc nášho experimentu.

### Výpočet v kódovaných jednotkách

Do regresnej rovnice dosadíme:

$$
t_1=-0{,}5,\quad t_2=-\frac13,\quad t_3=0{,}5
$$

Dostaneme:

$$
\begin{aligned}
\hat R_a={}&4{,}776645833+2{,}218177083(-0{,}5)\\
&+0{,}191979167(-1/3)+0{,}578666667(0{,}5)\\
&+0{,}252406250(-0{,}5)(0{,}5)
\end{aligned}
$$

Výsledná predikcia:

$$
\boxed{\hat R_a=3{,}829796\ \mu m}
$$

### Kontrola v pôvodných jednotkách

Rovnaké nastavenie sme dosadili aj do modelu, ktorý používa mm, % a mm/s.

$$
\begin{aligned}
\hat R_a={}&-0{,}164309028+15{,}871614583(0{,}15)\\
&+0{,}006399306(40)+0{,}003692708(60)\\
&+0{,}126203125(0{,}15)(60)
\end{aligned}
$$

Výsledok:

$$
\boxed{\hat R_a=3{,}829796\ \mu m}
$$

### Porovnanie

| Spôsob výpočtu | Predikovaná drsnosť |
|---|---:|
| Kódovaný model | 3,829796 µm |
| Model v pôvodných jednotkách | 3,829796 µm |
| Rozdiel pri uvedenej presnosti | 0 µm |

Oba výsledky sú rovnaké. Tým sme si overili, že prepočet medzi kódovanými a pôvodnými jednotkami je správny.

### Zhodnotenie bodu 18

Pri nastavení **0,15 mm / 40 % / 60 mm/s** očakávame podľa nášho regresného modelu drsnosť približne **3,83 µm**.

Táto hodnota je vypočítaná, nie nameraná. Preto sme sa v ďalšej časti venovali tomu, ako dobre model predpovedá skutočné údaje.

> **Na obhajobu:**
>
> - **Čo sme počítali?** Odhad drsnosti pre vybrané nastavenie 3D tlače.
> - **Prečo máme dva modely?** Jeden pracuje s kódovanými hodnotami a druhý so skutočnými jednotkami.
> - **Prečo je výsledok rovnaký?** Ide o tú istú regresnú rovnicu zapísanú dvoma spôsobmi.
> - **Čo znamená hodnota 3,8298 µm?** Je to očakávaná drsnosť podľa modelu, nie výsledok nového merania.
>
> **Hlavný výsledok:** Pri parametroch **0,15 mm / 40 % / 60 mm/s** model predikuje **Ra = 3,8298 µm**.

---

## Bod 19 – Overenie modelu na kontrolných údajoch (3 body)

### Ako sme postupovali

Regresný model sme vytvorili pomocou 64 pozorovaní. Aby sme ho nehodnotili iba na údajoch, z ktorých vznikol, použili sme ďalších **142 odložených pozorovaní**.

Pri každom z nich sme porovnali skutočnú drsnosť s hodnotou vypočítanou naším modelom.

Kontrolné údaje sú uložené v súbore:

`data/03_kontrolne_merania_142.csv`

Vo výpočtovom zošite ich nájdeme v hárku `7_Predikcia_Validacia_Opt`.

Ide o údaje vyčlenené z pôvodného publikovaného datasetu, nie o nové merania, ktoré by sme sami vykonali na tlačiarni.

### Grafické porovnanie

![Porovnanie predikovaných a nameraných hodnôt](./grafy/07_validacia_142_merani.png)

V grafe sme porovnali namerané a predikované hodnoty.

Ideálnu zhodu predstavuje priamka:

$$
y=\hat y
$$

Ak by model predikoval úplne presne, všetky body by ležali na tejto priamke. V skutočnosti sa od nej odchyľujú, čo je pri reálnych údajoch očakávané.

Aby sme zistili, či model vykazuje systematickú odchýlku, zostavili sme ešte pomocnú kalibračnú regresiu.

### Kalibračná regresia

Použili sme rovnicu:

$$
y_i=\beta_0+\beta_1\hat y_i+\varepsilon_i
$$

Pri ideálnom nastavení by mal byť sklon rovný 1 a absolútny člen rovný 0.

Pomocou funkcie `LINEST` v Calcu sme dostali:

$$
\boxed{y=-0{,}216498+1{,}069459\hat y}
$$

Vypočítané hodnoty:

| Ukazovateľ | Hodnota |
|---|---:|
| Sklon b₁ | 1,069459 |
| Absolútny člen b₀ | −0,216498 |
| Smerodajná chyba sklonu | 0,038390 |
| Smerodajná chyba absolútneho člena | 0,195027 |
| R² kalibračnej regresie | 0,847168 |
| Reziduálna smerodajná odchýlka | 0,786671 µm |
| F(1, 140) | 776,038133 |

### Test sklonu regresnej priamky

Najprv sme overili, či sa sklon kalibračnej regresie významne odlišuje od hodnoty 1.

Hypotézy:

$$
H_0:\beta_1=1
$$

$$
H_1:\beta_1\ne1
$$

Pri hladine významnosti α = 0,05 a 140 stupňoch voľnosti sme vypočítali:

$$
t=\frac{1{,}069459-1}{0{,}038390}
$$

$$
\boxed{t=1{,}809281}
$$

Kritická hodnota obojstranného testu je:

$$
t_{\mathrm{krit}}=1{,}977054
$$

Kritická oblasť leží mimo intervalu od −1,977054 do +1,977054.

Naša testovacia štatistika sa v nej nenachádza.

**p-hodnota:**

$$
p=0{,}072553
$$

Keďže p je väčšie ako 0,05, **nulovú hypotézu nezamietame**.

Aj 95 % interval spoľahlivosti od **0,993559 do 1,145359** obsahuje hodnotu 1.

![Grafické riešenie t-testu sklonu](./grafy/07_ttest_sklon.png)

**Výsledok:** Nepreukázali sme štatisticky významný rozdiel medzi skutočným sklonom a ideálnou hodnotou 1.

### Test absolútneho člena

Ďalej sme skúmali, či sa absolútny člen významne odlišuje od nuly.

Hypotézy:

$$
H_0:\beta_0=0
$$

$$
H_1:\beta_0\ne0
$$

Testovacia štatistika:

$$
t=\frac{-0{,}216498}{0{,}195027}
$$

$$
\boxed{t=-1{,}110093}
$$

Kritická hodnota je opäť ±1,977054.

Vypočítaná hodnota neleží v kritickej oblasti.

**p-hodnota:**

$$
p=0{,}268862
$$

Aj v tomto prípade platí p > 0,05, preto **nulovú hypotézu nezamietame**.

95 % interval spoľahlivosti je od **−0,602076 do 0,169081** a obsahuje nulu.

![Grafické riešenie t-testu absolútneho člena](./grafy/07_ttest_absolutny_clen.png)

**Výsledok:** Nezistili sme štatisticky významný nenulový absolútny člen.

### Ako presne model predikuje

Okrem štatistických testov sme vypočítali aj chyby medzi nameranými a predikovanými hodnotami.

Použili sme tri ukazovatele.

**MAE – Priemerná absolútna chyba**

$$
MAE=\frac1n\sum_{i=1}^{n}|y_i-\hat y_i|
$$

MAE hovorí, o koľko sa v priemere odlišuje predikcia od merania bez ohľadu na znamienko chyby.

**RMSE – Odmocnina strednej kvadratickej chyby**

$$
RMSE=\sqrt{\frac1n\sum_{i=1}^{n}(y_i-\hat y_i)^2}
$$

RMSE viac zvýrazňuje väčšie predikčné chyby.

**Validačný index determinácie**

$$
R^2_{\mathrm{kontrola}}=
1-\frac{\sum_{i=1}^{n}(y_i-\hat y_i)^2}
{\sum_{i=1}^{n}(y_i-\bar y)^2}
$$

### Výsledky validácie

| Ukazovateľ | Hodnota |
|---|---:|
| Počet kontrolných pozorovaní | 142 |
| MAE | **0,626438 µm** |
| RMSE | **0,798591 µm** |
| Priemerná chyba y − ŷ | +0,115530 µm |
| Priamy validačný R² | **0,840251 = 84,03 %** |

Priemerná absolútna chyba bola približne **0,63 µm**. Model teda v priemere nepredikuje presne, ale na kontrolných údajoch dosahuje pomerne dobré výsledky.

RMSE vyšlo približne **0,80 µm**.

Kladná priemerná chyba znamená, že náš model mal pri kontrolných údajoch miernu tendenciu drsnosť podhodnocovať.

Priamy validačný R² dosiahol **84,03 %**.

V Calcu máme aj hodnotu **84,72 %**, ktorá však patrí pomocnej kalibračnej regresii. Nie je to rovnaký ukazovateľ ako priame validačné R² pôvodného modelu.

### Zhodnotenie bodu 19

Na základe oboch testov sme nezistili štatisticky významnú odchýlku kalibračného sklonu od 1 ani absolútneho člena od 0.

To neznamená, že model predikuje bez chyby. Na kontrolných údajoch dosahuje RMSE približne 0,80 µm a priame validačné R² približne 84 %.

Výsledky preto hodnotíme ako dobrú, ale nie dokonalú predikčnú schopnosť modelu.

Treba tiež dodať, že kontrolné merania nepredstavujú priame overenie konkrétneho nastavenia z bodu 18. Ide o celkové overenie modelu na odloženej časti datasetu.

> **Na obhajobu:**
>
> - **Prečo sme použili 142 ďalších údajov?** Aby sme zistili, ako model funguje aj na pozorovaniach, z ktorých nebol vytvorený.
> - **Čo sme testovali?** Či sa sklon kalibračnej regresie odlišuje od 1 a absolútny člen od 0.
> - **Ako dopadli testy?** Pre sklon vyšlo p = 0,0726 a pre absolútny člen p = 0,2689. Ani jedna hodnota nie je menšia ako 0,05.
> - **Znamená to, že model je bezchybný?** Nie. Testy len nepreukázali významný kalibračný posun.
> - **Čo znamená MAE a RMSE?** Oba ukazovatele hodnotia chybu predikcie. RMSE pritom viac zvýrazňuje väčšie chyby.
> - **Prečo máme dve hodnoty R²?** Hodnota 84,72 % patrí kalibračnej regresii. Hodnota 84,03 % hodnotí priamo náš pôvodný model na kontrolných údajoch.
>
> **Hlavný výsledok:** Na 142 kontrolných pozorovaniach sme dosiahli **MAE = 0,6264 µm**, **RMSE = 0,7986 µm** a **validačné R² = 84,03 %**.

---

## Bod 20 – Hľadanie vhodného nastavenia parametrov (3 body)

### Čo sme chceli dosiahnuť

V tejto časti sme využili regresnú rovnicu na výber parametrov tlače.

Zaujímali nás dva prípady. V prvom sme hľadali **čo najmenšiu drsnosť**. V druhom sme skúmali, ako nastaviť tlač, ak chceme dosiahnuť drsnosť približne **3 µm** pri vyššej rýchlosti.

Pri výpočtoch sme dodržali rozsahy faktorov použité v našom modeli.

| Parameter | Minimum | Maximum |
|---|---:|---:|
| Výška vrstvy | 0,10 mm | 0,30 mm |
| Hustota výplne | 20 % | 80 % |
| Rýchlosť tlače | 30 mm/s | 70 mm/s |

### A – Hľadanie minimálnej drsnosti

Podľa nášho regresného modelu drsnosť v skúmanom rozsahu rastie so zvyšovaním všetkých troch faktorov.

Preto sme najnižšiu predikovanú hodnotu dostali pri ich dolných hraniciach.

| Parameter | Nastavenie |
|---|---:|
| Výška vrstvy | **0,10 mm** |
| Hustota výplne | **20 %** |
| Rýchlosť tlače | **30 mm/s** |

Kontrolný výpočet v pôvodných jednotkách:

$$
\begin{aligned}
\hat R_a={}&-0{,}164309028+15{,}871614583(0{,}10)\\
&+0{,}006399306(20)+0{,}003692708(30)\\
&+0{,}126203125(0{,}10)(30)
\end{aligned}
$$

Výsledok:

$$
\boxed{\hat R_{a,\min}=2{,}040229\ \mu m}
$$

Z modelu nám teda vyšlo minimum približne **2,04 µm**.

Je to najnižšia predikovaná hodnota v skúmanom priestore. Neznamená to, že na skutočnej tlačiarni vždy dosiahneme presne takúto drsnosť.

### B – Dosiahnutie drsnosti 3 µm pri vyššej rýchlosti

V druhom príklade sme si stanovili cieľ:

$$
R_{a,\mathrm{cieľ}}=3{,}0\ \mu m
$$

Zvolili sme rýchlosť **70 mm/s** a hustotu výplne **20 %**.

Z regresnej rovnice sme potom vypočítali potrebnú výšku vrstvy.

Pôvodný model:

$$
\hat R_a=B_0+B_1x_1+B_2x_2+B_3x_3+B_{13}x_1x_3
$$

Po úprave na výšku vrstvy:

$$
x_1=
\frac{R_{a,\mathrm{cieľ}}-B_0-B_2x_2-B_3x_3}
{B_1+B_{13}x_3}
$$

Dosadenie:

$$
x_1=
\frac{3-(-0{,}164309028)-0{,}006399306(20)-0{,}003692708(70)}
{15{,}871614583+0{,}126203125(70)}
$$

Výsledok:

$$
\boxed{x_1=0{,}112436\ \mathrm{mm}}
$$

### Navrhnuté nastavenie

| Parameter | Hodnota |
|---|---:|
| Výška vrstvy | **0,112436 mm** |
| Hustota výplne | **20 %** |
| Rýchlosť tlače | **70 mm/s** |
| Predikovaná drsnosť | **3,000000 µm** |

Model nám teda ukazuje, že aj pri vyššej rýchlosti by sme mohli dosiahnuť drsnosť okolo 3 µm, ak použijeme dostatočne nízku výšku vrstvy.

Vypočítaná výška **0,112436 mm** je teoretická hodnota. Pri reálnej tlači by sme museli overiť, či ju tlačiareň umožňuje nastaviť, a výsledok následne zmerať.

### Zhodnotenie bodu 20

Najnižšiu predikovanú drsnosť sme získali pri nastavení:

**0,10 mm / 20 % / 30 mm/s**

Model pri tejto kombinácii predikuje:

$$
\boxed{R_{a,\min}=2{,}040229\ \mu m}
$$

Pri cieľovej drsnosti **3 µm** a rýchlosti **70 mm/s** nám vyšla potrebná výška vrstvy približne **0,112436 mm**.

Oba príklady ukazujú, že regresný model môžeme použiť nielen na predpovedanie výsledku, ale aj na výber vhodných parametrov tlače.

> **Na obhajobu:**
>
> - **Čo je optimalizácia?** Hľadanie nastavenia faktorov, pri ktorom model predikuje požadovaný výsledok.
> - **Kedy nám vyšla najmenšia drsnosť?** Pri 0,10 mm, 20 % a 30 mm/s.
> - **Aká je minimálna predikcia?** Približne 2,0402 µm.
> - **Ako sme vypočítali výšku vrstvy pre cieľ 3 µm?** Zvolili sme hustotu a rýchlosť, potom sme z regresnej rovnice vyjadrili výšku vrstvy.
> - **Prečo je dôležité výsledok overiť?** Regresný model predstavuje odhad. Reálna tlač môže mať odlišnú drsnosť.
>
> **Hlavný výsledok:** Minimum modelu je **2,0402 µm**. Pre cieľových **3 µm pri 70 mm/s** vyšla výška vrstvy **0,112436 mm** a hustota výplne **20 %**.

---

## Spoločný záver etapy 7

Pomocou regresného modelu sme najprv vypočítali drsnosť pri vybranom nastavení 3D tlače. Oba spôsoby výpočtu poskytli rovnaký výsledok **3,8298 µm**.

Následne sme model overili na 142 kontrolných pozorovaniach. Dosiahli sme priame validačné R² približne **84,03 %** a RMSE **0,7986 µm**.

Nakoniec sme model využili na výber nastavenia s najnižšou predikovanou drsnosťou a na výpočet parametrov pre požadovanú hodnotu 3 µm.

Výsledky sú užitočné pri plánovaní nastavenia tlače, no presnosť konkrétnej predikcie je potrebné potvrdiť skutočným meraním.

### Poznámka k údajom

Kontrolné pozorovania boli vyčlenené z publikovaného datasetu. Nie sú to nové merania vykonané priamo pri nastavení z bodu 18.

Pri rovnakých hodnotách našich troch faktorov sa mohol meniť aj vzor výplne. Táto skutočnosť predstavuje obmedzenie pri interpretácii štatistických výsledkov.

### Použité súbory

- `DoE_PLA_Roughness.ods`
- `data/01_faktory_2na3_64.csv`
- `data/03_kontrolne_merania_142.csv`
- `grafy/07_validacia_142_merani.png`
- `grafy/07_ttest_sklon.png`
- `grafy/07_ttest_absolutny_clen.png`

### Zdroj údajov

Aktepe, E., Ergün, U. (2026): *FDM 3D Printing Dataset: Printer Type, Materials, Process Parameters, and Tensile, Hardness and Roughness Test Results*. Mendeley Data, verzia 2.

DOI: https://doi.org/10.17632/zd6td6svd6.2
