/* Meniu & cumpărături – Ale: memoria aplicației (bifele de cumpărături, ce e acasă / în frigider / congelator, gătit).
   Proiect Apps Script separat; la prima rulare își creează singur Google Sheet-ul „Meniu & cumpărături – Ale (memorie)”. */
const TOKEN = 'ale-991fd18e5283d2b9';
const TABS = [['shop4-', 'Cumpărături, stoc și frigider'], ['cook-', 'Gătit'], ['', 'Galerie și altele']];

function book_() {
  const pr = PropertiesService.getScriptProperties();
  let id = pr.getProperty('SSID'), ss = null;
  if (id) { try { ss = SpreadsheetApp.openById(id); } catch (e) { ss = null; } }
  if (!ss) {
    ss = SpreadsheetApp.create('Meniu & cumpărături – Ale (memorie)');
    pr.setProperty('SSID', ss.getId());
    TABS.forEach(([, n], i) => { const sh = i ? ss.insertSheet(n) : ss.getSheets()[0].setName(n); sh.appendRow(['cheie', 'valoare', 'actualizat']); sh.setFrozenRows(1); });
  }
  return ss;
}
function tab_(ss, k) { return ss.getSheetByName(TABS.find(([p]) => k.indexOf(p) === 0)[1]); }
function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

function doGet(e) {
  const p = (e && e.parameter) || {};
  if (p.token !== TOKEN) return out_({ error: 'token' });
  const ss = book_();
  if (p.k !== undefined) {
    const lock = LockService.getScriptLock(); lock.waitLock(10000);
    try {
      const sh = tab_(ss, p.k), f = sh.getRange('A:A').createTextFinder(p.k).matchEntireCell(true).findNext();
      const row = [p.k, p.v || '', new Date()];
      if (f) sh.getRange(f.getRow(), 1, 1, 3).setValues([row]); else sh.appendRow(row);
    } finally { lock.releaseLock(); }
    return out_({ ok: 1 });
  }
  const o = {};
  TABS.forEach(([, n]) => { const v = ss.getSheetByName(n).getDataRange().getValues(); for (let i = 1; i < v.length; i++) if (v[i][0] !== '') o[String(v[i][0])] = String(v[i][1]); });
  return out_(o);
}

/* rulează o dată din editor (▶ setup) ca să creezi Sheet-ul și să aprobi accesul */
function setup() { Logger.log(book_().getUrl()); }
