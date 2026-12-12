# Meniu & cumpărături – Ale

Aplicație separată (un singur `index.html`) pentru o persoană: meniul Anei, pe un ciclu de 30 de zile după calendar, care se reia (început: 9 dec 2026).

- Construire: `python3 tools/build_ale.py` (din copia `base/ana.html`), apoi `python3 tests/run.py`.
- Regulile sunt cele din `RULES_ANA.md`, pentru o singură persoană (porțiile Anei, fără Gustare 2).
- Memoria (bife cumpărături, stoc, frigider, congelator, gătit) stă în Google Sheet-ul propriu, prin `apps-script/Code.gs`. URL-ul și tokenul sunt în `sync.json`. Fără URL, bifele rămân doar pe telefon.

## Sheet-ul de memorie (o dată)
1. script.google.com → Proiect nou → lipești `apps-script/Code.gs`.
2. Selectezi `setup` → ▶ Rulează → aprobi accesul (se creează Sheet-ul „Meniu & cumpărături – Ale (memorie)”).
3. Implementare → Implementare nouă → Aplicație web: „Execută ca: eu”, „Acces: oricine”.
4. URL-ul `/exec` se pune în `sync.json` → `python3 tools/build_ale.py`.
