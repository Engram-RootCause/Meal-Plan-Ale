"""Teste pentru Meniu & cumpărături – Ale. usage: python3 tests/run.py (după python3 tools/build_ale.py)"""
import os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails, n = [], 0


def check(ok, msg):
    global n
    n += 1
    if not ok: fails.append(msg)


with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    reqs = []
    pg.on('request', lambda r: reqs.append(r.url))
    pg.goto('file://' + os.path.join(ROOT, 'index.html')); pg.wait_for_timeout(400)

    # ciclul: 30 de zile, pornit pe 9 dec 2026, se reia; numele zilei din calendar
    r = pg.evaluate('''()=>({pl:PL,d0:dDate(0),n0:DD(0).name,n30:DD(30).name,same:JSON.stringify(DD(3).meals)===JSON.stringify(DD(33).meals),
        wd:[...Array(90).keys()].every(k=>{const x=new Date(2026,11,9+k);return DD(k).name===WDN[x.getDay()]})})''')
    check(r['pl'] == 30 and r['d0'] == '9 dec' and r['n0'] == 'Miercuri' and r['n30'] == 'Vineri' and r['same'] and r['wd'], f'ciclu 30 zile / calendar: {r}')

    # o singură persoană: fără Gustare 2 doar pentru Cătălin, who = 'a'
    r = pg.evaluate('''()=>({who,only:DAYS.some(d=>d.meals.some(m=>m.only))})''')
    check(r['who'] == 'a' and not r['only'], f'o singură persoană: {r}')

    # kcal pe zi (cu cafeaua): zilele din planul V2 1545 ±40, zilele de sărbători ±50; macro pe zi ±30% la V2
    r = pg.evaluate('''()=>{const t=[1500,115,48,152],bad=[];const V2=k=>DD(k).meals.some(m=>R[m.id]&&R[m.id].v2);
        for(let k=0;k<PL;k++){const o=dayTot(k,'a');if(V2(k)){if(Math.abs(o.k-1545)>40)bad.push(k+' kcal '+Math.round(o.k));
          [[o.p,t[1],'P'],[o.f,t[2],'G'],[o.c,t[3],'C']].forEach(([v,x,l])=>{if(Math.abs(v-x)>.3*x)bad.push(k+' '+l+' '+Math.round(v));});}
          else if(Math.abs(o.k-1545)>50)bad.push(k+' kcal sărbători '+Math.round(o.k));}return bad;}''')
    check(not r, f'kcal / macro pe zi: {r}')

    # prânz și cină: perechile gătite pe 2 zile nu se rup la reluarea ciclului
    r = pg.evaluate('''()=>{const bad=[];for(let k=0;k<PL+2;k++)DD(k).meals.forEach(m=>{if(m.rest){const p=DD(k-1).meals.find(x=>x.slot===m.slot);if(!p||p.n!==2)bad.push(k+' '+m.slot);}});return bad;}''')
    check(not r, f'rest fără zi de gătit înainte: {r}')

    # randare: 75 de zile, Gătit și Cumpărături pe 1–4 zile, fără erori și fără numele celorlalți
    bad = []
    for k in range(-1, 75):
        for tab in ('cook', 'shop'):
            for sp in ((1,) if tab == 'cook' else (1, 2, 3, 4)):
                pg.evaluate(f'()=>{{cur={k};SPAN={sp};setTab("{tab}");}}')
                t = pg.evaluate('document.body.innerText')
                for w in ('Cătălin', 'Ana ', 'Ana\n', 'Amândoi', 'NaN', 'undefined'):
                    if w in t: bad.append((k, tab, sp, w))
                if tab == 'shop' and k >= 0 and sp == 1:
                    cnt = pg.evaluate('document.querySelectorAll("#shop .it, .it").length')
                    if cnt < 3: bad.append((k, 'listă goală', cnt))
    check(not bad, f'randare / nume / liste: {bad[:10]}')
    check(not errs, f'erori JS: {errs[:3]}')

    # nimic comun cu aplicația Cătălin & Ana
    r = pg.evaluate('''()=>({sync:SYNC,tok:STOK,title:document.title})''')
    check('AKfycbwC_2DV7' not in (r['sync'] or '') and r['tok'] != 'mp-catalin-ana-2026' and 'Ale' in r['title'], f'separare: {r}')
    check(not [u for u in reqs if 'AKfycbwC_2DV7' in u], 'cereri către sheet-ul Cătălin & Ana')

print(('PICĂ %d din %d verificări:' % (len(fails), n)) if fails else 'OK: %d verificări' % n)
for f in fails: print(' -', f)
sys.exit(1 if fails else 0)
