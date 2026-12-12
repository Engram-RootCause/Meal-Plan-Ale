"""Meniu & cumpărături – Ale: aplicație separată, construită o singură dată din copia meniului Anei (base/ana.html).

Ce face:
- ia meniul Anei (porțiile Anei) pe 30 de zile: zilele 9 dec – 6 ian din aplicația Cătălin & Ana (29 de zile)
  plus o copie a zilei de 23 dec (zi gătită singură), ca ciclul să aibă 30 de zile și perechile de gătit pe 2 zile să nu se rupă;
- ciclul pornește pe 9 dec 2026 și se reia după 30 de zile, după calendar (numele zilei vine din dată);
- o singură persoană (Ale): fără Cătălin, fără Gustare 2, fără butonul 👥;
- nimic comun cu aplicația Cătălin & Ana: altă sincronizare (alt Google Sheet, alt token), alt nume, alte chei.

usage: python3 tools/build_ale.py   (scrie index.html)
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'base', 'ana.html'), encoding='utf-8').read()
cfg = json.load(open(os.path.join(ROOT, 'sync.json'), encoding='utf-8'))

L = src.split('\n')
iD = next(i for i, l in enumerate(L) if l.startswith('const DAYS='))
DAYS = json.loads(L[iD][11:].rstrip(';'))
assert len(DAYS) == 42
CYC = [DAYS[k] for k in range(13, 42)] + [DAYS[27]]
for d in CYC:
    d['meals'] = [m for m in d['meals'] if m.get('only') != 'c']
    for m in d['meals']:
        if m.get('note', '').startswith('Doar Cătălin'): m['note'] = ''
assert len(CYC) == 30
# ziua 0 (9 dec la Ana) avea restul plăcintei gătite cu o zi înainte; în ciclu ziua dinainte e alta -> gustare de sine stătătoare, aceleași kcal (196 -> 200)
g0 = next(m for m in CYC[0]['meals'] if m['slot'] == 'Gustare')
assert g0.get('rest')
CYC[0]['meals'][CYC[0]['meals'].index(g0)] = {'slot': 'Gustare', 'id': 'V2S12_k272_ea', 'n': 1, 'note': ''}
L[iD] = 'const DAYS=' + json.dumps(CYC, ensure_ascii=False, separators=(',', ':')) + ';'
s = '\n'.join(L)


def rep(old, new, count=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, count)


# ciclu de 30 de zile pornit pe 9 dec 2026; numele zilei din calendar
rep('const START=new Date(2026,10,26)', 'const START=new Date(2026,11,9)')
rep('const SWAPD={3:[1,3],6:[1,3]};', 'const SWAPD={};const WDN=["Duminică","Luni","Marți","Miercuri","Joi","Vineri","Sâmbătă"];')
rep("const DD=k=>{const d=DAYS[((k%PL)+PL)%PL],s=SWAPD[k];if(!s)return d;",
    "const DD=k=>{const d0=DAYS[((k%PL)+PL)%PL],x0=new Date(START.getFullYear(),START.getMonth(),START.getDate()+k),d={...d0,name:WDN[x0.getDay()]},s=SWAPD[k];if(!s)return d;")
rep('for(let k=a;k<Math.max(a+15,39);k++)', 'for(let k=a;k<a+15;k++)')

# 12 dec (comentariu): Ale n-a cumpărat nimic înainte de 12 dec -> fără stoc moștenit de la Cătălin & Ana,
# iar în primul ciclu stocul (frigider, congelator, resturi) se calculează doar de la prima ei zi
import re as _re
s = _re.sub(r"const HOME_STOCK=\{[^;]*\};", "const HOME_STOCK={};const FIRST=3;", s, count=1)
assert 'const FIRST=3;' in s
rep(" for(let di=c0;di<=ni;di++){const t=N[di],rows={},ev=[];", " for(let di=(ni>=FIRST?Math.max(c0,FIRST):c0);di<=ni;di++){const t=N[di],rows={},ev=[];")

# o singură persoană: porțiile Anei, fără selectorul 👥
rep("let who=g('mp-who','both');if(!['both','c','a'].includes(who))who='both';", "let who='a';")
rep("document.querySelectorAll('#whom button').forEach(b=>b.onclick=()=>{who=b.dataset.w;",
    "document.querySelectorAll('#whom button').forEach(b=>b.onclick=()=>{who='a';")
rep('</style>', '#whob,#whom{display:none!important}</style>')

# sincronizare proprie (alt Google Sheet); fără URL → doar pe telefon
rep("const SYNC='https://script.google.com/macros/s/AKfycbwC_2DV7jhuLYcP5Ui3QScNkrl31Rs3gXP9yOb1g9BnriPfm59cRdDZNj1OoTUEw574/exec',STOK='mp-catalin-ana-2026';",
    "const SYNC=%s,STOK=%s;" % (json.dumps(cfg['url']), json.dumps(cfg['token'])))
rep("const spush=(k,v)=>{try{fetch(", "const spush=(k,v)=>{if(!SYNC)return;try{fetch(")
rep("function spull(){try{fetch(", "function spull(){if(!SYNC)return;try{fetch(")

# rețeta de boloneză: la Ale carnea se gătește (la Ana era deja gătită)
s = s.replace('Adaugă carnea de vită gătită deja (230 g la 2 porții), amestecă 3 min',
              'Rumenește separat carnea tocată 6–8 min, adaug-o în sos, amestecă 3 min')

# nume
rep('<title>Meniu & cumpărături – Cătălin & Ana</title>', '<title>Meniu & cumpărături – Ale</title>')
rep("title:'Meniu & cumpărături – Cătălin & Ana'", "title:'Meniu & cumpărături – Ale'")
rep('name:"Meniu – Cătălin & Ana"', 'name:"Meniu – Ale"')
s = s.replace("aToday:'Ana azi'", "aToday:'Ale azi'")
s = s.replace("a:['👤','Ana']", "a:['👤','Ale']")
s = s.replace('<b>Ana</b>', '<b>Ale</b>')

open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(s)
print('ok, zile în ciclu:', len(CYC))
