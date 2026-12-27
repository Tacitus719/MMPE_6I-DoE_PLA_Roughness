# Etapa 6: Hlavné efekty faktorov a grafy interakcií (Body 16 a 17)

> **Téma:** Vplyv parametrov FDM 3D tlače materiálu **PLA+** (`closed`) na priemernú drsnosť povrchu **$R_a$ ($\mu\text{m}$)**  
> **Body zadania (`MMPVE_2026`):**  
> - **Bod 16 (2 body):** *Vypočítajte a zobrazte grafy hlavných efektov sledovaných faktorov (main effect plots). Grafy porovnajte a interpretujte.*  
> - **Bod 17 (3 body):** *Zobrazte efekt interakcií sledovaných faktorov (interaction plots) a interpretujte ich.*  
> **Overovací skript:** `scripts/06_effects_and_interactions.py`  
> **Grafy:** `grafy/06_hlavne_efekty.png`, `grafy/06_interakcie.png`

---

## 1. Praktická teória (čo a prečo rátame — na ústnu obhajobu)

### Čo je hlavný efekt faktora (Bod 16)?
**Hlavný efekt** faktora $j$ hovorí, o koľko sa v priemere zmení odozva $R_a$, keď prepneme daný faktor z jeho dolnej úrovne ($t_j = -1$) na hornú úroveň ($t_j = +1$), zatiaľ čo ostatné faktory prebehnú všetkými svojimi kombináciami:

$$\text{ef}(j) = \bar{y}_{j(+1)} - \bar{y}_{j(-1)}$$

* **Kľúčová väzba na regresný model z Etapy 2:** V ortogonálnom pláne $2^3$ platí presná rovnosť:
  $$\text{ef}(j) = 2 \cdot b_j$$
  Prečo práve dvojnásobok? Pretože regresný koeficient $b_j$ vyjadruje zmenu odozvy pri posune o **1 kódovanú jednotku** (napr. z $0$ na $+1$), zatiaľ čo hlavný efekt pokrýva celý rozsah faktora z $-1$ na $+1$, teda **2 kódované jednotky**!
* **Zlaté pravidlo pri vykresľovaní grafov hlavných efektov:** Všetky tri grafy musia mať **rovnakú mierku osi $y$** (u nás `1,8` až `7,8 μm`). Keby mal každý graf vlastnú automatickú mierku, aj slabý faktor (`Infill`) by vyzeral rovnako strmo ako dominantný faktor (`Layer Thickness`), čo by opticky skreslilo interpretáciu.
* **Bonusová kontrola linearity:** Keď do stredu každého grafu ($t_j = 0$) dokreslíme priemer centrového bodu $\bar{y}_C = 4{,}669\;\mu\text{m}$, leží takmer presne na spojnici medzi $-1$ a $+1$ (a blízko celkového priemeru rohov $\bar{y}_F = 4{,}777\;\mu\text{m}$). To vizuálne potvrdzuje výsledok testu krivosti z Bodu 11 ($p = 0{,}682$).

### Čo je interakcia a ako ju spoznáme v grafe (Bod 17)?
**Interakcia** dvoch faktorov (napr. $A \times C$) znamená, že **účinok jedného faktora závisí od toho, na akej úrovni je nastavený druhý faktor**.

* **Rovnobežné čiary** $\Rightarrow$ **žiadna interakcia** (faktory pôsobia nezávisle, ich účinky sa len jednoducho sčítajú).
* **Nerovnobežné (rozbiehajúce sa alebo krížiace sa) čiary** $\Rightarrow$ **prítomná interakcia** (faktory sa navzájom zosilňujú alebo oslabujú).
* **Výpočet interakčného efektu:** Ak $\Delta_{-}$ je sklon (zmena $R_a$ pri prechode faktora $X$ z $-1$ na $+1$) pri dolnej úrovni druhého faktora a $\Delta_{+}$ je sklon pri jeho hornej úrovni, potom:
  $$\text{ef}(XY) = \frac{\Delta_{+} - \Delta_{-}}{2} = 2 \cdot b_{XY}$$

---

## 2. Výsledky — Bod 16: Hlavné efekty a Pareto diagram

Výpočet na $n = 64$ rohových meraniach ($32$ meraní na dolnej úrovni $-1$, $32$ meraní na hornej úrovni $+1$; celkový priemer $\bar{y}_F = 4{,}776646\;\mu\text{m}$, centrový priemer $\bar{y}_C = 4{,}669143\;\mu\text{m}$):

| Faktor | Dolná úroveň ($-1$) | Horná úroveň ($+1$) | $\bar{y}(-1)$ ($\mu\text{m}$) | $\bar{y}(+1)$ ($\mu\text{m}$) | Hlavný efekt $\text{ef} = \bar{y}_+ - \bar{y}_-$ | Kontrola $2 \cdot b_j$ | Poradie vplyvu |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A: Výška vrstvy (`LT`, $t_1$)** | `0,1 mm` | `0,3 mm` | `2,558469` | `6,994823` | **`+4,436354`** | `+4,436354` | **1. (dominantný)** |
| **C: Rýchlosť tlače (`Speed`, $t_3$)** | `30 mm/s` | `70 mm/s` | `4,197979` | `5,355313` | **`+1,157333`** | `+1,157333` | **2. (stredný)** |
| **B: Hustota výplne (`Infill`, $t_2$)** | `20 %` | `80 %` | `4,584667` | `4,968625` | **`+0,383958`** | `+0,383958` | **3. (slabý)** |

![Grafy hlavných efektov a Pareto diagram](grafy/06_hlavne_efekty.png)

### Slovná a fyzikálna interpretácia (Bod 16)
1. **Všetky tri hlavné efekty sú kladné** — zvýšenie ktoréhokoľvek z troch faktorov z dolnej úrovne na hornú v priemere **zvyšuje** drsnosť povrchu $R_a$ (zhoršuje hladkosť povrchu).
2. **Výška vrstvy (`LT`, $t_1$)** má absolútne **najstrmší sklon a dominantný vplyv** ($\text{ef}(t_1) = +4{,}436\;\mu\text{m}$, $|t_0| = 26{,}92$). Je **3,8× silnejšia** než rýchlosť tlače a **11,6× silnejšia** než hustota výplne.
   * *Fyzikálny dôvod (FDM 3D tlač):* Bočná stena FDM výtlačku sa skladá z naukladaných zaoblených vlákien (tzv. *staircase effect*). Väčšia výška vrstvy priamo zväčšuje hĺbku drážok medzi susednými vrstvami, čo geometricky diktuje výsledné $R_a$.
3. **Rýchlosť tlače (`Speed`, $t_3$)** je druhý najdôležitejší faktor ($\text{ef}(t_3) = +1{,}157\;\mu\text{m}$, $|t_0| = 7{,}02$).
   * *Fyzikálny dôvod:* Pri vysokej rýchlosti tlače (`70 mm/s`) dochádza k väčším vibráciám tlačovej hlavy (*ringing/ghosting*) a nestabilnejšiemu ukladaniu taveniny na perimetri.
4. **Hustota výplne (`Infill`, $t_2$)** má najplochejšiu čiaru ($\text{ef}(t_2) = +0{,}384\;\mu\text{m}$, $|t_0| = 2{,}33$), hoci na hladine $\alpha = 0{,}05$ je stále tesne štatisticky významná ($p = 0{,}0234$).
   * *Fyzikálny dôvod:* Výplň sa nachádza vo vnútri súčiastky a vonkajšiu stenu ovplyvňuje len nepriamo (mierne odlišným tepelným zmršťovaním a vnútornou oporou perimetrov).
5. **Pareto diagram** navyše odhaľuje zaujímavý poznatok: dvojfaktorová interakcia **`LT × Speed`** ($|t_0| = 3{,}06$, $\text{ef} = +0{,}505\;\mu\text{m}$) je **silnejšia** než samotný hlavný efekt hustoty výplne (`Infill`, $|t_0| = 2{,}33$).

---

## 3. Výsledky — Bod 17: Grafy dvojfaktorových interakcií

Každý z 4 bodov v nasledujúcich grafoch predstavuje priemer z $n = 16$ meraní:

| Dvojica faktorov | Sklon pri dolnej úrovni $\Delta(-1)$ | Sklon pri hornej úrovni $\Delta(+1)$ | Rozdiel sklonov $\Delta_+ - \Delta_-$ | Interakčný efekt $\text{ef} = 2 b_{ij}$ | $p$-hodnota (plný model) | Geometria čiar a záver |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`LT × Infill`** ($t_1 \times t_2$) | `+4,7015 μm` | `+4,1712 μm` | `-0,5303 μm` | `-0,2651 μm` | `0,1132` | Takmer rovnobežné — **nevýznamná** |
| **`LT × Speed`** ($t_1 \times t_3$) | **`+3,9315 μm`** | **`+4,9412 μm`** | **`+1,0096 μm`** | **`+0,5048 μm`** | **`0,0034`** | **Rozbiehajú sa — VÝZNAMNÁ** |
| **`Infill × Speed`** ($t_2 \times t_3$) | `+0,3905 μm` | `+0,3774 μm` | `-0,0132 μm` | `-0,0066 μm` | `0,9683` | Prakticky rovnobežné — **nevýznamná** |

### Detailné priemery kombinácií ($n = 16$ na bod)

* **`LT × Speed` (významná interakcia):**
  * Pri `Speed = 30 mm/s` ($-1$): `LT = 0,1 mm` $\rightarrow$ **`2,232 μm`**, `LT = 0,3 mm` $\rightarrow$ **`6,164 μm`** ($\Delta = +3{,}932\;\mu\text{m}$).
  * Pri `Speed = 70 mm/s` ($+1$): `LT = 0,1 mm` $\rightarrow$ **`2,885 μm`**, `LT = 0,3 mm` $\rightarrow$ **`7,826 μm`** ($\Delta = +4{,}941\;\mu\text{m}$).
* **`LT × Infill` (nevýznamná):**
  * Pri `Infill = 20 %` ($-1$): `2,234 μm` $\rightarrow$ `6,935 μm` ($\Delta = +4{,}702\;\mu\text{m}$).
  * Pri `Infill = 80 %` ($+1$): `2,883 μm` $\rightarrow$ `7,054 μm` ($\Delta = +4{,}171\;\mu\text{m}$).
* **`Infill × Speed` (nevýznamná):**
  * Pri `Speed = 30 mm/s` ($-1$): `4,003 μm` $\rightarrow$ `4,393 μm` ($\Delta = +0{,}391\;\mu\text{m}$).
  * Pri `Speed = 70 mm/s` ($+1$): `5,167 μm` $\rightarrow$ `5,544 μm` ($\Delta = +0{,}377\;\mu\text{m}$).

![Grafy dvojfaktorových interakcií](grafy/06_interakcie.png)

### Slovná a fyzikálna interpretácia (Bod 17)
1. **Interakcia `LT × Speed` ($t_1 \times t_3$) je štatisticky významná ($p = 0{,}0034$) a synergická (kladná):**
   * Čiary sa smerom doprava zreteľne **rozbiehajú**.
   * Pri tenkej vrstve (`LT = 0,1 mm`) spôsobí zrýchlenie tlače z `30` na `70 mm/s` len mierny nárast drsnosti o **`+0,65 μm`** (`2,23` $\rightarrow$ `2,88 μm`).
   * Pri hrubej vrstve (`LT = 0,3 mm`) však to isté zrýchlenie z `30` na `70 mm/s` zhorší drsnosť až o **`+1,66 μm`** (`6,16` $\rightarrow$ `7,83 μm`) — teda takmer **2,5× viac**!
   * *Fyzikálne vysvetlenie:* Pri hrubej vrstve a zároveň vysokej rýchlosti tlače musí tryska vytláčať veľký objemový prietok plastu ($Q \propto \text{LT} \times \text{Speed}$). Na hranici tavnej kapacity hotendu vzniká nerovnomerná extrúzia, kolísanie tlaku v tryske a výraznejšia tvorba nepravidelností na povrchu.
   * *Praktické odporúčanie:* Ak chce operátor zrýchliť tlač bez veľkej straty kvality povrchu, funguje to oveľa lepšie pri menšej výške vrstvy; naopak, kombinácii `LT = 0,3 mm` + `Speed = 70 mm/s` sa treba vyhnúť, pokiaľ záleží na drsnosti.
2. **Interakcie `LT × Infill` ($p = 0{,}113$) a `Infill × Speed` ($p = 0{,}968$) sú štatisticky nevýznamné:**
   * Čiary sú takmer rovnobežné (pri `Infill × Speed` je rozdiel sklonov len `0,013 μm`), čo potvrdzuje, že hustota vnútornej výplne pôsobí nezávisle od výšky vrstvy aj od rýchlosti tlače. Z modelu boli preto v Etape 2 oprávnene vylúčené.

---

## 4. Návod pre LibreOffice Calc — hárok `6_Efekty_a_Interakcie`

V pracovnom zošite `DoE_PLA_Roughness.ods` vytvor nový hárok **`6_Efekty_a_Interakcie`** (používame existujúce pomenované rozsahy `yRa_full`, `data_t1`, `data_t2`, `data_t3` z 64 rohových meraní; pozor: v Calcu používame anglické názvy funkcií, bodkočiarku `;` a bodku `.` pri odkazoch na hárky).

### Časť A — Tabuľka hlavných efektov (`A1:G5`, Bod 16)

| Bunka   | Popis / Vzorec (LibreOffice Calc SK)                                                           | Očakávaný výsledok |
| :------ | :--------------------------------------------------------------------------------------------- | :----------------: |
| `A1:G1` | Hlavička: `Faktor`, `y(-1)`, `y(+1)`, `ef = y+ - y-`, `2*b_j (kontrola)`, `Rozdiel`, `Poradie` |         —          |
| `A2`    | `Výška vrstvy (LT, t₁)`                                                                        |         —          |
| `B2`    | `=AVERAGEIFS(yRa_full;data_t1;-1)`                                                             |     `2,558469`     |
| `C2`    | `=AVERAGEIFS(yRa_full;data_t1;1)`                                                              |     `6,994823`     |
| `D2`    | `=C2-B2`                                                                                       |   **`4,436354`**   |
| `E2`    | `=2*cons_t1`                                                                                   |     `4,436354`     |
| `F2`    | `=D2-E2`                                                                                       |     `0,000000`     |
| `A3`    | `Hustota výplne (Infill, t₂)`                                                                  |         —          |
| `B3`    | `=AVERAGEIFS(yRa_full;data_t2;-1)`                                                             |     `4,584667`     |
| `C3`    | `=AVERAGEIFS(yRa_full;data_t2;1)`                                                              |     `4,968625`     |
| `D3`    | `=C3-B3`                                                                                       |   **`0,383958`**   |
| `E3`    | `=2*const_t2`                                                                                  |     `0,383958`     |
| `F3`    | `=D3-E3`                                                                                       |     `0,000000`     |
| `A4`    | `Rýchlosť tlače (Speed, t₃)`                                                                   |         —          |
| `B4`    | `=AVERAGEIFS(yRa_full;data_t3;-1)`                                                             |     `4,197979`     |
| `C4`    | `=AVERAGEIFS(yRa_full;data_t3;1)`                                                              |     `5,355313`     |
| `D4`    | `=C4-B4`                                                                                       |   **`1,157333`**   |
| `E4`    | `=2*const_t3`                                                                                  |     `1,157333`     |
| `F4`    | `=D4-E4`                                                                                       |     `0,000000`     |

> [!TIP]
> Over si presný názov pomenovaného rozsahu pre `b₂` a `b₃` v Správcovi názvov (`Ctrl+F3`) — v Etape 2/3 boli pomenované `cons_t1`, `const_t2`, `const_t3`, `const_t13`.

### Časť B — Tabuľky pre interakčné grafy (`A8:E20`, Bod 17)

1. **`LT × Speed` (`A8:D10`) — kľúčová významná interakcia:**
   * `A8`: `LT \ Speed`, `B8`: `30 mm/s (-1)`, `C8`: `70 mm/s (+1)`
   * `A9`: `0,1 mm (-1)`
     * `B9`: `=AVERAGEIFS(yRa_full;data_t1;-1;data_t3;-1)` $\rightarrow$ **`2,232208`**
     * `C9`: `=AVERAGEIFS(yRa_full;data_t1;-1;data_t3;1)` $\rightarrow$ **`2,884729`**
   * `A10`: `0,3 mm (+1)`
     * `B10`: `=AVERAGEIFS(yRa_full;data_t1;1;data_t3;-1)` $\rightarrow$ **`6,163750`**
     * `C10`: `=AVERAGEIFS(yRa_full;data_t1;1;data_t3;1)` $\rightarrow$ **`7,825896`**
   * Kontrola efektu interakcie v `D10`: `=((C10-C9)-(B10-B9))/2` $\rightarrow$ **`0,504813`** (zhodné s `=2*const_t13`).

2. **`LT × Infill` (`A13:D15`) — nevýznamná:**
   * `B14`: `=AVERAGEIFS(yRa_full;data_t1;-1;data_t2;-1)` $\rightarrow$ `2,233917`
   * `C14`: `=AVERAGEIFS(yRa_full;data_t1;-1;data_t2;1)` $\rightarrow$ `2,883021`
   * `B15`: `=AVERAGEIFS(yRa_full;data_t1;1;data_t2;-1)` $\rightarrow$ `6,935417`
   * `C15`: `=AVERAGEIFS(yRa_full;data_t1;1;data_t2;1)` $\rightarrow$ `7,054229`
   * Kontrola v `D15`: `=((C15-C14)-(B15-B14))/2` $\rightarrow$ **`-0,265146`**.

3. **`Infill × Speed` (`A18:D20`) — nevýznamná:**
   * `B19`: `=AVERAGEIFS(yRa_full;data_t2;-1;data_t3;-1)` $\rightarrow$ `4,002708`
   * `C19`: `=AVERAGEIFS(yRa_full;data_t2;-1;data_t3;1)` $\rightarrow$ `5,166625`
   * `B20`: `=AVERAGEIFS(yRa_full;data_t2;1;data_t3;-1)` $\rightarrow$ `4,393250`
   * `C20`: `=AVERAGEIFS(yRa_full;data_t2;1;data_t3;1)` $\rightarrow$ `5,544000`
   * Kontrola v `D20`: `=((C20-C19)-(B20-B19))/2` $\rightarrow$ **`-0,006583`**.

### Vloženie grafov v Calcu
* Pre každú tabuľku interakcií (`A8:C10`, `A13:C15`, `A18:C20`) vlož **Čiarový graf (Body a čiary)** a všetkým trom nastav **rovnaký rozsah osi Y (`1,5` až `8,5`)**!
* Rovnako pre hlavné efekty môžeš vložiť čiarové grafy s rovnakou osou Y (`2,0` až `7,5`), alebo priamo vložiť vygenerované grafy `grafy/06_hlavne_efekty.png` a `grafy/06_interakcie.png`.

---

## 5. Rýchly ťahák na obhajobu (Etapa 6)
* **Otázka:** *„Prečo sa efekt faktora rovná dvojnásobku regresného koeficientu $2 b_j$?“*  
  **Odpoveď:** Lebo v kódovaných jednotkách je $b_j$ zmena odozvy na 1 jednotku (zo stredu $0$ na $+1$), zatiaľ čo hlavný efekt meria zmenu naprieč celým rozsahom z $-1$ na $+1$, teda na 2 jednotky.
* **Otázka:** *„Ktorý parameter má najväčší vplyv na drsnosť PLA+ a prečo?“*  
  **Odpoveď:** Výška vrstvy (`Layer Thickness`, $\text{ef} = +4{,}44\;\mu\text{m}$), lebo pri FDM tlači priamo určuje geometrickú hĺbku drážok medzi vrstvami (*staircase effect*).
* **Otázka:** *„Ako vidíme v grafe interakciu `LT × Speed` a čo znamená v praxi?“*  
  **Odpoveď:** Čiary nie sú rovnobežné, smerom k väčšej výške vrstvy sa rozbiehajú ($p = 0{,}0034$). Znamená to, že vysoká rýchlosť tlače (`70 mm/s`) zhorší drsnosť oveľa výraznejšie pri hrubej vrstve `0,3 mm` (`+1,66 μm`) než pri tenkej vrstve `0,1 mm` (`+0,65 μm`).
