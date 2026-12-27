
# Etapa 6: Grafy hlavných efektov a interakcií faktorov (Body 16 a 17)

> **Predmet:** MMPVE 2026 – Semestrálna práca DOE  
> **Experiment:** Úplný faktoriálny plán 2³  
> **Počet analyzovaných meraní:** 64 (8 kombinácií × 8 pozorovaní)  
> **Odozva:** Priemerná drsnosť povrchu Ra [µm]  
> **Hladina významnosti:** α = 0,05  
> **Podklad výpočtov:** `DoE_PLA_Roughness.ods`, hárky `2_MNS_Plny_a_Redukovany` a `6_Efekty_a_Interakcie`

## Bod 16 – Grafy hlavných efektov sledovaných faktorov (2 body)

### Teoretický základ

Graf hlavných efektov (Main Effects Plot) znázorňuje, ako sa mení priemerná hodnota odozvy pri zmene jedného faktora z dolnej úrovne (−1) na hornú úroveň (+1), pričom sa spriemerujú všetky kombinácie úrovní ostatných faktorov.

Hlavný efekt faktora vypočítame:

$$
E_j = \overline{y}_{j,+1} - \overline{y}_{j,-1}
$$

Kladný efekt znamená, že zvýšenie faktora je v analyzovaných údajoch spojené s nárastom priemernej odozvy.

Záporný efekt znamená jej pokles.

### Výpočet hlavných efektov

Na výpočet bolo použitých 64 nameraných hodnôt z faktoriálneho plánu 2³, pričom na každej úrovni jednotlivého faktora sa nachádza 32 pozorovaní.

| Faktor | Priemer −1 [µm] | Priemer +1 [µm] | Efekt [µm] |
|---|---:|---:|---:|
| A – Výška vrstvy (0,1 → 0,3 mm) | 2,5585 | 6,9948 | **+4,4364** |
| B – Hustota výplne (20 → 80 %) | 4,5847 | 4,9686 | **+0,3840** |
| C – Rýchlosť tlače (30 → 70 mm/s) | 4,1980 | 5,3553 | **+1,1573** |

### Grafické znázornenie

![Grafy hlavných efektov](./grafy/06_hlavne_efekty.png)

### Interpretácia výsledkov

**Faktor A – Výška vrstvy:**

Zvýšenie výšky vrstvy z 0,1 mm na 0,3 mm je spojené so zvýšením priemernej drsnosti približne o 4,436 µm.

Ide o faktor s najvýraznejším vplyvom. Pri väčšej výške vrstvy môžu vznikať výraznejšie nerovnosti povrchu.

**Faktor B – Hustota výplne:**

Zvýšenie hustoty výplne z 20 % na 80 % je spojené so zvýšením priemernej drsnosti približne o 0,384 µm.

Zo všetkých troch skúmaných faktorov má najmenší hlavný efekt.

**Faktor C – Rýchlosť tlače:**

Zvýšenie rýchlosti z 30 mm/s na 70 mm/s je spojené so zvýšením priemernej drsnosti približne o 1,157 µm.

Rýchlosť tlače predstavuje druhý najvýznamnejší faktor z hľadiska veľkosti hlavného efektu.

### Overenie výpočtu pomocou regresných koeficientov

V dvojúrovňovom faktoriálnom pláne je hlavný efekt dvojnásobkom príslušného regresného koeficientu úplného modelu:

$$
E_j = 2b_j
$$

Pre faktor A:

$$
E_A = 2 \cdot 2{,}218177083 = 4{,}436354166\ \mu m
$$

Pre faktor B:

$$
E_B = 2 \cdot 0{,}191979167 = 0{,}383958334\ \mu m
$$

Pre faktor C:

$$
E_C = 2 \cdot 0{,}578666667 = 1{,}157333334\ \mu m
$$

Výsledky z regresných koeficientov sa zhodujú s rozdielmi skupinových priemerov.

### Záver k bodu 16

Z porovnania hlavných efektov vyplýva poradie faktorov podľa absolútnej veľkosti ich účinku:

**Výška vrstvy (A) > Rýchlosť tlače (C) > Hustota výplne (B).**

Všetky tri faktory majú kladný hlavný efekt.

Z pohľadu minimalizácie drsnosti je preto vhodné uprednostniť nižšiu výšku vrstvy a nižšiu rýchlosť tlače.

Toto hodnotenie vychádza z pozorovaných priemerov, pričom interakcie faktorov sa posudzujú osobitne.

> **Na obhajobu:**
>
> - **Čo sme zisťovali?** Ktorý z troch parametrov FDM tlače najviac ovplyvňuje priemernú drsnosť povrchu Ra.
> - **Čo je hlavný efekt?** Rozdiel priemernej odozvy pri hornej (+1) a dolnej (−1) úrovni faktora.
> - **Ako sa počíta?** Od priemeru pri hornej úrovni odpočítame priemer pri dolnej úrovni.
> - **Koľko údajov sme použili?** Celkovo 64 pozorovaní, pričom pre každú úroveň jednotlivého faktora máme 32 hodnôt.
> - **Ktorý faktor má najväčší efekt?** Výška vrstvy A s efektom **+4,4364 µm**.
> - **Ktorý faktor má najmenší efekt?** Hustota výplne B s efektom **+0,3840 µm**.
> - **Ako interpretujeme graf?** Stúpajúca čiara znamená kladný efekt, klesajúca záporný efekt. Čím väčší rozdiel medzi koncovými hodnotami, tým väčší hlavný efekt.
> - **Prečo platí E = 2b?** Pretože rozdiel kódovaných úrovní +1 a −1 je 2, takže rozdiel predikovaných priemerov je dvojnásobkom regresného koeficientu.
> - **Znamená veľký efekt automaticky štatistickú významnosť?** Nie. Veľkosť efektu vyjadruje zmenu priemernej odozvy, zatiaľ čo štatistická významnosť sa overuje samostatnými testami a p-hodnotami.
> - **Je hustota výplne štatisticky významná?** V redukovanom modeli je jej p-hodnota približne 0,0237. Na hladine významnosti 0,05 je preto významná aj napriek najmenšiemu hlavnému efektu.
> - **Aké nastavenie je vhodné na zníženie drsnosti?** Predovšetkým nižšia výška vrstvy a nižšia rýchlosť tlače.
>
> **Hlavný výsledok:** Najväčší hlavný efekt má **výška vrstvy (+4,4364 µm)**, nasleduje **rýchlosť tlače (+1,1573 µm)** a **hustota výplne (+0,3840 µm)**.

---

## Bod 17 – Grafy interakcií sledovaných faktorov (3 body)

### Teoretický základ

Interakcia faktorov nastáva vtedy, keď vplyv jedného faktora na odozvu závisí od nastavenej úrovne druhého faktora.

Graf interakcie (Interaction Plot) obsahuje dve krivky, ktoré znázorňujú priebeh priemernej odozvy pri rôznych úrovniach druhého faktora.

- Približne rovnobežné čiary naznačujú slabú alebo nulovú interakciu.
- Rozbiehajúce sa alebo križujúce sa čiary naznačujú možnú interakciu.
- Štatistickú významnosť interakcie overujeme testom regresného koeficientu.

Pre tri faktory skúmame všetky párové interakcie:

- **A × B** – Výška vrstvy × Hustota výplne.
- **A × C** – Výška vrstvy × Rýchlosť tlače.
- **B × C** – Hustota výplne × Rýchlosť tlače.

### Grafické znázornenie

![Grafy interakcií faktorov](./grafy/06_interakcie.png)

### Interakcia A × B – Výška vrstvy × Hustota výplne

| Výška vrstvy | Hustota 20 % | Hustota 80 % |
|---|---:|---:|
| 0,1 mm | 2,2339 µm | 2,8830 µm |
| 0,3 mm | 6,9354 µm | 7,0542 µm |

Krivky majú rozdielne sklony, ale obe výrazne rastú so zvýšením výšky vrstvy.

Rozdiel sklonov naznačuje určitú interakciu, ktorá však podľa úplného faktoriálneho regresného modelu nie je štatisticky významná:

$$
p_{AB} \approx 0{,}113 > 0{,}05
$$

### Interakcia A × C – Výška vrstvy × Rýchlosť tlače

| Výška vrstvy | Rýchlosť 30 mm/s | Rýchlosť 70 mm/s |
|---|---:|---:|
| 0,1 mm | 2,2322 µm | 2,8847 µm |
| 0,3 mm | 6,1638 µm | 7,8259 µm |

Pri výške vrstvy **0,1 mm** zvýšenie rýchlosti z 30 na 70 mm/s zodpovedá nárastu priemernej drsnosti približne o **0,653 µm**.

Pri výške vrstvy **0,3 mm** je však nárast až **1,662 µm**.

To znamená, že účinok rýchlosti tlače je výraznejší pri väčšej výške vrstvy.

Interakcia A × C je štatisticky významná:

$$
p_{AC} \approx 0{,}003 < 0{,}05
$$

Preto zostala zachovaná aj v redukovanom regresnom modeli z predchádzajúcich etáp práce.

### Číselné overenie interakcie A × C

Pri nízkej výške vrstvy 0,1 mm:

$$
\Delta R_{a,C-} = 2{,}884796 - 2{,}232208
$$

$$
\Delta R_{a,C-} = 0{,}652588\ \mu m
$$

Pri vysokej výške vrstvy 0,3 mm:

$$
\Delta R_{a,C+} = 7{,}825896 - 6{,}163750
$$

$$
\Delta R_{a,C+} = 1{,}662146\ \mu m
$$

Rozdiel účinkov rýchlosti:

$$
\Delta_{\text{interakcia}} =
1{,}662146 - 0{,}652588
$$

$$
\boxed{\Delta_{\text{interakcia}} = 1{,}009558\ \mu m}
$$

Zvýšenie rýchlosti má teda pri vyššej výške vrstvy približne o 1,01 µm väčší účinok na drsnosť.

### Overenie interakcie regresným koeficientom

V dvojúrovňovom faktoriálnom pláne môžeme rozdiel účinkov dvoch faktorov vypočítať ako:

$$
\Delta_{\text{interakcia}} = 4b_{AC}
$$

Koeficient interakcie z úplného regresného modelu:

$$
b_{AC} = 0{,}25240625
$$

Po dosadení:

$$
\Delta_{\text{interakcia}} =
4 \cdot 0{,}25240625
$$

$$
\boxed{\Delta_{\text{interakcia}} = 1{,}009625\ \mu m}
$$

Výsledky z tabuľky a regresného koeficientu sú si veľmi blízke. Malý rozdiel vyplýva z presnosti použitých medzivýsledkov.

### Interakcia B × C – Hustota výplne × Rýchlosť tlače

| Hustota výplne | Rýchlosť 30 mm/s | Rýchlosť 70 mm/s |
|---|---:|---:|
| 20 % | 4,0027 µm | 5,1666 µm |
| 80 % | 4,3933 µm | 5,5440 µm |

Krivky sú takmer rovnobežné.

Zvýšenie rýchlosti tlače zodpovedá veľmi podobnému nárastu drsnosti pri oboch úrovniach hustoty výplne.

Interakcia B × C nie je štatisticky významná:

$$
p_{BC} \approx 0{,}968 > 0{,}05
$$

### Súhrn štatistickej významnosti interakcií

Hodnoty p boli získané vyhodnotením úplného faktoriálneho modelu obsahujúceho všetky hlavné efekty a interakcie.

| Interakcia | p-hodnota | Záver pri α = 0,05 |
|---|---:|---|
| A × B | 0,113 | Štatisticky nevýznamná |
| A × C | **0,003** | **Štatisticky významná** |
| B × C | 0,968 | Štatisticky nevýznamná |

### Hypotézy a rozhodnutie

Pre každú interakciu samostatne testujeme:

$$
H_0: \beta_{ij} = 0
$$

$$
H_1: \beta_{ij} \ne 0
$$

Koeficient βᵢⱼ predstavuje skutočný regresný koeficient príslušnej interakcie.

**Hladina významnosti:**

$$
\alpha = 0{,}05
$$

Rozhodovacie pravidlo:

- Ak **p < 0,05**, nulovú hypotézu zamietame.
- Ak **p ≥ 0,05**, nulovú hypotézu nezamietame.

**Výsledky:**

- **A × B:** p = 0,113 → nulovú hypotézu nezamietame.
- **A × C:** p = 0,003 → nulovú hypotézu zamietame.
- **B × C:** p = 0,968 → nulovú hypotézu nezamietame.

Štatisticky významná sa preukázala iba interakcia výšky vrstvy a rýchlosti tlače.

### Záver k bodu 17

Najvýznamnejšou interakciou je spoločné pôsobenie výšky vrstvy a rýchlosti tlače (A × C).

Pri väčšej výške vrstvy sa nepriaznivý vplyv zvýšenej rýchlosti tlače na kvalitu povrchu zosilňuje.

Z tohto dôvodu je pri nastavovaní parametrov FDM tlače potrebné zohľadňovať oba faktory súčasne.

Interakcie A × B a B × C sa na hladine významnosti 0,05 nepreukázali ako štatisticky významné.

Tieto výsledky sú v súlade s redukovaným regresným modelom použitým v predchádzajúcich etapách, ktorý obsahuje hlavné efekty A, B, C a interakciu A × C.

> **Na obhajobu:**
>
> - **Čo je interakcia faktorov?** Situácia, keď účinok jedného faktora na odozvu závisí od hodnoty druhého faktora.
> - **Ako rozpoznáme interakciu v grafe?** Ak sú čiary rovnobežné, interakcia je malá. Ak sa rozchádzajú, zbiehajú alebo križujú, môže medzi faktormi existovať interakcia.
> - **Ktoré interakcie sme skúmali?** A × B, A × C a B × C.
> - **Ktorá interakcia je štatisticky významná?** Výška vrstvy × Rýchlosť tlače, teda **A × C**.
> - **Aká je jej p-hodnota?** Približne **p = 0,003**, čo je menej ako α = 0,05.
> - **Čo znamená táto interakcia v praxi?** Pri väčšej výške vrstvy má zvýšenie rýchlosti tlače výraznejší vplyv na drsnosť povrchu.
> - **Ako to vieme dokázať číselne?** Pri výške vrstvy 0,1 mm spôsobí zvýšenie rýchlosti nárast drsnosti o 0,653 µm, zatiaľ čo pri výške vrstvy 0,3 mm je nárast približne 1,662 µm.
> - **Aký je rozdiel týchto účinkov?** Približne **1,01 µm**.
> - **Ako sa interakcia zapisuje v regresnom modeli?** Ako súčin faktorov, napríklad **b_AC · t₁ · t₃**.
> - **Prečo platí Δ = 4b_AC?** Pri porovnaní rozdielov účinkov medzi dvoma úrovňami faktorov sa v kódovanom dvojúrovňovom pláne koeficient interakcie násobí štyrmi.
> - **Prečo ostatné interakcie nie sú významné?** Pretože ich p-hodnoty sú väčšie ako 0,05.
> - **Prečo sme ponechali interakciu A × C v redukovanom modeli?** Pretože je štatisticky významná a pomáha vysvetľovať závislosť drsnosti od spoločného nastavenia výšky vrstvy a rýchlosti.
> - **Čo znamená hierarchický regresný model?** Ak v modeli ponecháme interakciu A × C, ponecháme aj hlavné efekty A a C.
> - **Čo je praktický záver?** Pri optimalizácii tlače nestačí posudzovať výšku vrstvy a rýchlosť samostatne. Treba zohľadniť ich kombináciu.
>
> **Hlavný výsledok:** Štatisticky významná je interakcia **A × C (p ≈ 0,003)**. Pri väčšej výške vrstvy sa účinok zvýšenej rýchlosti tlače na drsnosť zosilňuje.

---

## Spoločný záver etapy 6

### Bod 16 – Hlavné efekty

Z troch skúmaných parametrov má najväčší hlavný efekt **výška vrstvy (+4,4364 µm)**.

Nasleduje rýchlosť tlače (+1,1573 µm) a hustota výplne (+0,3840 µm).

Všetky tri faktory majú v analyzovaných údajoch kladný hlavný efekt.

### Bod 17 – Interakcie

Z troch skúmaných párových interakcií sa ako štatisticky významná preukázala iba **interakcia A × C**, teda výška vrstvy × rýchlosť tlače.

Pri väčšej výške vrstvy sa účinok zvýšenej rýchlosti tlače na drsnosť zosilňuje.

Výsledky podporujú použitie redukovaného regresného modelu obsahujúceho hlavné efekty A, B, C a interakciu A × C.

---

### Poznámka k metodike

Analyzovaných 64 hodnôt predstavuje údaje vybrané z publikovaného datasetu.

Pri rovnakých hodnotách troch skúmaných faktorov sa mohol meniť aj vzor výplne (*Infill Pattern*), ktorý nie je samostatným faktorom nášho regresného modelu.

Preto osem hodnôt v jednom bode plánu nemožno bez výhrady považovať za úplne identické experimentálne replikácie.

Táto skutočnosť predstavuje metodické obmedzenie pri interpretácii štatistických testov.

Hlavné efekty a grafy interakcií zobrazujú rozdiely priemerov v analyzovanom súbore údajov.

### Použité súbory

- Výpočtový zošit: `DoE_PLA_Roughness.ods`
- Trénovacie údaje: `data/01_faktory_2na3_64.csv`
- Graf hlavných efektov: `grafy/06_hlavne_efekty.png`
- Graf interakcií: `grafy/06_interakcie.png`

### Zdroj údajov

Aktepe, E., Ergün, U. (2026): *FDM 3D Printing Dataset: Printer Type, Materials, Process Parameters, and Tensile, Hardness and Roughness Test Results*. Mendeley Data, verzia 2.

DOI: https://doi.org/10.17632/zd6td6svd6.2
