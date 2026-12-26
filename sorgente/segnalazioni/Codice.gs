/**
 * Biochiquiz – segnalazioni e conteggio accessi
 * Va incollato in Estensioni → Apps Script del foglio Google "Biochiquiz – Segnalazioni".
 *
 * Fogli:
 *  - Segnalazioni: una riga per ogni errore segnalato dall'app
 *  - Utenti: una riga per telefono (codice casuale anonimo, nessun nome), con giorno e ora di prima e ultima visita
 *  - Giorni: per ogni giorno quanti telefoni hanno aperto l'app, quanti erano nuovi, minuti di studio e risposte
 *  - Argomenti, Tipi: risposte date (e corrette) per argomento e per tipo di domanda
 *
 * Pannello: ogni 10 minuti aggiornaPannello() scrive su Google Drive un file di riepilogo piccolo
 * («Biochiquiz – riepilogo pannello.json») con tutto quello che serve al pannello, così il pannello
 * non deve leggere il foglio intero (Google Drive ne passerebbe solo un estratto, tagliato).
 * Da fare una volta sola dopo aver incollato il codice: scegli «installa» in alto e premi Esegui, poi autorizza.
 */
const FOGLI = {
  Segnalazioni: ['Ricevuta', 'Telefono (codice)', 'ID segnalazione', 'Versione app', 'ID card', 'Argomento', 'Motivo', 'Nota',
    'Domanda', 'Opzioni', 'Risposta giusta (app)', 'Risposta data', 'Modalità', 'Sistema', 'Stato'],
  Utenti: ['Telefono (codice)', 'Prima visita', 'Ultima visita', 'Giorni attivi', 'Versione app', 'Sistema', 'Installata', 'Minuti di studio', 'Risposte', 'Ultima apertura da app installata'],
  Giorni: ['Giorno', 'Telefoni attivi', 'Nuovi telefoni', 'Minuti di studio', 'Risposte'],
  Argomenti: ['Argomento', 'Risposte', 'Corrette'],
  Tipi: ['Tipo di domanda', 'Risposte', 'Corrette'],
};
const FUSO = 'Europe/Rome';

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const r = JSON.parse(e.postData.contents);
    if (r.kind === 'ping') registraAccesso_(r); else registraSegnalazione_(r);
    return ContentService.createTextOutput('{"ok":true}').setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return ContentService.createTextOutput('Biochiquiz: raccolta attiva');
}

const t_ = (v, n) => String(v == null ? '' : v).slice(0, n || 500);   // tronca, per sicurezza
// date scritte come testo (con l'apostrofo) così il foglio non le riformatta
const ora_ = () => "'" + Utilities.formatDate(new Date(), FUSO, 'yyyy-MM-dd HH:mm');
const oggi_ = () => "'" + Utilities.formatDate(new Date(), FUSO, 'yyyy-MM-dd');

function registraSegnalazione_(r) {
  const f = foglio_('Segnalazioni');
  // niente doppioni se il telefono reinvia la stessa segnalazione
  const ids = f.getLastRow() > 1 ? f.getRange(2, 3, f.getLastRow() - 1, 1).getValues().flat() : [];
  if (ids.indexOf(t_(r.reportId, 40)) !== -1) return;
  f.appendRow([ora_(), t_(r.device, 20), t_(r.reportId, 40), t_(r.version, 20), t_(r.cardId, 80), t_(r.topic, 60), t_(r.reason, 60),
    t_(r.note, 800), t_(r.question, 400), t_((r.options || []).join(' | '), 600), t_(r.correct, 200), t_(r.given, 200),
    t_(r.mode, 20), t_(r.platform, 20), 'da rivedere']);
}

function registraAccesso_(r) {
  const dev = t_(r.device, 20);
  if (!/^T-[A-Z0-9]{4,10}$/.test(dev)) return;
  const giorno = oggi_().slice(1);
  const u = foglio_('Utenti');
  const codici = u.getLastRow() > 1 ? u.getRange(2, 1, u.getLastRow() - 1, 1).getValues().flat().map(String) : [];
  const i = codici.indexOf(dev);
  // «Installata» resta «sì» dalla prima apertura dalla schermata Home (riaprire il sito dal browser non la azzera);
  // la colonna 10 dice quando è stata aperta dall'app installata l'ultima volta, così chi la disinstalla esce dal conteggio degli attivi.
  const installata = r.standalone ? 'sì' : 'no';
  let nuovo = false, primoOggi = false;
  if (i === -1) {
    nuovo = primoOggi = true;
    u.appendRow([dev, ora_(), ora_(), 1, t_(r.version, 20), t_(r.platform, 20), installata, '', '', r.standalone ? ora_() : '']);
  } else {
    const riga = i + 2;
    const ultima = String(u.getRange(riga, 3).getValue()).slice(0, 10);
    if (ultima !== giorno) {
      primoOggi = true;
      u.getRange(riga, 4).setValue(Number(u.getRange(riga, 4).getValue() || 0) + 1);
    }
    u.getRange(riga, 3).setValue(ora_());   // giorno e ora dell'ultimo accesso
    u.getRange(riga, 5, 1, 2).setValues([[t_(r.version, 20), t_(r.platform, 20)]]);
    if (r.standalone) { u.getRange(riga, 7).setValue('sì'); u.getRange(riga, 10).setValue(ora_()); }
  }
  // tempo e risposte della sessione (inviati dall'app dalla versione 1.0.7)
  const us = r.usage || {};
  const min = Math.max(0, Math.min(Number(us.sec) || 0, 6 * 3600)) / 60;
  const risp = Math.max(0, Math.min(Number(us.n) || 0, 2000));
  const rigaU = (i === -1 ? u.getLastRow() : i + 2);
  somma_(u, rigaU, 8, min); somma_(u, rigaU, 9, risp);
  const g = foglio_('Giorni');
  const giorni = g.getLastRow() > 1 ? g.getRange(2, 1, g.getLastRow() - 1, 1).getValues().flat().map(x => String(x).slice(0, 10)) : [];
  const j = giorni.indexOf(giorno);
  let rigaG;
  if (j === -1) { g.appendRow([oggi_(), primoOggi ? 1 : 0, nuovo ? 1 : 0, 0, 0]); rigaG = g.getLastRow(); }
  else {
    rigaG = j + 2;
    if (primoOggi) somma_(g, rigaG, 2, 1);
    if (nuovo) somma_(g, rigaG, 3, 1);
  }
  somma_(g, rigaG, 4, min); somma_(g, rigaG, 5, risp);
  conteggi_('Argomenti', us.top); conteggi_('Tipi', us.kind);
}

// aggiunge v alla cella (riga, col), con al massimo una cifra decimale
function somma_(f, riga, col, v) {
  if (!v) return;
  const c = f.getRange(riga, col);
  c.setValue(Math.round((Number(c.getValue() || 0) + v) * 10) / 10);
}

// somma risposte e corrette per chiave (argomento o tipo di domanda)
function conteggi_(nome, mappa) {
  if (!mappa || typeof mappa !== 'object') return;
  const f = foglio_(nome);
  const chiavi = f.getLastRow() > 1 ? f.getRange(2, 1, f.getLastRow() - 1, 1).getValues().flat().map(String) : [];
  Object.keys(mappa).slice(0, 200).forEach(k => {
    const v = mappa[k], n = Math.min(Number(v && v[0]) || 0, 2000), ok = Math.min(Number(v && v[1]) || 0, n);
    const key = t_(k, 60); if (!n || !/^[\w-]+$/.test(key)) return;
    const idx = chiavi.indexOf(key);
    if (idx === -1) { f.appendRow([key, n, ok]); chiavi.push(key); }
    else { somma_(f, idx + 2, 2, n); somma_(f, idx + 2, 3, ok); }
  });
}

function foglio_(nome) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let f = ss.getSheetByName(nome);
  if (!f) {
    f = ss.insertSheet(nome);
    f.appendRow(FOGLI[nome]);
    f.setFrozenRows(1);
    f.getRange(1, 1, 1, FOGLI[nome].length).setFontWeight('bold');
  } else if (f.getLastColumn() < FOGLI[nome].length) {
    f.getRange(1, 1, 1, FOGLI[nome].length).setValues([FOGLI[nome]]).setFontWeight('bold');
  }
  return f;
}


// ---------- Riepilogo per il pannello ----------
const RIEPILOGO_ID = '1KkLkejdeaIM-vrO0zPEITfAqSobZ3USR';   // il file su Google Drive che il pannello legge

// Da eseguire una volta a mano: crea l'aggiornamento automatico ogni 10 minuti e scrive subito il riepilogo
function installa() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'aggiornaPannello').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('aggiornaPannello').timeBased().everyMinutes(10).create();
  aggiornaPannello();
}

function aggiornaPannello() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const leggi = (nome, ncol) => {
    const f = ss.getSheetByName(nome);
    if (!f || f.getLastRow() < 2) return [];
    return f.getRange(2, 1, f.getLastRow() - 1, ncol).getValues()
      .map(r => r.map(c => c instanceof Date ? Utilities.formatDate(c, FUSO, 'yyyy-MM-dd HH:mm') : c));
  };
  const dati = { segnalazioni: leggi('Segnalazioni', 15), utenti: leggi('Utenti', 10), argomenti: leggi('Argomenti', 3), tipi: leggi('Tipi', 3), giorni: leggi('Giorni', 5) };
  const adesso = Utilities.formatDate(new Date(), FUSO, 'yyyy-MM-dd HH:mm');
  DriveApp.getFileById(RIEPILOGO_ID).setContent(JSON.stringify(costruisciRiepilogo_(dati, adesso)));
}

// Calcoli del riepilogo (le colonne di ogni elenco sono nell'ordine che il pannello si aspetta)
function costruisciRiepilogo_(d, adesso) {
  const testo = v => String(v == null ? '' : v).replace(/^'/, '').trim();
  const num = v => { const n = Number(String(v == null ? '' : v).replace(',', '.')); return isFinite(n) ? Math.round(n * 10) / 10 : 0; };
  const piene = righe => righe.filter(r => testo(r[0]) !== '');
  const oggi = adesso.slice(0, 10);
  const limite = new Date(Date.UTC(+oggi.slice(0, 4), +oggi.slice(5, 7) - 1, +oggi.slice(8, 10) - 14)).toISOString().slice(0, 10);

  const utenti = piene(d.utenti).map(r => [testo(r[0]), testo(r[1]), testo(r[2]), num(r[3]), testo(r[4]), testo(r[5]), testo(r[6]), num(r[7]), num(r[8]), testo(r[9])]);
  const studenti = utenti.filter(u => u[8] > 0).sort((a, b) => b[8] - a[8]);
  const minuti = studenti.map(u => u[7]).sort((a, b) => a - b);
  const mediana = minuti.length ? (minuti.length % 2 ? minuti[(minuti.length - 1) / 2] : (minuti[minuti.length / 2 - 1] + minuti[minuti.length / 2]) / 2) : 0;
  const tondo = x => Math.round(x * 10) / 10;
  const sintesi = [
    utenti.length,
    utenti.filter(u => u[6] === 'sì').length,
    studenti.length,
    studenti.length ? tondo(minuti.reduce((s, x) => s + x, 0) / studenti.length) : 0,
    tondo(mediana),
    tondo(utenti.reduce((s, u) => s + u[8], 0)),
    studenti.filter(u => u[3] >= 2).length,
    utenti.filter(u => u[6] === 'sì' && (u[9] || u[2]).slice(0, 10) >= limite).length,
  ];
  const perGiorno = {};
  utenti.forEach(u => {
    const g = u[1].slice(0, 10); if (!g) return;
    const x = perGiorno[g] = perGiorno[g] || [g, 0, 0, 0];
    x[1]++; if (u[6] === 'sì') x[2]++; if (u[8] > 0) x[3]++;
  });
  return {
    versione: 1,
    generato: adesso,
    schede: {
      segnalazioni: piene(d.segnalazioni).map(r => r.slice(0, 15).map(testo)),
      utenti: utenti,
      uso_argomenti: piene(d.argomenti).map(r => [testo(r[0]), num(r[1]), num(r[2])]),
      uso_tipi: piene(d.tipi).map(r => [testo(r[0]), num(r[1]), num(r[2])]),
      giorni: piene(d.giorni).map(r => [testo(r[0]).slice(0, 10), num(r[1]), num(r[2]), num(r[3]), num(r[4])]).sort((a, b) => a[0] < b[0] ? -1 : 1),
      sintesi: [sintesi],
      installazioni: Object.keys(perGiorno).sort().map(g => perGiorno[g]),
      studenti: studenti.map(u => [u[0], u[8], u[7], u[3]]),
    },
  };
}
