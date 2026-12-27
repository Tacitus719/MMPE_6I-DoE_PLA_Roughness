
> **Na obhajobu:**
>
> **Bod 18 – Predikcia odozvy**
>
> - Predikcia je odhad drsnosti vypočítaný regresným modelom, nie skutočné meranie.
> - Pri nastavení **0,15 mm / 40 % / 60 mm/s** sme vypočítali drsnosť **Ra = 3,8298 µm**.
> - Kódovaný model používa normalizované hodnoty faktorov od −1 do +1, zatiaľ čo nekódovaný model pracuje so skutočnými jednotkami.
> - Oba modely musia poskytnúť rovnakú predikciu, pretože ide o dve algebraické podoby tej istej rovnice.
> - Zhoda výsledkov potvrdzuje správnosť transformácie regresného modelu, nie presnosť predikcie voči skutočnému meraniu.

---

> **Na obhajobu:**
>
> **Bod 19 – Validácia modelu**
>
> - Model sme vytvorili zo 64 pozorovaní a overili na ďalších **142 odložených pozorovaniach**.
> - Pomocou kalibračnej regresie sme testovali, či sa jej sklon štatisticky odlišuje od 1 a absolútny člen od 0.
> - Pri teste sklonu vyšlo **p = 0,0726**, pri teste absolútneho člena **p = 0,2689**. Obe hodnoty sú väčšie ako α = 0,05, preto nulové hypotézy nezamietame.
> - Nezamietnutie hypotéz však neznamená, že model je dokonale presný.
> - **MAE = 0,6264 µm** predstavuje priemernú absolútnu chybu predikcie.
> - **RMSE = 0,7986 µm** vyjadruje odmocninu priemeru štvorcov predikčných chýb.
> - Priamy validačný **R² = 84,03 %** hodnotí presnosť pôvodného modelu na kontrolných údajoch. Hodnota **84,72 %** patrí pomocnej kalibračnej regresii.
> - Kontrolné údaje sú odložené z publikovaného datasetu, nie nové fyzické merania pri nastavení z bodu 18.

---

> **Na obhajobu:**
>
> **Bod 20 – Optimalizácia parametrov**
>
> - Optimalizáciou hľadáme také nastavenie faktorov, pri ktorom regresný model predikuje minimálnu alebo požadovanú drsnosť.
> - Najnižšia predikovaná drsnosť je **Ra = 2,0402 µm** pri nastavení **0,10 mm / 20 % / 30 mm/s**.
> - Minimum vyšlo na dolných hraniciach faktorov, pretože model predikuje rast drsnosti pri zvyšovaní každého z troch parametrov v skúmanom rozsahu.
> - Pre požadovanú drsnosť **3,0 µm pri rýchlosti 70 mm/s** sme z regresnej rovnice vypočítali výšku vrstvy **0,112436 mm** pri hustote výplne 20 %.
> - Optimalizácia poskytuje teoretické nastavenie. Skutočnú drsnosť a realizovateľnosť parametrov je potrebné experimentálne overiť.
