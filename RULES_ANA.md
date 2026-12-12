# Meniu și cumpărături: reguli (simplificat 10 dec)

Înainte de orice schimbare se recitesc regulile și se rulează `python3 tests/run.py`. Nimic nu se publică cu un test nou picat.

## Lista de cumpărături
1. Fiecare rând are cantitate: unitatea de referință cu alb, gramajul sub ea cu gri. Fără propoziții sau note pe rânduri. Orice produs și orice condiment are intrare în `BUY`.
2. Necesarul se arată mereu în grame exacte (200 g rămâne 200 g, fără rotunjire pe bucăți); bucățile / unitățile de referință se estimează din grame („≈ 1 castravete lung”). De cumpărat = necesar pe interval − bifat la „Verifică dacă ai” − bifat scos din congelator. Ambalajele se rotunjesc în sus.
3. Interval de 1–4 zile: o listă, stocul de acasă se ia la început, condimentele se adună pe tot intervalul. Bifele sunt comune pentru toate variantele (1/2/3/4 zile).
4. O listă pe N zile bifată complet: zilele următoare arată doar ce verifici acasă și ce scoți din congelator. Ce e din congelator și nu e bifat „scot din congelator” apare și sub „De cumpărat dacă nu ai în congelator”; în prima zi se adaugă direct la De cumpărat.
5. „Verifică dacă ai” pornește gol, fără autobife, doar pentru prima zi a listei. Congelator: doar ce scoți în seara asta.
6. Sortare „Pe raioane” / „Nebifate”, secțiuni pliabile, ecranul rămâne aprins pe Gătit și Cumpărături. Interfața e doar în română.
7. Recomandare „zile multiple” când magazinele sunt închise (25–26 dec, 1–2 ian) sau când mâine ai de dezghețat; ziua cu `span1:1` rămâne pe 1 zi.
8. Cumpărat târziu: o masă cu `late:1` (vineri cina și Gustare 2) se cumpără pe lista zilei următoare (`mealsFor`).
9. Lista acoperă tot ce e în rețetele din interval, inclusiv ce apare doar în pași (lămâie, ceapă verde, sare, ulei...); `tools/extras.py` le adaugă.
10. O zi deja cumpărată pe o listă de 2–4 zile nu se mai schimbă.

## Meniul
11. Meniul urmează planurile V2 (9 dec încolo): Cătălin ~1800 kcal, Ana ~1500, cu cafeaua 1845 / 1545. Cafeaua cu lapte (45 kcal) rămâne vizibilă în plan. Generare: `python3 tools/build_v2.py` peste `index.html` de la commit 0b0bb11.
12. Priorități: (1) gătit pe 2 zile; (2) kcal pe zi ±40; (3) cantități egale sau ușor de împărțit; (4) macro pe săptămână ±10%, pe zi max ±30%. Risipa nu e prioritate (plafon 33 ambalaje, de când necesarul nu se mai rotunjește pe bucăți).
13. Prânz și cină se gătesc pe 2 zile în aproape toate zilele (`n:2` + `keep`, apoi `rest`); doar ziua rămasă fără pereche se gătește singură (ex. 23 dec). Același fel cel mult 4 zile la rând. Plăcinta cu brânză revine ca gustare (coaptă pe 2 zile: 15–16 și 21–22 dec).
14. Cantități egale: mic dejun, prânz, gustare și cină au aceleași grame la amândoi (mic dejun și gustare = ale Anei, prânz = ale lui Cătălin, cina era deja egală). Diferența de kcal merge pe Gustare (Ana, apoi egalizată) și Gustare 2 (doar Cătălin), ținte fără cafea 1800 / 1500.
15. „Mod de împărțire”: o linie, grame de produs final pentru fiecare; la oala de 2 zile „Pe zi: …”.
16. Fiecare ingredient ≥ 8 g are măsură de casă (`tools/measures.py`). Cantități cu bilanț: la orice schimbare de ingrediente se scrie și se verifică bilanțul kcal (scos − adăugat), nu doar numărul final.
17. Mesele principale minim 200 kcal; gustările pot fi foarte mici: minim 50 kcal. Gustare 2 doar pentru Cătălin.
18. Fără coleslaw la niciun burger (burgerul crocant: cașcaval Hochland light + salată de roșii cu castraveți, 452 kcal). Fără spanac, fără înghețată, fără cottage cu prune. Iarna fără fructe de pădure (mere, portocale, mandarine).
19. Supa cremă de linte cu pui cel mult o dată la 14 zile. Sărbători 24–25, 30–31 dec, 1–2 ian: meniuri speciale, cumpărate din timp.
20. Bara de zile arată toate zilele până pe 3 ianuarie (cu Crăciun și Revelion). Gătit simplu pe vineri–luni: joi seara doar pentru vineri; sâmbătă seara pentru duminică și luni (aceleași în ambele zile). Fără note „🍳 Gătești …” pe mese (scoase 10 dec).

## Ustensile
21. Până vineri seara (în afara Bucureștiului) doar tigaie și tavă la cuptor. De vineri seara, la București, air fryer și rice cooker sunt permise. Fără sushi; poke bowl da, dar niciodată poke și sushi în aceeași zi.
22. În fiecare zi, pe Gătit, înainte de „După gătit”, secțiunea „Ustensile” e o listă cu buline doar cu Air fryer, Rice cooker, Mixer, Blender (restul le au peste tot), pe baza mesei gătite în ziua aceea; dacă nu e nimic, secțiunea nu apare (nicio secțiune goală nu se afișează).

## Proces
23. Bug raportat: întâi un test care îl reproduce, apoi fixul. Logica stă în `shopModel()` / `coveredModel()`, afișarea în `shopView()`.
24. După schimbarea planului: `python3 tools/build_v2.py`, apoi `python3 tests/run.py`. Eșecurile vechi acceptate: zilele 11–12 (au fost deja mâncate), 29 dec (Crăciun), 35 (G 54) și macro pe săptămână la grăsimi/carbohidrați (structural în planul V2).
25. Doar cu testele trecute: commit, push, republicarea artefactului.

## Raportare în PT Hub
26. O masă se raportează fie ca secțiunea din plan bifată (rețeta mâncată exact), fie ca secțiune custom din ingrediente reale cu gramaje. Niciodată o masă întreagă tastată ca un singur aliment.
27. Orice aliment nou are kcal, proteine, grăsimi, carbohidrați, fibre și zaharuri. Un aliment = un ingredient real (ex. „Rom 40%” + „Coca-Cola Zero” în ml, nu „2 x Cuba libre”).
28. Mesele schimbate între ele se raportează după ce s-a mâncat de fapt. După fiecare salvare rulează `PT.check` din `ptlog/ptlog.js`. O zi = un singur PUT; zile diferite se pot corecta în paralel.
