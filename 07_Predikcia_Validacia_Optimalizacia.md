Etapa 7: Predikcia, validácia a optimalizácia drsnosti (Body 18, 19 a 20)
Predmet: MMPVE 2026 – Semestrálna práca DOE
Experiment: Faktoriálny plán $2^3$ pre parametre FDM tlače PLA+
Odozva: Priemerná drsnosť povrchu $R_a$ [µm]
Trénovacie údaje: 64 pozorovaní vo faktoriálnych rohoch
Kontrolné údaje: 142 odložených pozorovaní
Hladina významnosti: $\alpha = 0{,}05$
Podklad výpočtov: DoE_PLA_Roughness.ods, hárky 2_MNS_Plny_a_Redukovany a 7_Predikcia_Validacia_Opt

Použitý regresný model
V celej etape používame redukovaný hierarchický regresný model zostavený v predchádzajúcich etapách, ktorý obsahuje hlavné efekty výšky vrstvy, hustoty výplne, rýchlosti tlače a interakciu výšky vrstvy s rýchlosťou tlače.

Kódovaný model:
\[
\hat R_a = 4{,}776645833 + 2{,}218177083\,t_1 + 0{,}191979167\,t_2 + 0{,}578666667\,t_3 + 0{,}252406250\,t_1t_3
\]
Model v pôvodných jednotkách:
\[
\hat R_a = -0{,}164309028 + 15{,}871614583\,x_1 + 0{,}006399306\,x_2 + 0{,}003692708\,x_3 + 0{,}126203125\,x_1x_3
\]
kde $x_1$ je výška vrstvy v mm, $x_2$ hustota výplne v % a $x_3$ rýchlosť tlače v mm/s. Pri výpočtoch v Calcu sa používajú nezaokrúhlené koeficienty.

Kódovanie faktorov:
\[
t_1=\frac{x_1-0{,}20}{0{,}10},\qquad
 t_2=\frac{x_2-50}{30},\qquad
 t_3=\frac{x_3-50}{20}.
\]
Bod 18 – Predikcia odozvy pri zvolených úrovniach faktorov (3 body)
Teoretický základ
Predikcia je hodnota $\hat R_a$, ktorú vypočíta odhadnutý regresný model pre konkrétne nastavenie parametrov tlače. Nejde o nové meranie, ale o odhad očakávanej drsnosti. Zadanie vyžaduje overenie, že výpočet v kódovaných aj pôvodných jednotkách vedie k rovnakému výsledku.
Výber nastavenia podľa kolegovho zošita
Faktor	Pôvodná hodnota	Kódovaná hodnota
Výška vrstvy $x_1$	0,15 mm	$t_1=-0{,}5$
Hustota výplne $x_2$	40 %	$t_2=-1/3\approx-0{,}333333$
Rýchlosť tlače $x_3$	60 mm/s	$t_3=+0{,}5$
Všetky zvolené hodnoty ležia v rámci skúmaných intervalov. Ide o predikciu pre vnútorné nastavenie experimentálneho priestoru.
Výpočet podľa kódovaného modelu
\[
\begin{aligned}
\hat R_a &= 4{,}776645833 + 2{,}218177083(-0{,}5)\\
&\quad +0{,}191979167(-1/3)+0{,}578666667(0{,}5)\\
&\quad +0{,}252406250(-0{,}5)(0{,}5)\\
&\approx \boxed{3{,}829796\ \mu\mathrm{m}}.
\end{aligned}
\]
Kontrola podľa modelu v pôvodných jednotkách
\[
\begin{aligned}
\hat R_a &= -0{,}164309028+15{,}871614583(0{,}15)\\
&\quad+0{,}006399306(40)+0{,}003692708(60)\\
&\quad+0{,}126203125(0{,}15)(60)\\
&\approx \boxed{3{,}829796\ \mu\mathrm{m}}.
\end{aligned}
\]
Porovnanie a záver
Spôsob	Výsledok
Kódovaný model (7_Predikcia_Validacia_Opt!B6)	3,829796 µm
Nekódovaný model (7_Predikcia_Validacia_Opt!B7)	3,829796 µm
Absolútny rozdiel (B8)	0 µm pri presnosti použitej v Calcu
Oba výpočty sa zhodujú. Pre výšku vrstvy 0,15 mm, hustotu 40 % a rýchlosť 60 mm/s model predikuje drsnosť približne 3,83 µm.
Pointa na obhajobu – Bod 18
Čo sme urobili? Zvolili sme nové nastavenie troch faktorov v skúmanom rozsahu a z regresnej rovnice sme vypočítali očakávanú drsnosť povrchu.

Prečo používame kódované hodnoty? Kódovanie prevádza faktory s rôznymi jednotkami na porovnateľnú škálu. Pri dolnej úrovni je hodnota −1, v strede 0 a na hornej úrovni +1.

Prečo vyšli dva rovnaké výsledky? Pretože kódovaný a nekódovaný model sú len dve algebraické podoby tej istej regresnej rovnice.

Je 3,8298 µm skutočne nameraná hodnota? Nie. Ide o predikciu. Jej presnosť overujeme osobitne pomocou odložených kontrolných údajov.
Zapamätať na obhajobu: Pri nastavení 0,15 mm / 40 % / 60 mm/s predikujeme $R_a=3{,}8298$ µm. Kódovaný aj nekódovaný model dávajú rovnaký výsledok.

Bod 19 – Štatistické overenie predikcie kontrolnými meraniami (3 body)
Teoretický základ a kontrolné údaje
Regresný model bol vytvorený zo 64 rohových pozorovaní. Na jeho overenie sa použilo 142 odložených pozorovaní zo súboru [data/03_kontrolne_merania_142.csv](./data/03_kontrolne_merania_142.csv), ktoré neboli použité pri odhade koeficientov modelu.

V hárku 7_Predikcia_Validacia_Opt sú kontrolné merania uvedené v stĺpcoch J:R a predikcie v stĺpci S (riadky 2 až 143). Pri každom riadku sa porovnáva skutočne pozorovaná hodnota $y_i$ a predikcia $\hat y_i$.

Dôležité: Kontrolné údaje pochádzajú z rovnakého publikovaného datasetu, iba boli vyčlenené mimo trénovacieho súboru. Nie sú to merania nového, samostatne uskutočneného experimentu. Nastavenie z bodu 18 (0,15 mm / 40 % / 60 mm/s) nie je priamo zastúpené medzi kontrolnými meraniami; bod 19 preto overuje model na celom odloženom súbore, nie na fyzickom meraní presne tejto kombinácie.
Grafické porovnanie predikovaných a nameraných hodnôt

Prerušovaná priamka predstavuje ideálnu zhodu $y=\hat y$. Čím bližšie sú body k tejto priamke, tým menšia je chyba predikcie. Plná priamka predstavuje kalibračnú regresiu odhadnutú z kontrolných údajov.
Kalibračná regresia podľa Calcu
Na kontrolných údajoch sa zostaví pomocná regresia:
\[
y_i=\beta_0+\beta_1\hat y_i+\varepsilon_i.
\]
Pri ideálne kalibrovanom modeli by malo platiť $\beta_0=0$ a $\beta_1=1$.

Z funkcie LINEST v hárku (B13:C17) vychádza:
\[
\widehat{y}_{\mathrm{kontrola}}=-0{,}216498+1{,}069459\,\hat y.
\]
Ukazovateľ kalibračnej regresie	Hodnota
Sklon $b_1$	1,069459
Absolútny člen $b_0$	−0,216498
$SE(b_1)$	0,038390
$SE(b_0)$	0,195027
$R^2$ kalibračnej regresie	0,847168 = 84,72 %
Reziduálna smerodajná odchýlka kalibrácie	0,786671 µm
$F(1;140)$ pomocnej regresie	776,038133
Hodnota 84,72 % patrí pomocnej regresii nameraných hodnôt na predikciách. Nie je totožná s priamym validačným $R^2$ pôvodného modelu.
Test 1 – Je sklon kalibračnej regresie rovný 1?
Hypotézy:
- $H_0:\ \beta_1=1$ – sklon sa neodlišuje od ideálnej hodnoty.
- $H_1:\ \beta_1\ne1$ – sklon sa odlišuje od ideálnej hodnoty.
Pri $\alpha=0{,}05$ a $df=142-2=140$:
\[
t_0=\frac{b_1-1}{SE(b_1)}=\frac{1{,}069459-1}{0{,}038390}=\boxed{1{,}809281}.
\]
Kritická hodnota obojstranného testu: $t_{kv}=1{,}977054$. Kritická oblasť: $W=(-\infty;-1{,}977054)\cup(1{,}977054;\infty)$.
- Kritická oblasť: $|t_0|=1{,}809281<1{,}977054$ – $H_0$ nezamietame.
- p-hodnota: $p=0{,}072553>0{,}05$ – $H_0$ nezamietame.
- 95 % interval spoľahlivosti: $\beta_1\in(0{,}993559;1{,}145359)$ – obsahuje hodnotu 1.

Záver: Na hladine významnosti 0,05 sa nepreukázala štatisticky významná odchýlka sklonu od ideálnej hodnoty 1.
Test 2 – Je absolútny člen kalibračnej regresie rovný 0?
Hypotézy:
- $H_0:\ \beta_0=0$ – nie je preukázaný konštantný posun kalibrácie.
- $H_1:\ \beta_0\ne0$ – existuje konštantný posun kalibrácie.
\[
t_0=\frac{b_0}{SE(b_0)}=\frac{-0{,}216498}{0{,}195027}=\boxed{-1{,}110093}.
\]
Pri rovnakom $df=140$ a $t_{kv}=1{,}977054$:
- Kritická oblasť: $|t_0|=1{,}110093<1{,}977054$ – $H_0$ nezamietame.
- p-hodnota: $p=0{,}268862>0{,}05$ – $H_0$ nezamietame.
- 95 % interval spoľahlivosti: $\beta_0\in(-0{,}602076;0{,}169081)$ – obsahuje hodnotu 0.

Záver: Na hladine významnosti 0,05 sa nepreukázal štatisticky významný nenulový absolútny člen kalibračnej regresie.
Priama presnosť predikcií na kontrolnom súbore
Na rozdiel od kalibračnej regresie tieto ukazovatele porovnávajú priamo pôvodné predikcie $\hat y_i$ s kontrolnými meraniami $y_i$, bez dodatočného prispôsobenia novej regresnej priamky:
\[
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|,\qquad
RMSE=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}.
\]
\[
R^2_{\mathrm{kontrola}}=1-\frac{\sum_{i=1}^{n}(y_i-\hat y_i)^2}{\sum_{i=1}^{n}(y_i-\bar y)^2}.
\]
Doplňujúci nezávislý prepočet priamo z kontrolného CSV poskytol:
Metrika	Hodnota	Význam
MAE	0,626438 µm	Priemerná absolútna chyba
RMSE	0,798591 µm	Typická veľkosť predikčnej chyby, citlivejšia na väčšie odchýlky
Priemerná chyba $y-\hat y$	+0,115530 µm	Model v kontrolnom súbore v priemere mierne podhodnocuje drsnosť
Priamy validačný $R^2$	0,840251 = 84,03 %	Zhoda pôvodného modelu s odloženými údajmi
Prečo máme dve rôzne hodnoty $R^2$? Hodnota 84,72 % je index determinácie novej kalibračnej regresie $y$ na $\hat y$. Hodnota 84,03 % je priamy validačný index pôvodného modelu, pri ktorom koeficienty nijako neupravujeme. Pre hodnotenie predikčnej presnosti na odložených údajoch je vhodnejšia druhá hodnota.
Celkové vyhodnotenie bodu 19
Pri individuálnych $t$-testoch na hladine $\alpha=0{,}05$ nezamietame hypotézy $\beta_1=1$ a $\beta_0=0$. Nezistili sme teda štatisticky významnú odchýlku sklonu ani konštantného posunu od ideálnej kalibrácie.

To však nedokazuje dokonalú zhodu ani úplnú ekvivalenciu modelu a meraní. Jednotlivé chyby zostávajú nenulové (RMSE približne 0,80 µm) a testy sú založené na použitom súbore pozorovaní a jeho predpokladoch. Priamy validačný $R^2$ približne 84,03 % naznačuje dobrú, ale nie bezchybnú predikciu.
Pointa na obhajobu – Bod 19
Prečo sme použili iné údaje ako na vytvorenie regresie? Aby sme neposudzovali model iba na dátach, na ktoré sa prispôsobil. Odložený kontrolný súbor umožňuje overiť jeho predikčnú schopnosť na nepoužitých záznamoch.

Čo znamená ideálny sklon 1 a absolútny člen 0? Pri perfektnom kalibrovaní platí $y=\hat y$: meraná hodnota sa rovná predikovanej bez násobného alebo konštantného posunu.

Aké výsledky mali testy? Sklon: $t=1{,}809$, $p=0{,}0726$; absolútny člen: $t=-1{,}110$, $p=0{,}2689$. Obe p-hodnoty sú väčšie než 0,05, preto nulové hypotézy nezamietame.

Je model úplne presný? Nie. Na kontrolnom súbore má RMSE približne 0,80 µm a priamy validačný index $R^2\approx84{,}03,%$.

Prečo nemožno p-hodnotou väčšou ako 0,05 dokázať presnú zhodu? Pretože nezamietnutie $H_0$ znamená len to, že nemáme dostatočný dôkaz o rozdiele. Nie je to dôkaz, že rozdiel je presne nulový.
Zapamätať na obhajobu: Model sme overili na 142 odložených pozorovaniach. Testy nepreukázali významný kalibračný posun; MAE = 0,6264 µm, RMSE = 0,7986 µm a priamy validačný $R^2 = 84,03,%$.

Bod 20 – Nastavenie faktorov pre požadovanú odozvu (3 body)
Teoretický základ
Optimalizácia hľadá kombináciu faktorov, pri ktorej regresný model predpovedá požadovanú hodnotu odozvy. V našom prípade je cieľom buď minimalizovať drsnosť $R_a$, alebo dosiahnuť konkrétnu cieľovú drsnosť pri uprednostnení rýchlejšej tlače.

Používame nekódovaný model a medze pôvodne skúmaných faktorov:
Faktor	Povolený rozsah v modeli
Výška vrstvy $x_1$	0,10 až 0,30 mm
Hustota výplne $x_2$	20 až 80 %
Rýchlosť tlače $x_3$	30 až 70 mm/s
Úloha A – Minimálna predikovaná drsnosť
Kolegov optimalizačný blok v riadku 29 poskytol:
Výška vrstvy	Hustota výplne	Rýchlosť tlače	Predikované $R_a$
0,10 mm	20 %	30 mm/s	2,040229 µm
Kontrolné dosadenie do modelu:
\[
\begin{aligned}
\hat R_a&=-0{,}164309028+15{,}871614583(0{,}10)\\
&\quad+0{,}006399306(20)+0{,}003692708(30)\\
&\quad+0{,}126203125(0{,}10)(30)\\
&\approx \boxed{2{,}040229\ \mu\mathrm{m}}.
\end{aligned}
\]
Pre daný model sú čiastkové zmeny predikovanej drsnosti pri zvyšovaní jednotlivých faktorov v skúmaných intervaloch kladné. Preto model dosahuje minimum pri ich dolných hraniciach.
Úloha B – Cieľová drsnosť 3,0 µm pri vysokej rýchlosti
V riadku 30 kolega zvolil cieľ $\hat R_a=3{,}0$ µm, rýchlosť 70 mm/s a hustotu výplne 20 %. Dopočítal požadovanú výšku vrstvy.

Z nekódovaného modelu vyjadríme $x_1$:
\[
x_1=\frac{R_{a,\mathrm{cieľ}}-B_0-B_2x_2-B_3x_3}{B_1+B_{13}x_3}.
\]
Po dosadení $R_{a,\mathrm{cieľ}}=3$, $x_2=20$, $x_3=70$:
\[
x_1=\frac{3-(-0{,}164309028)-0{,}006399306(20)-0{,}003692708(70)}{15{,}871614583+0{,}126203125(70)}
\approx\boxed{0{,}112436\ \mathrm{mm}}.
\]
Výška vrstvy	Hustota výplne	Rýchlosť tlače	Predikované $R_a$
0,112436 mm	20 %	70 mm/s	3,000000 µm
Interpretácia: V rámci modelu možno teoreticky dosiahnuť cieľovú drsnosť približne 3,0 µm aj pri maximálnej uvažovanej rýchlosti 70 mm/s, ak sa zvolí nízka výška vrstvy. Hodnota 0,112436 mm je spočítané teoretické nastavenie; jeho praktickú realizovateľnosť treba overiť podľa možností konkrétnej tlačiarne.
Záver k bodu 20
Najnižšiu modelom predikovanú drsnosť získame pri 0,10 mm / 20 % / 30 mm/s. Ak však požadujeme drsnosť okolo 3,0 µm a uprednostňujeme vysokú rýchlosť tlače, model ponúka kombináciu 0,112436 mm / 20 % / 70 mm/s.

Obe riešenia sú výsledkami optimalizácie regresného modelu, nie novými nameranými hodnotami. Skutočnú drsnosť je potrebné následne experimentálne skontrolovať.
Pointa na obhajobu – Bod 20
Čo je cieľ optimalizácie? Nájsť nastavenie parametrov, ktoré minimalizuje drsnosť, alebo dosiahne požadovanú drsnosť pri ďalšom obmedzení, napríklad vysokej rýchlosti tlače.

Kde vyšlo minimum? Pri najnižšej výške vrstvy 0,10 mm, najnižšej hustote 20 % a najnižšej rýchlosti 30 mm/s. Predikovaná drsnosť je 2,0402 µm.

Prečo minimum vyšlo práve na hranici? V našom modeli je predikovaná drsnosť v celom skúmanom intervale rastúca so všetkými tromi parametrami. Preto ju minimalizujeme nastavením ich dolných hraníc.

Ako sme našli nastavenie pre 3 µm? Zvolili sme hustotu 20 %, rýchlosť 70 mm/s a z regresnej rovnice sme algebraicky dopočítali výšku vrstvy 0,112436 mm.

Zaručuje model presne 3 µm na skutočnej tlačiarni? Nie. Je to výpočtová predikcia, ktorú treba potvrdiť kontrolným meraním a overiť realizovateľnosť nastavenia.
Zapamätať na obhajobu: Minimum $R_a=2{,}0402$ µm predikuje model pri 0,10 mm / 20 % / 30 mm/s. Ak chceme $R_a=3,0$ µm pri 70 mm/s, vychádza 0,112436 mm / 20 % / 70 mm/s.

Spoločný záver etapy 7
- Bod 18: Predikcia 3,829796 µm bola potvrdená výpočtom v kódovaných aj pôvodných jednotkách.
- Bod 19: Model bol overený na 142 odložených pozorovaniach. Individuálne kalibračné testy nepreukázali významnú odchýlku od ideálnych parametrov; priamy validačný $R^2$ dosiahol 84,03 % a RMSE 0,7986 µm.
- Bod 20: Model predikuje minimum 2,040229 µm, prípadne dosiahnutie cieľových 3,0 µm pri rýchlosti 70 mm/s úpravou výšky vrstvy.
Poznámka k metodike
Údaje pochádzajú z publikovaného súboru a pri rovnakých hodnotách troch skúmaných faktorov sa mohol meniť aj vzor výplne (Infill Pattern). Údaje z kontrolnej časti preto predstavujú odložené pozorovania, nie nové nezávislé fyzické merania identického nastavenia z bodu 18. Závery o štatistickej významnosti a presnosti sú viazané na toto zjednodušenie a na predpoklady regresného modelu.
Použité súbory a zdroj údajov
- Výpočtový zošit: [DoE_PLA_Roughness.ods](./DoE_PLA_Roughness.ods), hárky 2_MNS_Plny_a_Redukovany a 7_Predikcia_Validacia_Opt.
- Trénovacie údaje: [data/01_faktory_2na3_64.csv](./data/01_faktory_2na3_64.csv).
- Kontrolné údaje: [data/03_kontrolne_merania_142.csv](./data/03_kontrolne_merania_142.csv).
- Aktepe, E., Ergün, U. (2026): FDM 3D Printing Dataset: Printer Type, Materials, Process Parameters, and Tensile, Hardness and Roughness Test Results. Mendeley Data, verzia 2. DOI: 10.17632/zd6td6svd6.2.
