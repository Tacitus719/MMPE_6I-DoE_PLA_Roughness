
# Etapa 8: Porovnanie výsledkov v dvoch softvéroch (Bod 21)

> **Predmet:** MMPVE 2026 – Semestrálna práca DOE  
> **Experiment:** Faktoriálny plán 2³ – drsnosť povrchu PLA+  
> **Porovnávané programy:** LibreOffice Calc a Python  
> **Trénovacie údaje:** 64 pozorovaní  
> **Kontrolné údaje:** 142 pozorovaní  
> **Výpočtový súbor:** `DoE_PLA_Roughness.ods`

## Bod 21 – Porovnanie výpočtov v Calcu a Pythone (3 body)

### Čo sme porovnávali

Na konci práce sme chceli overiť, či výsledky vypočítané v Calcu dostaneme aj v inom programe.

Na kontrolu sme použili **Python** s knižnicami `numpy` a `scipy`.

Oba programy pracovali s rovnakými vstupnými údajmi a rovnakými regresnými modelmi. V Pythone sme však výpočty vykonali nezávisle, aby sme iba neprepisovali hodnoty z Calcu.

Porovnávali sme regresné koeficienty, kvalitu modelu, F-test, predikciu, validáciu aj výsledky optimalizácie.

### Použitý postup

V Calcu sme pracovali s tabuľkovými vzorcami a funkciou `LINEST`, ktorá slúži na výpočet regresie.

V Pythone sme regresné koeficienty vypočítali metódou najmenších štvorcov pomocou funkcie:

`numpy.linalg.lstsq`

Ďalšie štatistické výpočty sme riešili s využitím knižnice `scipy`.

Pri porovnaní sme použili dva modely.

**Plný regresný model:**

$$
\hat R_a=b_0+b_1t_1+b_2t_2+b_3t_3+b_{12}t_1t_2+b_{13}t_1t_3+b_{23}t_2t_3+b_{123}t_1t_2t_3
$$

**Redukovaný regresný model:**

$$
\hat R_a=b_0+b_1t_1+b_2t_2+b_3t_3+b_{13}t_1t_3
$$

Redukovaný model obsahuje tri hlavné efekty a interakciu medzi výškou vrstvy a rýchlosťou tlače.

### Porovnanie regresných koeficientov

Najprv sme skontrolovali päť koeficientov redukovaného modelu.

| Koeficient | Calc | Python |
|---|---:|---:|
| b₀ – Absolútny člen | 4,776646 | 4,776646 |
| b₁ – Výška vrstvy | 2,218177 | 2,218177 |
| b₂ – Hustota výplne | 0,191979 | 0,191979 |
| b₃ – Rýchlosť tlače | 0,578667 | 0,578667 |
| b₁₃ – Interakcia | 0,252406 | 0,252406 |

Všetkých päť koeficientov sa zhodovalo.

Program okrem nich skontroloval aj osem koeficientov plného regresného modelu. Ani pri nich sme nenašli významný numerický rozdiel.

### Porovnanie kvality regresného modelu

Ďalej sme porovnali ukazovatele, pomocou ktorých sme hodnotili presnosť a kvalitu modelu.

| Ukazovateľ | Calc | Python |
|---|---:|---:|
| R² plného modelu | 0,933993 | 0,933993 |
| R² redukovaného modelu | 0,929971 | 0,929971 |
| Upravené R² redukovaného modelu | 0,925223 | 0,925223 |
| PRESS | 30,371385 | 30,371385 |
| Predikčné R² | 0,917598 | 0,917598 |
| F-test redukovaného modelu | 195,876335 | 195,876335 |
| p-hodnota F-testu | ≈ 2,45 × 10⁻³³ | ≈ 2,45 × 10⁻³³ |

Aj tieto výsledky boli v oboch programoch rovnaké.

To je pre nás dôležité najmä preto, že výpočet R², upraveného R², PRESS a F-testu sme v predchádzajúcich etapách používali na posúdenie regresného modelu.

Zhodné výsledky ukazujú, že sme ich v oboch softvérových prostrediach vypočítali správne.

### Porovnanie predikcie a optimalizácie

Skontrolovali sme aj výsledky z etapy 7.

| Výsledok | Calc | Python |
|---|---:|---:|
| Predikcia pri 0,15 mm / 40 % / 60 mm/s | 3,829796 µm | 3,829796 µm |
| Kalibračný sklon | 1,069459 | 1,069459 |
| Kalibračný absolútny člen | −0,216498 | −0,216498 |
| R² kalibračnej regresie | 0,847168 | 0,847168 |
| Minimálna predikovaná drsnosť | 2,040229 µm | 2,040229 µm |
| Výška vrstvy pre cieľ 3 µm | 0,112436 mm | 0,112436 mm |

Výsledky opäť vyšli rovnako.

Python navyše vypočítal na 142 kontrolných pozorovaniach:

| Ukazovateľ | Výsledok |
|---|---:|
| MAE | 0,626438 µm |
| RMSE | 0,798591 µm |
| Priamy validačný R² | 0,840251 |

Tieto hodnoty sú v súlade s validáciou spracovanou v predchádzajúcej etape.

### Kontrola rozdielov

Aby sme nemuseli porovnávať všetky hodnoty iba ručne, vytvorili sme Python skript, ktorý načíta výsledky priamo zo súboru `.ods`.

Následne vykoná vlastné výpočty z CSV údajov a porovná ich s hodnotami v Calcu.

Pre každú hodnotu vypočíta absolútny rozdiel:

$$
\Delta=|\text{Calc}-\text{Python}|
$$

Za zhodu sme považovali rozdiel menší ako:

$$
\Delta<10^{-6}
$$

Celkom sme porovnali **26 hodnôt**.

| Výsledok kontroly | Počet |
|---|---:|
| Porovnané hodnoty | 26 |
| Zhodné hodnoty | **26** |
| Nezhodné hodnoty | **0** |

Najväčší absolútny numerický rozdiel bol približne:

$$
\Delta_{\max}=9{,}5\times10^{-13}
$$

Takýto rozdiel je zanedbateľný a súvisí s numerickou presnosťou výpočtov.

### Python program

Na porovnanie sme vytvorili súbor:

`scripts/08_porovnanie_softverov.py`

Program načítava tieto podklady:

- `DoE_PLA_Roughness.ods`
- `data/01_faktory_2na3_64.csv`
- `data/03_kontrolne_merania_142.csv`

Spustenie zo základného priečinka projektu:

```bash
python scripts/08_porovnanie_softverov.py
```

Na spustenie sú potrebné knižnice `numpy` a `scipy`.

Program vypíše výsledky jednotlivých porovnaní vrátane absolútneho rozdielu a informácie o zhode.

Kompletný výstup sme uložili do súboru:

`08_vysledok_porovnania.txt`

### Zhodnotenie bodu 21

Porovnanie ukázalo, že Calc aj Python poskytli rovnaké výsledky.

Zhodovali sa regresné koeficienty, ukazovatele kvality modelu, F-test, predikcie aj optimalizácia.

Z celkového počtu **26 kontrolovaných hodnôt sa zhodovalo všetkých 26**.

Tým sme si nezávisle overili numerickú správnosť našich výpočtov.

Samozrejme, zhoda dvoch programov ešte neznamená, že samotný experiment nemá žiadne metodické obmedzenia. Potvrdzuje predovšetkým to, že pri rovnakých vstupoch a postupoch dostávame rovnaké matematické výsledky.

> **Na obhajobu:**
>
> - **Prečo sme použili dva programy?** Aby sme nezávisle overili výsledky a vylúčili chybu pri ručných výpočtoch v tabuľke.
> - **Ktoré programy sme porovnávali?** LibreOffice Calc a Python s knižnicami `numpy` a `scipy`.
> - **Čo je metóda najmenších štvorcov?** Postup, ktorým hľadáme regresné koeficienty tak, aby bol súčet štvorcov chýb čo najmenší.
> - **Čo sme kontrolovali?** Koeficienty, R², PRESS, F-test, predikciu, validáciu a optimalizáciu.
> - **Ako dopadla kontrola?** Všetkých 26 porovnaných hodnôt sa zhodovalo.
> - **Prečo nemusia byť výsledky na všetkých desatinných miestach úplne rovnaké?** Kvôli zaokrúhľovaniu a numerickej presnosti počítača.
> - **Dokazuje to správnosť celého experimentu?** Nie. Dokazuje to, že naše matematické výpočty vieme zopakovať aj v inom programe.
>
> **Hlavný výsledok:** V Calcu a Pythone sme získali zhodné výsledky. **Úspešne sme overili všetkých 26 kontrolovaných hodnôt.**

---

## Záver etapy 8

Porovnaním dvoch softvérov sme potvrdili, že výsledky našej regresnej analýzy sú numericky reprodukovateľné.

Python vypočítal rovnaké koeficienty a štatistické ukazovatele ako náš výpočtový zošit v Calcu.

Tým sme doplnili poslednú časť semestrálnej práce a získali ďalšiu kontrolu správnosti spracovaných výpočtov.

### Použité súbory

- `DoE_PLA_Roughness.ods`
- `data/01_faktory_2na3_64.csv`
- `data/03_kontrolne_merania_142.csv`
- `scripts/08_porovnanie_softverov.py`
- `08_vysledok_porovnania.txt`
