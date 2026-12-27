
# Etapa 8: Porovnanie softvérov (Bod 21)

> **Predmet:** MMPVE 2026 – Semestrálna práca DOE  
> **Experiment:** Faktoriálny plán 2³ – drsnosť povrchu PLA+  
> **Porovnávané prostredia:** LibreOffice Calc (výpočtový zošit `.ods`) a Python (`numpy`, `scipy`)  
> **Trénovacie údaje:** 64 pozorovaní  
> **Kontrolné údaje:** 142 odložených pozorovaní

## Bod 21 – Porovnanie výsledkov v dvoch softvérových prostrediach (3 body)

### Cieľ

Nezávisle overiť výpočty regresného modelu a vybrané štatistické ukazovatele, ktoré boli predtým zostavené v LibreOffice Calc.

Porovnanie vychádza z **identických vstupných údajov**, rovnakého kódovania faktorov a rovnakých špecifikácií plného a redukovaného modelu.

### Použité metódy

V Calcu sa používajú tabuľkové vzorce vrátane `LINEST` a výpočtov ANOVA.

V Pythone sa regresné koeficienty nezávisle odhadujú metódou najmenších štvorcov pomocou `numpy.linalg.lstsq`.

Zvyšné ukazovatele sa počítajú z rezíduí a matice regresorov. Knižnica `scipy.stats` sa používa pri štatistických výpočtoch.

**Plný model:**

$$
\hat R_a=b_0+b_1t_1+b_2t_2+b_3t_3+b_{12}t_1t_2+b_{13}t_1t_3+b_{23}t_2t_3+b_{123}t_1t_2t_3
$$

**Redukovaný model:**

$$
\hat R_a=b_0+b_1t_1+b_2t_2+b_3t_3+b_{13}t_1t_3
$$

### Porovnanie regresných koeficientov

| Koeficient redukovaného modelu | LibreOffice Calc | Python | Výsledok |
|---|---:|---:|---|
| b₀ | 4,776646 | 4,776646 | Zhoda |
| b₁ – Výška vrstvy | 2,218177 | 2,218177 | Zhoda |
| b₂ – Hustota výplne | 0,191979 | 0,191979 | Zhoda |
| b₃ – Rýchlosť | 0,578667 | 0,578667 | Zhoda |
| b₁₃ – Interakcia | 0,252406 | 0,252406 | Zhoda |

Skript okrem uvedených piatich koeficientov porovnáva aj všetkých **osem koeficientov plného modelu**.

### Porovnanie kvality modelu a ANOVA

| Ukazovateľ | LibreOffice Calc | Python | Výsledok |
|---|---:|---:|---|
| Plný model R² | 0,933993 | 0,933993 | Zhoda |
| Redukovaný model R² | 0,929971 | 0,929971 | Zhoda |
| Redukovaný Adjusted R² | 0,925223 | 0,925223 | Zhoda |
| Redukovaný PRESS | 30,371385 | 30,371385 | Zhoda |
| Redukovaný Predicted R² | 0,917598 | 0,917598 | Zhoda |
| F-test celého redukovaného modelu | 195,876335 | 195,876335 | Zhoda |
| p-hodnota F-testu | ≈ 2,45 × 10⁻³³ | ≈ 2,45 × 10⁻³³ | Zhoda |

### Porovnanie predikcie, validácie a optimalizácie

| Ukazovateľ | LibreOffice Calc | Python | Výsledok |
|---|---:|---:|---|
| Bod 18 – Predikcia pri 0,15 mm / 40 % / 60 mm/s | 3,829796 µm | 3,829796 µm | Zhoda |
| Bod 19 – Kalibračný sklon | 1,069459 | 1,069459 | Zhoda |
| Bod 19 – Kalibračný absolútny člen | −0,216498 | −0,216498 | Zhoda |
| Bod 19 – Kalibračné R² | 0,847168 | 0,847168 | Zhoda |
| Bod 20 – Minimálna predikovaná drsnosť | 2,040229 µm | 2,040229 µm | Zhoda |
| Bod 20 – Výška vrstvy pre cieľ 3 µm | 0,112436 mm | 0,112436 mm | Zhoda |

Python navyše nezávisle vypočítal priamu validáciu na 142 kontrolných pozorovaniach:

- **MAE = 0,626438 µm**
- **RMSE = 0,798591 µm**
- **Validačné R² = 0,840251**

### Kontrola numerickej zhody

Skript priamo načítava číselné hodnoty uložené v súbore `DoE_PLA_Roughness.ods` a porovnáva ich s novým výpočtom z CSV súborov.

Pre každú porovnávanú hodnotu sa vypočíta absolútny rozdiel:

$$
\Delta=|\text{Calc}-\text{Python}|
$$

Za zhodu sa považuje:

$$
\Delta<10^{-6}
$$

**Výsledok: 26 z 26 porovnaných hodnôt sa zhoduje.**

Všetky zistené rozdiely sú na úrovni numerického zaokrúhľovania. Najväčší rozdiel dosiahol približne `9,5 × 10⁻¹³`.

### Postup reprodukcie

Spustiteľný program je v `scripts/08_porovnanie_softverov.py`.

Zo základného priečinka repozitára sa spustí:

`python scripts/08_porovnanie_softverov.py`

Na spustenie sú potrebné balíky `numpy` a `scipy`.

Program používa aktuálny `DoE_PLA_Roughness.ods` a CSV súbory v priečinku `data/`.

Úplný konzolový výstup je uložený v `08_vysledok_porovnania.txt`.

### Záver k bodu 21

Výpočty v LibreOffice Calc a Pythone poskytli rovnaké výsledky pre regresné koeficienty, kvalitu modelu, celkový F-test, predikciu, kalibračnú validáciu a optimalizáciu.

Zhoda potvrdzuje, že výpočty boli **numericky reprodukované nezávislým softvérovým postupom**.

Sama osebe však nedokazuje splnenie všetkých predpokladov experimentálneho dizajnu ani štatistickú vhodnosť použitých dát.

> **Na obhajobu:**
>
> - **Prečo sme porovnávali softvéry?** Aby sme nezávisle skontrolovali matematickú správnosť výpočtov.
> - **Ktoré programy sme porovnávali?** LibreOffice Calc a Python s knižnicami `numpy` a `scipy`.
> - **Čo robí metóda najmenších štvorcov (MNŠ)?** Vyhľadáva koeficienty regresie, pre ktoré je súčet štvorcov rezíduí minimálny.
> - **Čo sme porovnávali?** Koeficienty plného a redukovaného modelu, R², upravené a predikčné R², PRESS, F-test, predikciu, validáciu a optimalizáciu.
> - **Aký je výsledok?** Všetkých **26 porovnaných hodnôt** sa zhodovalo pri tolerancii `10⁻⁶`.
> - **Prečo sa môžu objaviť zanedbateľné rozdiely?** Kvôli reprezentácii čísel a numerickému zaokrúhľovaniu.
> - **Zaručuje zhoda správnosť celého experimentu?** Nie. Potvrdzuje numerickú zhodu, nie nevyhnutne splnenie metodických predpokladov.
>
> **Hlavný výsledok:** LibreOffice Calc a Python poskytujú zhodné výsledky. Kontrola **26/26** bola úspešná.

### Použité súbory

- `DoE_PLA_Roughness.ods` – zdrojové výsledky LibreOffice Calc.
- `data/01_faktory_2na3_64.csv` – vstupy na odhad regresie.
- `data/03_kontrolne_merania_142.csv` – odložená validačná množina.
- `scripts/08_porovnanie_softverov.py` – nezávislý výpočet a automatické porovnanie.
- `08_vysledok_porovnania.txt` – kompletný výpis 26 porovnávaných hodnôt.
