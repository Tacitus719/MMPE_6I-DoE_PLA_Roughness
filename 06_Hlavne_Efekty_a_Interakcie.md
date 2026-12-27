
# Etapa 6: Grafy hlavných efektov a interakcií faktorov (Body 16 a 17)

> **Predmet:** MMPVE 2026 – Semestrálna práca DOE  
> **Experiment:** Faktoriálny plán 2³  
> **Počet pozorovaní:** 64 (8 kombinácií × 8 pozorovaní)  
> **Odozva:** Drsnosť povrchu Ra [µm]  
> **Hladina významnosti:** α = 0,05  
> **Výpočtový súbor:** `DoE_PLA_Roughness.ods`

## Bod 16 – Grafy hlavných efektov (2 body)

### Čo sme sledovali

V tejto časti sme porovnávali, ako jednotlivé parametre 3D tlače ovplyvňujú drsnosť povrchu. Sledovali sme výšku vrstvy, hustotu výplne a rýchlosť tlače.

Pre každý faktor sme vypočítali priemernú drsnosť pri jeho dolnej a hornej úrovni. Rozdiel týchto priemerov predstavuje hlavný efekt.

$$
E_j=\overline{y}_{j,+1}-\overline{y}_{j,-1}
$$

Ak je efekt kladný, pri vyššej úrovni faktora vychádza väčšia drsnosť. Pri zápornom efekte je to naopak.

### Výpočet hlavných efektov

Použili sme 64 pozorovaní z ôsmich kombinácií faktorov. Pri výpočte každého hlavného efektu sme porovnávali dve skupiny po 32 hodnotách.

| Faktor | Priemer pri −1 [µm] | Priemer pri +1 [µm] | Hlavný efekt [µm] |
|---|---:|---:|---:|
| A – Výška vrstvy (0,1 → 0,3 mm) | 2,5585 | 6,9948 | **+4,4364** |
| B – Hustota výplne (20 → 80 %) | 4,5847 | 4,9686 | **+0,3840** |
| C – Rýchlosť tlače (30 → 70 mm/s) | 4,1980 | 5,3553 | **+1,1573** |

### Graf hlavných efektov

![Grafy hlavných efektov](./grafy/06_hlavne_efekty.png)

Z grafu vidíme, že najvýraznejšie sa drsnosť mení pri výške vrstvy. Jej zvýšenie z 0,1 mm na 0,3 mm znamenalo nárast priemernej drsnosti približne o **4,44 µm**.

Druhý najväčší efekt má rýchlosť tlače. Pri zvýšení z 30 na 70 mm/s vzrástla priemerná drsnosť približne o **1,16 µm**.

Najmenší rozdiel sme zaznamenali pri hustote výplne. Zvýšenie z 20 % na 80 % predstavovalo nárast drsnosti približne o **0,38 µm**.

### Kontrola pomocou regresných koeficientov

Správnosť výsledkov sme si overili aj cez koeficienty regresného modelu.

V dvojúrovňovom faktoriálnom pláne platí:

$$
E_j=2b_j
$$

Pre jednotlivé faktory dostaneme:

$$
E_A=2\cdot2{,}218177083=4{,}436354166\ \mu m
$$

$$
E_B=2\cdot0{,}191979167=0{,}383958334\ \mu m
$$

$$
E_C=2\cdot0{,}578666667=1{,}157333334\ \mu m
$$

Hodnoty sa zhodujú s efektmi vypočítanými z priemerov.

### Zhodnotenie bodu 16

Podľa veľkosti hlavných efektov vyšlo toto poradie:

**Výška vrstvy (A) > Rýchlosť tlače (C) > Hustota výplne (B)**

Všetky tri efekty sú kladné. Ak teda chceme dosiahnuť menšiu drsnosť povrchu, podľa našich výsledkov je vhodné zvoliť predovšetkým nižšiu výšku vrstvy a nižšiu rýchlosť tlače.

Pri konečnom nastavovaní parametrov však musíme zohľadniť aj ich vzájomné pôsobenie, ktorému sa venujeme v ďalšom bode.

> **Na obhajobu:**
>
> - **Čo je hlavný efekt?** Rozdiel priemernej drsnosti pri hornej a dolnej úrovni jedného faktora.
> - **Ako sme ho vypočítali?** Od priemeru pri +1 sme odpočítali priemer pri −1.
> - **Ktorý faktor má najväčší vplyv?** Výška vrstvy s efektom +4,4364 µm.
> - **Čo znamená kladný efekt?** Pri zvýšení daného parametra sa v našich údajoch zvýšila aj priemerná drsnosť.
> - **Prečo platí E = 2b?** Pretože medzi kódovanými úrovňami −1 a +1 je rozdiel 2.
> - **Je najmenší efekt automaticky nevýznamný?** Nie. Veľkosť efektu a jeho štatistická významnosť sú dve rôzne veci. Hustota výplne je v našom redukovanom modeli štatisticky významná pri p približne 0,0237.
>
> **Hlavný výsledok:** Najviac ovplyvňuje drsnosť výška vrstvy. Menší, ale stále zreteľný efekt má rýchlosť tlače. Najmenší hlavný efekt má hustota výplne.

---

## Bod 17 – Grafy interakcií faktorov (3 body)

### Čo sme sledovali

Pri hlavných efektoch sme posudzovali každý parameter samostatne. Teraz nás zaujímalo, či sa jeho vplyv mení podľa nastavenia ďalšieho parametra.

Takéto spoločné pôsobenie dvoch faktorov nazývame **interakcia**.

V grafe interakcií sledujeme najmä priebeh čiar. Ak sú približne rovnobežné, interakcia je malá. Ak sa rozchádzajú alebo križujú, môže byť výraznejšia.

Skúmali sme tri dvojice faktorov:

- **A × B** – Výška vrstvy × Hustota výplne
- **A × C** – Výška vrstvy × Rýchlosť tlače
- **B × C** – Hustota výplne × Rýchlosť tlače

### Grafy interakcií

![Grafy interakcií faktorov](./grafy/06_interakcie.png)

### Interakcia A × B – Výška vrstvy a hustota výplne

| Výška vrstvy | Hustota 20 % | Hustota 80 % |
|---|---:|---:|
| 0,1 mm | 2,2339 µm | 2,8830 µm |
| 0,3 mm | 6,9354 µm | 7,0542 µm |

Pri oboch úrovniach hustoty výplne drsnosť výrazne rastie so zvýšením výšky vrstvy. Sklony čiar sa trochu líšia, takže určitá interakcia je viditeľná.

Jej p-hodnota však vyšla približne **0,113**. Keďže je väčšia ako 0,05, štatistická významnosť tejto interakcie sa nepotvrdila.

### Interakcia A × C – Výška vrstvy a rýchlosť tlače

| Výška vrstvy | Rýchlosť 30 mm/s | Rýchlosť 70 mm/s |
|---|---:|---:|
| 0,1 mm | 2,2322 µm | 2,8847 µm |
| 0,3 mm | 6,1638 µm | 7,8259 µm |

Pri tejto kombinácii sme zaznamenali výraznejší rozdiel.

Ak je výška vrstvy **0,1 mm**, zvýšenie rýchlosti z 30 na 70 mm/s zvýši priemernú drsnosť približne o 0,65 µm.

Pri výške vrstvy **0,3 mm** je nárast drsnosti pri rovnakej zmene rýchlosti už približne 1,66 µm.

To znamená, že rýchlosť tlače má väčší vplyv na drsnosť pri hrubšej vrstve.

Vypočítané rozdiely:

$$
\Delta R_{a,C-}=2{,}884796-2{,}232208
=0{,}652588\ \mu m
$$

$$
\Delta R_{a,C+}=7{,}825896-6{,}163750
=1{,}662146\ \mu m
$$

Rozdiel medzi týmito účinkami je približne:

$$
\Delta_{\mathrm{interakcia}}\approx1{,}01\ \mu m
$$

Výsledok sme porovnali aj s regresným koeficientom interakcie.

Pre dvojúrovňový plán platí:

$$
\Delta_{\mathrm{interakcia}}=4b_{AC}
$$

$$
4\cdot0{,}25240625=1{,}009625\ \mu m
$$

Oba postupy ukazujú, že zmena účinku rýchlosti je približne **1,01 µm**.

Interakcia A × C má p-hodnotu približne **0,003**, takže je na hladine významnosti 0,05 štatisticky významná.

Preto sme ju ponechali aj v redukovanom regresnom modeli.

### Interakcia B × C – Hustota výplne a rýchlosť tlače

| Hustota výplne | Rýchlosť 30 mm/s | Rýchlosť 70 mm/s |
|---|---:|---:|
| 20 % | 4,0027 µm | 5,1666 µm |
| 80 % | 4,3933 µm | 5,5440 µm |

Pri tejto dvojici sú čiary takmer rovnobežné. Zvýšenie rýchlosti má veľmi podobný účinok pri oboch úrovniach hustoty výplne.

Tomu zodpovedá aj p-hodnota **0,968**, ktorá je výrazne vyššia ako 0,05.

Interakcia B × C sa teda nepreukázala ako štatisticky významná.

### Štatistické vyhodnotenie interakcií

Pri každej interakcii sme testovali hypotézy:

$$
H_0:\beta_{ij}=0
$$

$$
H_1:\beta_{ij}\ne0
$$

Nulová hypotéza predpokladá, že príslušná interakcia nemá štatisticky významný účinok.

Použili sme hladinu významnosti:

$$
\alpha=0{,}05
$$

Výsledky z úplného regresného modelu:

| Interakcia | p-hodnota | Rozhodnutie |
|---|---:|---|
| A × B | 0,113 | H₀ nezamietame |
| A × C | **0,003** | **H₀ zamietame** |
| B × C | 0,968 | H₀ nezamietame |

Štatisticky významná vyšla iba interakcia **A × C**.

### Zhodnotenie bodu 17

Zistili sme, že výška vrstvy a rýchlosť tlače sa pri ovplyvňovaní drsnosti navzájom dopĺňajú.

Pri väčšej výške vrstvy sa zvýšenie rýchlosti prejaví výraznejším zhoršením drsnosti. Preto pri hľadaní vhodného nastavenia nestačí hodnotiť tieto dva parametre úplne oddelene.

Interakcie A × B a B × C sa na zvolenej hladine významnosti nepotvrdili.

Naše výsledky sú v súlade s redukovaným regresným modelom, ktorý obsahuje hlavné efekty A, B, C a interakciu A × C.

> **Na obhajobu:**
>
> - **Čo je interakcia?** Keď účinok jedného faktora závisí od hodnoty druhého faktora.
> - **Ako ju vidíme v grafe?** Čiary nie sú rovnobežné. Rozdiel medzi ich sklonmi naznačuje spoločné pôsobenie faktorov.
> - **Ktorá interakcia vyšla významná?** Výška vrstvy a rýchlosť tlače, teda A × C.
> - **Ako sme to overili?** Jej p-hodnota vyšla približne 0,003, čo je menej ako 0,05.
> - **Čo to znamená v praxi?** Pri hrubšej vrstve zvýšenie rýchlosti zhoršuje drsnosť výraznejšie.
> - **Prečo je v modeli člen A × C?** Pretože táto interakcia je štatisticky významná. V hierarchickom modeli zároveň ponechávame aj hlavné efekty A a C.
>
> **Hlavný výsledok:** Výška vrstvy a rýchlosť tlače sa navzájom ovplyvňujú. Pri nastavovaní tlače preto musíme brať do úvahy ich kombináciu.

---

## Spoločný záver etapy 6

Pri porovnaní hlavných efektov sme zistili, že najväčší vplyv na drsnosť má **výška vrstvy**. Druhým faktorom podľa veľkosti efektu je rýchlosť tlače a najmenší hlavný efekt má hustota výplne.

Z grafov interakcií sa ako významná ukázala kombinácia **výšky vrstvy a rýchlosti tlače**.

Ak chceme dosiahnuť kvalitnejší povrch, podľa nášho modelu je vhodné používať najmä nižšiu výšku vrstvy a primerane nastavenú rýchlosť tlače.

### Poznámka k údajom

Použité údaje pochádzajú z publikovaného datasetu. Pri rovnakých hodnotách našich troch faktorov sa mohol meniť aj vzor výplne (*Infill Pattern*).

Osem pozorovaní pri jednej kombinácii preto nemusí predstavovať osem úplne rovnakých experimentálnych opakovaní. Ide o obmedzenie, ktoré treba zohľadniť najmä pri interpretácii štatistických testov.

### Použité súbory

- `DoE_PLA_Roughness.ods`
- `data/01_faktory_2na3_64.csv`
- `grafy/06_hlavne_efekty.png`
- `grafy/06_interakcie.png`

### Zdroj údajov

Aktepe, E., Ergün, U. (2026): *FDM 3D Printing Dataset: Printer Type, Materials, Process Parameters, and Tensile, Hardness and Roughness Test Results*. Mendeley Data, verzia 2.

DOI: https://doi.org/10.17632/zd6td6svd6.2
