
# Etapa 6: Grafy hlavných efektov a interakcií faktorov (Body 16 a 17)

> **Predmet:** MMPVE 2026 – Semestrálna práca DOE  
> **Experiment:** Úplný faktoriálny plán 2³  
> **Počet analyzovaných meraní:** 64 (8 kombinácií × 8 pozorovaní)  
> **Odozva:** Priemerná drsnosť povrchu Ra [µm]  
> **Hladina významnosti:** α = 0,05

## Bod 16 – Grafy hlavných efektov sledovaných faktorov (2 body)

### Teoretický základ

Graf hlavných efektov (Main Effects Plot) znázorňuje, ako sa mení priemerná hodnota odozvy pri zmene jedného faktora z dolnej úrovne (−1) na hornú úroveň (+1), pričom sa spriemerujú všetky kombinácie úrovní ostatných faktorov.

Hlavný efekt faktora vypočítame:

$$
E_j = \overline{y}_{j,+1} - \overline{y}_{j,-1}
$$

Kladný efekt znamená, že zvýšenie faktora je v analyzovaných údajoch spojené s nárastom priemernej odozvy. Záporný efekt znamená jej pokles.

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

**Faktor A – Výška vrstvy:** Zvýšenie výšky vrstvy z 0,1 mm na 0,3 mm je spojené so zvýšením priemernej drsnosti približne o 4,436 µm. Ide o faktor s najvýraznejším vplyvom. Pri väčšej výške vrstvy môžu vznikať výraznejšie nerovnosti povrchu.

**Faktor B – Hustota výplne:** Zvýšenie hustoty výplne z 20 % na 80 % je spojené so zvýšením priemernej drsnosti približne o 0,384 µm. Zo všetkých troch skúmaných faktorov má najmenší hlavný efekt.

**Faktor C – Rýchlosť tlače:** Zvýšenie rýchlosti z 30 mm/s na 70 mm/s je spojené so zvýšením priemernej drsnosti približne o 1,157 µm. Rýchlosť tlače predstavuje druhý najvýznamnejší faktor z hľadiska veľkosti hlavného efektu.

### Záver k bodu 16

Z porovnania hlavných efektov vyplýva poradie faktorov podľa absolútnej veľkosti ich účinku:

**Výška vrstvy (A) > Rýchlosť tlače (C) > Hustota výplne (B).**

Všetky tri faktory majú kladný hlavný efekt. Z pohľadu minimalizácie drsnosti je preto vhodné uprednostniť nižšiu výšku vrstvy a nižšiu rýchlosť tlače. Toto hodnotenie vychádza z pozorovaných priemerov, pričom interakcie faktorov sa posudzujú osobitne.

### Pointa na obhajobu – Bod 16

**Čo sme zisťovali?**

Zisťovali sme, ktorý z troch skúmaných parametrov FDM 3D tlače má najväčší vplyv na priemernú drsnosť povrchu Ra.

**Ako sme vypočítali hlavný efekt?**

Od priemernej hodnoty drsnosti pri hornej úrovni faktora (+1) sme odpočítali priemernú hodnotu pri dolnej úrovni (−1).

Napríklad pre výšku vrstvy:

$$
E_A = 6,994823 - 2,558469 = 4,436354\ \mu m
$$

**Prečo je hlavný efekt dvojnásobkom regresného koeficientu?**

Pri dvojúrovňovom faktoriálnom pláne používame kódované hodnoty −1 a +1. Rozdiel medzi týmito úrovňami je 2, preto platí:

$$
E_A = 2b_A
$$

Napríklad:

$$
2 \cdot 2,218177 = 4,436354
$$

Tým vieme overiť správnosť vypočítaného efektu.

**Ako interpretujeme graf?**

- Stúpajúca priamka znamená kladný hlavný efekt.
- Klesajúca priamka znamená záporný hlavný efekt.
- Čím väčší je rozdiel medzi koncovými hodnotami, tým väčší je hlavný efekt.

**Ktorý faktor je najdôležitejší?**

Výška vrstvy, pretože jej efekt dosiahol +4,4364 µm. Najmenší efekt má hustota výplne (+0,3840 µm).

**Znamená veľký efekt automaticky štatistickú významnosť?**

Nie. Veľkosť efektu vyjadruje zmenu priemernej odozvy. Štatistickú významnosť posudzujeme samostatne pomocou testov a p-hodnôt.

> **Zapamätať na obhajobu:** Najväčší vplyv na drsnosť má výška vrstvy, potom rýchlosť tlače a nakoniec hustota výplne. Hlavný efekt počítame ako rozdiel priemerov na hornej a dolnej úrovni faktora.

---

## Bod 17 – Grafy interakcií sledovaných faktorov (3 body)

### Teoretický základ

Interakcia faktorov nastáva vtedy, keď vplyv jedného faktora na odozvu závisí od nastavenej úrovne druhého faktora.

Graf interakcie (Interaction Plot) obsahuje dve krivky, ktoré znázorňujú priebeh priemernej odozvy pri rôznych úrovniach druhého faktora.

- Približne rovnobežné čiary naznačujú slabú alebo nulovú interakciu.
- Rozbiehajúce sa alebo križujúce sa čiary naznačujú možnú interakciu.
- Štatistickú významnosť interakcie overujeme testom regresného koeficientu.

Pre tri faktory skúmame všetky párové interakcie: AB, AC a BC.

### Grafické znázornenie

![Grafy interakcií faktorov](./grafy/06_interakcie.png)

### Interakcia A × B – Výška vrstvy × Hustota výplne

| Výška vrstvy | Hustota 20 % | Hustota 80 % |
|---|---:|---:|
| 0,1 mm | 2,2339 µm | 2,8830 µm |
| 0,3 mm | 6,9354 µm | 7,0542 µm |

Krivky majú rozdielne sklony, ale obe výrazne rastú so zvýšením výšky vrstvy. Rozdiel sklonov naznačuje určitú interakciu, ktorá však podľa úplného faktoriálneho regresného modelu nie je štatisticky významná (p ≈ 0,113 > 0,05).

### Interakcia A × C – Výška vrstvy × Rýchlosť tlače

| Výška vrstvy | Rýchlosť 30 mm/s | Rýchlosť 70 mm/s |
|---|---:|---:|
| 0,1 mm | 2,2322 µm | 2,8847 µm |
| 0,3 mm | 6,1638 µm | 7,8259 µm |

Pri výške vrstvy 0,1 mm zvýšenie rýchlosti tlače zodpovedá nárastu priemernej drsnosti približne o 0,653 µm. Pri výške vrstvy 0,3 mm je však nárast až 1,662 µm.

To znamená, že účinok rýchlosti tlače je výraznejší pri väčšej výške vrstvy.

Interakcia A × C je štatisticky významná (p ≈ 0,003 < 0,05). Preto zostala zachovaná aj v redukovanom regresnom modeli z predchádzajúcich etáp práce.

### Interakcia B × C – Hustota výplne × Rýchlosť tlače

| Hustota výplne | Rýchlosť 30 mm/s | Rýchlosť 70 mm/s |
|---|---:|---:|
| 20 % | 4,0027 µm | 5,1666 µm |
| 80 % | 4,3933 µm | 5,5440 µm |

Krivky sú takmer rovnobežné. Zvýšenie rýchlosti tlače zodpovedá veľmi podobnému nárastu drsnosti pri oboch úrovniach hustoty výplne.

Interakcia B × C nie je štatisticky významná (p ≈ 0,968 > 0,05).

### Súhrn štatistickej významnosti interakcií

Hodnoty p boli získané vyhodnotením úplného faktoriálneho modelu obsahujúceho všetky hlavné efekty a interakcie.

| Interakcia | p-hodnota | Záver pri α = 0,05 |
|---|---:|---|
| A × B | 0,113 | Nevýznamná |
| A × C | **0,003** | **Štatisticky významná** |
| B × C | 0,968 | Nevýznamná |

### Záver k bodu 17

Najvýznamnejšou interakciou je spoločné pôsobenie výšky vrstvy a rýchlosti tlače (A × C).

Pri väčšej výške vrstvy sa nepriaznivý vplyv zvýšenej rýchlosti tlače na kvalitu povrchu zosilňuje. Z tohto dôvodu je pri nastavovaní parametrov FDM tlače potrebné zohľadňovať oba faktory súčasne.

Interakcie A × B a B × C sa na hladine významnosti 0,05 nepreukázali ako štatisticky významné.

Tieto výsledky sú v súlade s redukovaným regresným modelom použitým v predchádzajúcich etapách, ktorý obsahuje hlavné efekty A, B, C a interakciu A × C.

### Pointa na obhajobu – Bod 17

**Čo je interakcia faktorov?**

Interakcia znamená, že účinok jedného faktora závisí od hodnoty druhého faktora. Faktory teda nepôsobia úplne nezávisle.

**Ako rozpoznáme interakciu v grafe?**

Ak sú čiary približne rovnobežné, interakcia je malá. Ak sa čiary rozchádzajú, zbiehajú alebo križujú, môže medzi faktormi existovať interakcia.

**Ktorá interakcia je v našom experimente významná?**

Interakcia A × C, teda výška vrstvy × rýchlosť tlače.

Jej p-hodnota je približne 0,003, čo je menej ako hladina významnosti α = 0,05.

**Ako dokážeme interakciu A × C číselne vysvetliť?**

Pri nízkej výške vrstvy 0,1 mm:

$$
\Delta R_{a,C-} = 2,884796 - 2,232208 = 0,652588\ \mu m
$$

Pri vysokej výške vrstvy 0,3 mm:

$$
\Delta R_{a,C+} = 7,825896 - 6,163750 = 1,662146\ \mu m
$$

Rozdiel týchto účinkov:

$$
1,662146 - 0,652588 = 1,009558\ \mu m
$$

Pri vyššej výške vrstvy má teda zvýšenie rýchlosti podstatne väčší vplyv na drsnosť.

**Ako súvisí interakcia s regresným modelom?**

Párová interakcia faktorov A a C sa zapisuje ako súčin kódovaných faktorov:

$$
b_{AC} \cdot t_A \cdot t_C
$$

V našom modeli je koeficient tejto interakcie približne:

$$
b_{AC} = 0,252406
$$

Pre dvojúrovňový plán platí:

$$
\Delta_{\text{interakcia}} = 4b_{AC}
$$

Teda približne:

$$
4 \cdot 0,252406 = 1,009624\ \mu m
$$

Drobné rozdiely oproti výpočtu z priemerov sú spôsobené zaokrúhľovaním použitých hodnôt.

**Prečo ostatné interakcie nezostali v modeli?**

Pretože interakcie A × B a B × C majú p-hodnoty väčšie ako 0,05, a preto sa ich štatistická významnosť na zvolenej hladine nepotvrdila.

**Prečo je náš regresný model hierarchický?**

Pretože ak v modeli ponecháme interakciu A × C, musíme ponechať aj samostatné členy A a C, aj keby niektorý z nich nebol štatisticky významný.

**Čo znamená štatisticky významná interakcia v praxi?**

Pri hľadaní vhodných parametrov tlače nestačí posudzovať iba výšku vrstvy a rýchlosť samostatne. Ich spoločná kombinácia ovplyvňuje výslednú drsnosť povrchu.

> **Zapamätať na obhajobu:** Najdôležitejšia interakcia je výška vrstvy × rýchlosť tlače. Pri väčšej výške vrstvy sa účinok zvýšenia rýchlosti na drsnosť zosilňuje. Preto je potrebné oba parametre optimalizovať spoločne.

---

### Poznámka k použitej metodike

Analyzovaných 64 hodnôt predstavuje údaje vybrané z publikovaného datasetu. Pri rovnakých troch skúmaných faktoroch sa mohol meniť aj vzor výplne (Infill Pattern), ktorý nie je samostatným faktorom nášho regresného modelu.

Preto osem hodnôt v jednom bode plánu nemožno bez výhrady považovať za úplne identické experimentálne replikácie. Táto skutočnosť predstavuje metodické obmedzenie pri interpretácii štatistických testov.

Hlavné efekty a grafy interakcií zobrazujú rozdiely priemerov v analyzovanom súbore údajov.

### Zdroj údajov

Aktepe, E., Ergün, U. (2026): *FDM 3D Printing Dataset: Printer Type, Materials, Process Parameters, and Tensile, Hardness and Roughness Test Results*. Mendeley Data, verzia 2. DOI: 10.17632/zd6td6svd6.2.

Výpočty vychádzajú zo súboru `data/01_faktory_2na3_64.csv` v spoločnom GitHub repozitári. Grafy zobrazujú aritmetické priemery z publikovaných meraní.
