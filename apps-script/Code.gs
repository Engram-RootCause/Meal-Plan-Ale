/* Meniu & cumpărături – Ale: memoria aplicației (bifele de cumpărături, ce e acasă / în frigider / congelator, gătit).
   Proiect Apps Script separat; scrie în Sheet-ul ei (SSID). */
const SSID = '1nT9sdSEPjWlVJ-xc3EfrX3zGdlgJLUovyCE1S1D9L0o';  /* Sheet-ul de memorie al Alei */
const TOKEN = 'ale-991fd18e5283d2b9';
const TABS = [['shop4-', 'Cumpărături, stoc și frigider'], ['cook-', 'Gătit'], ['', 'Galerie și altele']];

function book_() {
  const ss = SpreadsheetApp.openById(SSID);
  TABS.forEach(([, n], i) => {
    if (ss.getSheetByName(n)) return;
    const sh = (i === 0 && ss.getSheets().length === 1 && ss.getSheets()[0].getLastRow() === 0) ? ss.getSheets()[0].setName(n) : ss.insertSheet(n);
    sh.appendRow(['cheie', 'valoare', 'actualizat']); sh.setFrozenRows(1);
  });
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

/* rulează o dată din editor (▶ setup) ca să pregătești taburile și să aprobi accesul */
function setup() { Logger.log(book_().getUrl()); }
