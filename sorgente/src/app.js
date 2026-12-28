/* Biochiquiz — logica dell'app. Dati in window.BQ_DATA = {molecules, content}. */
(function () {
  "use strict";
  const D = window.BQ_DATA;
  const MOL = Object.fromEntries(D.molecules.map(m => [m.id, m]));
  const C = D.content;
  // Indirizzo della web app di Google Apps Script che scrive le segnalazioni nel foglio Google.
  // Vuoto = le segnalazioni restano sul telefono e si possono copiare da Altro.
  const REPORT_URL = "https://script.google.com/macros/s/AKfycbx201q-0i5Qu-i0NqqgYbbw6YqdEmhC2zHkL0TAYYYj_l8PksMI1V5xpO2wg7bJxSxKOw/exec";
  const REPORT_KEY = "bq.reports";
  const STORE_KEY = "bq.v1";
  const $ = (s, el = document) => el.querySelector(s);
  const h = (tag, attrs = {}, ...kids) => {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (v == null || v === false) continue;
      if (k === "class") el.className = v;
      else if (k === "html") el.innerHTML = v;
      else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v === true ? "" : v);
    }
    for (const kid of kids.flat()) if (kid != null && kid !== false) el.append(kid.nodeType ? kid : document.createTextNode(kid));
    return el;
  };
  // Logo: stessa geometria dell'icona (build_app.py, LOGO)
  const LOGO_SVG = '<svg viewBox="0 0 100 100"><defs><filter id="lg-b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter><linearGradient id="lg-o" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8c32"/><stop offset="1" stop-color="#f56914"/></linearGradient></defs><path d="M50.00 22.50 L74.25 36.50 L74.25 64.50 L50.00 78.50 L25.75 64.50 L25.75 36.50Z" transform="translate(0 3)" fill="none" stroke="#140c5a" stroke-width="6" stroke-linejoin="round" opacity=".3" filter="url(#lg-b)"/><path d="M50.00 22.50 L74.25 36.50 L74.25 64.50 L50.00 78.50 L25.75 64.50 L25.75 36.50Z" fill="#fff" fill-opacity=".09" stroke="#fff" stroke-width="4.8" stroke-linejoin="round"/><circle cx="50" cy="50.5" r="11.3" fill="none" stroke="url(#lg-o)" stroke-width="5.4"/></svg>';
  // spunta "verificata" a rosetta, stile Instagram
  const VERIFIED_SVG = '<svg viewBox="0 0 24 24"><path d="M12.00 1.40 L14.38 3.11 L17.30 2.82 L18.51 5.49 L21.18 6.70 L20.89 9.62 L22.60 12.00 L20.89 14.38 L21.18 17.30 L18.51 18.51 L17.30 21.18 L14.38 20.89 L12.00 22.60 L9.62 20.89 L6.70 21.18 L5.49 18.51 L2.82 17.30 L3.11 14.38 L1.40 12.00 L3.11 9.62 L2.82 6.70 L5.49 5.49 L6.70 2.82 L9.62 3.11Z" fill="#0095f6" stroke="#0095f6" stroke-width="1.6" stroke-linejoin="round"/><path d="M7.6 12.3l3 3 5.8-6.2" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const ICON = {
    feed: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="4"/><path d="M9 9h6M9 13h4"/></svg>',
    topics: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h2M4 12h2M4 18h2M10 6h10M10 12h10M10 18h10"/></svg>',
    stats: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 20V11M12 20V5M19 20v-6"/></svg>',
    info: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg>',
    check: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    chev: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg>',
    down: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5v14M6 13l6 6 6-6"/></svg>',
    flag: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21V4M5 4h11l-2 4 2 4H5"/></svg>',
    flask: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6L4.5 18.5A2 2 0 006.2 21.5h11.6a2 2 0 001.7-3L14 9V3"/><path d="M7.5 15h9"/></svg>',
    star: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg>',
    hex: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 3l7.8 4.5v9L12 21l-7.8-4.5v-9z"/></svg>',
    rxn: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h14M13 8l4 4-4 4"/><path d="M20 6v12"/></svg>',
    path: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="5" r="2"/><circle cx="18" cy="19" r="2"/><path d="M6 7v4a4 4 0 004 4h4a4 4 0 014 4"/></svg>',
    share: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M8 7l4-4 4 4"/><path d="M5 12v7a2 2 0 002 2h10a2 2 0 002-2v-7"/></svg>',
    dots: '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg>',
    book: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2z"/><path d="M4 19V5M8 7h7"/></svg>',
    moon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 019.5 4a8 8 0 1010.5 10.5z"/></svg>',
    board: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21l4-4 4 4M7 9h6M7 12h9"/></svg>',
    pen: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16z"/></svg>',
  };
  ICON.flame = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3c1 3.5 5 5.5 5 10a5 5 0 01-10 0c0-2.2 1-3.7 2-4.8.3 1.8 1.2 2.8 2.3 2.8C11 8.5 11 6 12 3z"/></svg>';
  const svgIcon = n => { const s = h("span", { html: ICON[n] }); return s.firstChild; };

  /* ---------------- Stato locale ---------------- */
  const blank = () => ({ selected: [], lastChecked: null, onlyLast: false, mode: "write", theme: "system", welcomed: false, newPerDay: 20, device: "", levels: { f: true, m: true, a: true, l: true, h: true }, progressive: true, study: "", hardStats: {}, cards: {}, days: {} });
  let S = blank();
  try { const raw = localStorage.getItem(STORE_KEY); if (raw) S = Object.assign(blank(), JSON.parse(raw)); } catch (e) { /* storage non disponibile */ }
  // dal vecchio sistema a scatole: quelle card ripartono come nuove
  Object.keys(S.cards).forEach(k => { if (!S.cards[k].type) delete S.cards[k]; });
  // modalità di studio: graduale (sblocco al 70%), libera (scegli i livelli), hard (solo domande toste, si scrive)
  if (!["grad", "free", "hard"].includes(S.study)) S.study = S.progressive === false ? "free" : "grad";
  if (!S.hardStats) S.hardStats = {};
  if (S.levels && S.levels.h === undefined) S.levels.h = true;
  // guida al primo utilizzo: chi usava già l'app non la rivede
  if (S.tour === undefined) S.tour = !!S.welcomed;
  // chi usa già l'app non deve rivedere né il suggerimento sugli argomenti né l'invito a installare
  if (S.scopeHint === undefined) S.scopeHint = !!S.welcomed;
  if (S.nudged === undefined) S.nudged = !!S.welcomed;
  // codice casuale del telefono: raggruppa le segnalazioni della stessa persona senza sapere chi è
  // Su iPhone Safari e l'app installata hanno memorie separate: senza questo, chi installa dopo aver usato il sito risulta come due telefoni.
  // Nel browser il codice viaggia nell'indirizzo (#d=CODICE.ora); l'app appena installata, ancora senza codice, lo adotta se è di meno di 2 ore fa.
  const IN_APP = (() => { try { return matchMedia("(display-mode: standalone)").matches || navigator.standalone === true; } catch (e) { return false; } })();
  if (!S.device && IN_APP) {
    try {
      const m = location.hash.match(/(?:^#|&)d=(T-[A-Z0-9]{4,10})\.([0-9a-z]+)/);
      if (m && Date.now() - parseInt(m[2], 36) < 2 * 3600 * 1000) { S.device = m[1]; S.adopted = true; }
    } catch (e) { }
  }
  if (!S.device) S.device = "T-" + Math.random().toString(36).slice(2, 6).toUpperCase() + Math.random().toString(36).slice(2, 4).toUpperCase();
  const marcaCodice = () => {
    try { history.replaceState(null, "", location.pathname + location.search + (IN_APP ? "" : "#d=" + S.device + "." + Date.now().toString(36))); } catch (e) { }
  };
  marcaCodice();
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") marcaCodice(); });
  const save = () => { try { localStorage.setItem(STORE_KEY, JSON.stringify(S)); } catch (e) { } };

  /* ---------------- Argomenti ---------------- */
  const TOPICS = {};
  C.topics.forEach(sub => sub.blocks.forEach(b => b.topics.forEach(t => { TOPICS[t.id] = Object.assign({ subject: sub.subject, block: b.name }, t); })));

  /* ---------------- Mazzo di card ---------------- */
  const CARDS = [];
  const MOL_PATHS_IDS = "glc g6p f6p fbp dhap ga3p bpg13 pg3 pg2 pep pyr oaa mal lac ala gly gro3p cit icit akg suc fum g1p fru gal man r5p ru5p xu5p pg6 e4p s7p acal etoh asp glu".split(" ");
  D.molecules.forEach(m => CARDS.push({ id: "mol:" + m.id, kind: "mol", mol: m.id, topics: C.moleculeTopics[m.id] || [], level: "f" }));
  // seconda card per molecola: dalla struttura alla via in cui si incontra
  D.molecules.forEach(m => { if ((C.moleculeTopics[m.id] || []).length && MOL_PATHS_IDS.includes(m.id)) CARDS.push({ id: "mv:" + m.id, kind: "mv", mol: m.id, topics: C.moleculeTopics[m.id], level: "m" }); });
  C.reactions.forEach(r => CARDS.push({ id: "rx:" + r.id, kind: "rx", rx: r, topics: [r.topic], level: "m" }));
  (C.exam || []).forEach(x => CARDS.push({ id: "ex:" + x.id, kind: "ex", ex: x, topics: [x.topic], level: x.level || "m" }));
  (C.bank || []).forEach(x => CARDS.push({ id: "q:" + x.id, kind: "ex", ex: x, bank: true, topics: [x.topic], level: x.level }));
  C.pathways.forEach(p => p.steps.forEach((st, i) => CARDS.push({ id: `nx:${p.id}:${i}`, kind: "nx", path: p, step: st, idx: i, topics: [st.topic || p.topic], level: "m" })));
  const CARD = Object.fromEntries(CARDS.map(c => [c.id, c]));

  const allReadyIds = () => Object.keys(TOPICS).filter(id => TOPICS[id].ready);
  const totalAnswers = () => Object.values(S.days || {}).reduce((a, d) => a + (d.n || 0), 0);
  const activeTopics = () => {
    if (S.onlyLast && S.lastChecked && S.selected.includes(S.lastChecked)) return [S.lastChecked];
    return S.selected.filter(t => TOPICS[t] && TOPICS[t].ready);
  };
  /* ---------------- Livelli ----------------
     Facile → Intermedio → Avanzato → 30 e lode. In modalità progressiva, per ogni argomento il livello successivo si sblocca
     quando almeno il 70% delle card del livello precedente è stato imparato (passato in ripasso). */
  const LEVELS = ["f", "m", "a", "l", "h"];
  const LEVEL_NAME = { f: "Facile", m: "Intermedio", a: "Avanzato", l: "30 e lode", h: "Difficile" };
  const STUDY_NAME = { grad: "Graduale", free: "Libera", hard: "Difficili" };
  const isHard = () => S.study === "hard";
  // in hard mode: solo le domande Hard, ragionate in stile esame (livello h)
  const inHard = c => c.kind === "ex" && c.level === "h";
  const UNLOCK = 0.7;
  const learned = c => { const x = S.cards[c.id]; return !!x && (x.type === "review" || (x.type === "relearn")); };
  function topicLevelState(tid) {
    const cs = CARDS.filter(c => c.topics.includes(tid));
    const by = {}; LEVELS.forEach(l => { const a = cs.filter(c => c.level === l); by[l] = { n: a.length, ok: a.filter(learned).length }; });
    let open = 0; // indice del livello più alto sbloccato
    for (let i = 0; i < LEVELS.length - 1; i++) {
      const cur = by[LEVELS[i]];
      if (cur.n === 0 || cur.ok / cur.n >= UNLOCK) open = i + 1; else break;
    }
    return { by, open };
  }
  const levelAllowed = (c, unlockCache) => {
    if (isHard()) return inHard(c);
    if (!S.levels[c.level]) return false;
    if (S.study !== "grad") return true;
    return c.topics.some(t => { const st = unlockCache[t] || (unlockCache[t] = topicLevelState(t)); return LEVELS.indexOf(c.level) <= st.open; });
  };
  const eligible = () => {
    const a = new Set(activeTopics()), cache = {};
    return CARDS.filter(c => c.topics.some(t => a.has(t)) && levelAllowed(c, cache));
  };
  const cardsInTopic = id => CARDS.filter(c => c.topics.includes(id)).length;
  const topicMeta = id => {
    if (isHard()) { const n = CARDS.filter(c => c.topics.includes(id) && inHard(c)).length; return `${n} card in hard mode`; }
    if (S.study !== "grad") return `${cardsInTopic(id)} card`;
    const st = topicLevelState(id);
    return `${cardsInTopic(id)} card · ${LEVEL_NAME[LEVELS[st.open]]}`;
  };

  /* ---------------- Ripetizione spaziata: algoritmo SM-2 ----------------
     Card nuove → passi di apprendimento (1 min, 10 min) → ripasso a giorni con intervallo × facilità.
     Card nuova giusta al primo colpo: niente passi, torna direttamente tra CFG.firstRightIvl giorni (più varietà nella sessione).
     Errore su una card imparata = "lapse": facilità −20%, intervallo azzerato a 1 giorno, ripasso tra 10 min.
     La giornata inizia alle 4 di mattina. */
  const MIN = 60e3, HOUR = 36e5, DAY = 864e5;
  const CFG = { learn: [1 * MIN, 10 * MIN], relearn: [10 * MIN], gradIvl: 1, easyIvl: 4, startEase: 2.5, minEase: 1.3,
    easyBonus: 1.3, hardMult: 1.2, learnAhead: 20 * MIN, leech: 8, mature: 21, hardRelearn: [1 * MIN, 10 * MIN], firstRightIvl: 2, recentWin: 15 };
  const dayStart = t => { const d = new Date(t - 4 * HOUR); d.setHours(4, 0, 0, 0); return d.getTime(); };
  const today = () => { const d = new Date(dayStart(Date.now())); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
  const newState = () => ({ type: "new", step: 0, ease: CFG.startEase, ivl: 0, due: 0, lapses: 0, right: 0, wrong: 0, seen: 0 });
  const fuzz = ivl => { if (ivl < 3) return ivl; const f = Math.max(1, Math.round(ivl * .05)); return ivl + Math.round((Math.random() * 2 - 1) * f); };
  // r: 1 = Di nuovo, 2 = Difficile, 3 = Buono, 4 = Facile
  function schedule(st, r, now, noFuzz) {
    const fz = noFuzz ? x => x : fuzz;
    if (st.type !== "review") {
      const relearning = st.type === "relearn";
      const steps = relearning ? (isHard() ? CFG.hardRelearn : CFG.relearn) : CFG.learn;
      const firstTry = st.type === "new";
      if (firstTry) st.type = "learn";
      // giusta al primo colpo: salta i passi di apprendimento, non ritorna nella stessa sessione
      if (firstTry && r >= 3) { st.ivl = r === 4 ? CFG.easyIvl : CFG.firstRightIvl; st.type = "review"; st.step = 0; st.due = dayStart(now) + st.ivl * DAY; return; }
      if (r === 1) { st.step = 0; st.due = now + steps[0]; return; }
      if (r === 2) { const cur = steps[st.step] || steps[0], nxt = steps[st.step + 1]; st.due = now + (nxt ? (cur + nxt) / 2 : cur * 1.5); return; }
      if (r === 3 && st.step + 1 < steps.length) { st.step++; st.due = now + steps[st.step]; return; }
      if (!relearning) st.ivl = r === 4 ? CFG.easyIvl : CFG.gradIvl;
      st.type = "review"; st.step = 0; st.due = dayStart(now) + st.ivl * DAY; return;
    }
    if (r === 1) { const hd = isHard(); st.lapses++; st.ease = Math.max(CFG.minEase, st.ease - (hd ? .25 : .2)); st.ivl = 1; st.type = "relearn"; st.step = 0; st.due = now + (hd ? CFG.hardRelearn[0] : CFG.relearn[0]); return; }
    let ivl;
    if (r === 2) { ivl = Math.max(st.ivl + 1, st.ivl * CFG.hardMult); st.ease = Math.max(CFG.minEase, st.ease - .15); }
    else if (r === 3) ivl = Math.max(st.ivl + 1, st.ivl * st.ease);
    else { ivl = Math.max(st.ivl + 1, st.ivl * st.ease * CFG.easyBonus); st.ease += .15; }
    st.ivl = fz(Math.round(ivl)); st.due = dayStart(now) + st.ivl * DAY;
  }
  const pendingNew = new Set(); // card nuove già messe nel feed ma non ancora risposte
  function grade(id, r, extra) {
    const prev = S.cards[id] ? Object.assign({}, S.cards[id]) : null;
    const now = Date.now();
    const wasNew = !prev || prev.type === "new";
    const apply = rr => {
      const st = Object.assign(newState(), prev || {});
      st.seen++; st.last = now; if (rr === 1) st.wrong++; else st.right++;
      // ripasso extra (card non ancora in scadenza): solo gli errori spostano la programmazione
      if (!(extra && rr > 1)) schedule(st, rr, now);
      st.leech = st.lapses >= CFG.leech;
      S.cards[id] = st;
    };
    apply(r);
    countAnswer(id, r);
    if (isHard() && CARD[id]) CARD[id].topics.forEach(t => { const x = S.hardStats[t] = S.hardStats[t] || { n: 0, ok: 0 }; x.n++; if (r > 1) x.ok++; });
    pendingNew.delete(id);
    const d = today(); S.days[d] = S.days[d] || { n: 0, ok: 0, new: 0 }; S.days[d].n++; if (r > 1) S.days[d].ok++; if (wasNew) S.days[d].new = (S.days[d].new || 0) + 1;
    save();
    return {
      extra, rating: r,
      regrade(rr) { this.rating = rr; apply(rr); save(); },
      preview(rr) { if (extra && rr > 1) return null; const st = Object.assign(newState(), prev || {}); schedule(st, rr, now, true); return st.due - now; },
    };
  }
  const fmtIvl = ms => {
    if (ms == null) return "";
    if (ms < HOUR) return `${Math.max(1, Math.round(ms / MIN))} min`;
    if (ms < DAY * .9) return `${Math.round(ms / HOUR)} h`;
    const d = Math.round(ms / DAY);
    if (d < 30) return d === 1 ? "domani" : `${d} g`;
    return `${(d / 30).toFixed(d < 300 ? 1 : 0).replace(".", ",")} mesi`;
  };
  let shown = 0, recent = [], extraMode = false, extraLeft = 0, doneShown = false;
  const newToday = () => ((S.days[today()] || {}).new || 0) + pendingNew.size;
  // limite di card nuove di oggi: quello scelto in Altro più quelle chieste in più da «Altre domande nuove»
  const newLimit = () => S.newPerDay + ((S.days[today()] || {}).more || 0);
  const isUnseen = c => !pendingNew.has(c.id) && (!S.cards[c.id] || S.cards[c.id].type === "new");
  const EXTRA_ROUND = 20; // il ripasso extra va a giri: poi si torna alla schermata di fine, dove si può passare alle domande nuove
  function pickNext() {
    const pool = eligible(); if (!pool.length) return null;
    const now = Date.now();
    const fresh = c => !recent.includes(c.id);
    const st = c => S.cards[c.id];
    const learning = c => st(c) && (st(c).type === "learn" || st(c).type === "relearn");
    const byDue = (a, b) => st(a).due - st(b).due;
    let l = pool.filter(c => fresh(c) && learning(c) && st(c).due <= now).sort(byDue);
    if (l.length) return { c: l[0] };
    const rv = pool.filter(c => fresh(c) && st(c) && st(c).type === "review" && st(c).due <= now).sort(byDue);
    if (rv.length) return { c: rv[0] };
    if (newToday() < newLimit()) {
      let nw = pool.filter(c => fresh(c) && isUnseen(c));
      if (!isHard()) {
        const minLv = Math.min(...nw.map(c => LEVELS.indexOf(c.level)));
        nw = nw.filter(c => LEVELS.indexOf(c.level) === minLv);
      }
      if (nw.length) { const c = nw[Math.floor(Math.random() * nw.length)]; pendingNew.add(c.id); return { c }; }
    }
    l = pool.filter(c => fresh(c) && learning(c) && st(c).due <= now + CFG.learnAhead).sort(byDue);
    if (l.length) return { c: l[0] };
    if (extraMode && extraLeft-- <= 0) extraMode = false;
    if (extraMode) {
      // ripasso extra: più probabili le card con facilità bassa o molti errori
      const list = pool.filter(c => fresh(c) && st(c));
      const src = list.length ? list : pool.filter(fresh).length ? pool.filter(fresh) : pool;
      // le card sempre giuste tornano raramente, quelle già viste oggi ancora meno
      const sod = dayStart(now);
      const w = src.map(c => { const x = st(c); if (!x) return 1;
        const base = x.wrong === 0 && x.lapses === 0 ? .15 : (3.2 - x.ease) + x.lapses * .5 + (x.wrong > x.right ? 1 : 0) + .2;
        return base * (x.last >= sod ? .3 : 1); });
      let x = Math.random() * w.reduce((a, b) => a + b, 0);
      for (let i = 0; i < src.length; i++) { x -= w[i]; if (x <= 0) return { c: src[i], extra: true }; }
      return { c: src[src.length - 1], extra: true };
    }
    return { done: true };
  }

  /* ---------------- Utilità ---------------- */
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const sample = (arr, n, not = []) => shuffle(arr.filter(x => !not.includes(x))).slice(0, n);
  const norm = s => s.toLowerCase().replace(/α/g, "alfa").replace(/β/g, "beta").normalize("NFD").replace(/[̀-ͯ]/g, "")
    .replace(/\bacido\s+/g, "").replace(/[^a-z0-9]/g, "");
  const digits = s => s.replace(/[^0-9]/g, "");
  function lev(a, b) {
    const m = a.length, n = b.length; if (Math.abs(m - n) > 2) return 9;
    let prev = Array.from({ length: n + 1 }, (_, j) => j);
    for (let i = 1; i <= m; i++) { const cur = [i]; for (let j = 1; j <= n; j++) cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); prev = cur; }
    return prev[n];
  }
  function matchName(input, mol) {
    const x = norm(input); if (!x) return false;
    const cands = [mol.name, ...mol.aliases].map(norm);
    if (cands.includes(x)) return true;
    // tolleranza sui refusi solo se i numeri coincidono (2-PG ≠ 3-PG)
    return cands.some(c => c.length >= 6 && digits(c) === digits(x) && lev(c, x) <= (c.length >= 12 ? 2 : 1));
  }
  const molName = id => MOL[id].name;
  // nomi lunghi (enzimi): tollera qualche refuso, ignora le parentesi
  function matchText(input, answer) {
    const x = norm(input); if (!x) return false;
    const cands = [answer, answer.replace(/\s*\(.*?\)/g, "")].map(norm);
    if (cands.includes(x)) return true;
    return cands.some(c => c.length >= 6 && digits(c) === digits(x) && lev(c, x) <= (c.length >= 20 ? 3 : c.length >= 12 ? 2 : 1));
  }
  // casella per scrivere la risposta (hard mode)
  function writeBox(c, placeholder, test, onDone) {
    const inp = h("input", { type: "text", id: "ans-" + c.id.replace(/\W/g, "-") + "-" + shown, placeholder, autocomplete: "off", autocapitalize: "off", spellcheck: "false", enterkeyhint: "done", "aria-label": placeholder });
    const go = h("button", { class: "btn btn-primary", type: "button" }, "Verifica");
    const form = h("div", { class: "write" }, inp, go);
    const check = () => {
      if (!inp.value.trim()) { inp.focus(); return; }
      const ok = test(inp.value); inp.disabled = go.disabled = true; inp.blur();
      form.classList.add(ok ? "right" : "wrong");
      onDone(ok, form);
    };
    go.addEventListener("click", check);
    inp.addEventListener("keydown", e => { if (e.key === "Enter") check(); });
    return form;
  }
  const subjectOf = topic => ((TOPICS[topic] || {}).subject || "Biochimica II");
  const pg = p => (/^\d/.test(String(p)) ? "p. " : "") + p; // le lezioni senza numeri di pagina si citano per nome
  const ref = (subject, page) => page ? `Riferimento: sbobina di ${subject}, ${pg(page)}` : null;
  // "dal glucosio", "dall'ossalacetato", "sull'1,3-bisfosfoglicerato"
  const prep = (p, id) => { const n = molName(id).toLowerCase(); return /^[aeiou1]|^8|^11/.test(n) ? `${p}ll'${n}` : `${p}l ${n}`; };
  const ALL_ENZYMES = [...new Set([...C.reactions.map(r => r.enzyme), ...C.pathways.flatMap(p => p.steps.map(s => s.enzyme)), ...C.extraEnzymes])];
  const topicLabel = c => { if (c.kind === "mv") return "Vie metaboliche"; const t = TOPICS[c.topics.find(x => activeTopics().includes(x)) || c.topics[0]]; return t ? t.name : ""; };
  let toastTimer;
  // action facoltativa: { label, fn } mostra un pulsante nel toast (es. "Annulla")
  function toast(msg, action) {
    let t = $(".toast"); if (!t) { t = h("div", { class: "toast", role: "status" }); document.body.append(t); }
    t.textContent = msg; t.hidden = false; clearTimeout(toastTimer);
    if (action) t.append(h("button", { class: "toast-act", type: "button", onclick: () => { t.hidden = true; clearTimeout(toastTimer); action.fn(); } }, action.label));
    toastTimer = setTimeout(() => t.hidden = true, action ? 5000 : 2600);
  }

  /* ---------------- Disegno delle molecole ---------------- */
  const isDark = () => document.documentElement.dataset.theme === "dark" ||
    (document.documentElement.dataset.theme !== "light" && matchMedia("(prefers-color-scheme: dark)").matches);
  const molInk = () => getComputedStyle(document.documentElement).getPropertyValue("--mol-ink").trim() || "#222";
  const SVGNS = "http://www.w3.org/2000/svg";
  const svgEl = (tag, a) => { const e = document.createElementNS(SVGNS, tag); for (const k in a) e.setAttribute(k, a[k]); return e; };

  function drawHaworth(m) {
    const hw = m.haworth, ink = molInk();
    const W = 380, H = 236, X = 20;
    const svg = svgEl("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": "Struttura in proiezione di Haworth" });
    const pyr = hw.size === 6;
    // vertici: [O, C anomerico, ... ] in senso orario visto dall'alto
    const P = pyr
      ? { O: [218 + X, 84], ring: [[262 + X, 120], [222 + X, 158], [128 + X, 158], [86 + X, 120], [124 + X, 84]] }
      : { O: [170 + X, 74], ring: [[250 + X, 116], [214 + X, 160], [126 + X, 160], [90 + X, 116]] };
    const verts = [P.O, ...P.ring];
    const front = pyr ? [[1, 2], [2, 3], [3, 4]] : [[1, 2], [2, 3], [3, 4]];
    for (let i = 0; i < verts.length; i++) {
      const a = verts[i], b = verts[(i + 1) % verts.length];
      const isFront = front.some(([x, y]) => (i === x && (i + 1) % verts.length === y));
      svg.append(svgEl("line", { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: ink, "stroke-width": isFront ? 6 : 2, "stroke-linecap": "round" }));
    }
    const txt = (x, y, s, anchor = "middle", size = 16, weight = 600) => {
      const t = svgEl("text", { x, y, "text-anchor": anchor, "font-size": size, "font-weight": weight, fill: ink, "font-family": "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" });
      t.textContent = s; return t;
    };
    // O dell'anello su fondo pieno per interrompere le linee
    svg.append(svgEl("circle", { cx: P.O[0], cy: P.O[1], r: 11, fill: getComputedStyle(document.documentElement).getPropertyValue("--surface-2").trim() }));
    svg.append(txt(P.O[0], P.O[1] + 6, "O", "middle", 17, 700));
    const L = 34;
    hw.positions.forEach((pos, i) => {
      const [x, y] = P.ring[i];
      const cnum = hw.firstC + i;
      // numerazione del carbonio, discreta, all'interno dell'anello
      const cx = (pyr ? 175 : 170) + X, cy = 124;
      const nx = x + (cx - x) * .2, ny = y + (cy - y) * .2 + 4;
      const n = txt(nx, ny, String(cnum), "middle", 10, 600); n.setAttribute("opacity", ".55"); svg.append(n);
      const sub = (lbl, dir) => {
        if (!lbl) return;
        const y2 = y + dir * L;
        svg.append(svgEl("line", { x1: x, y1: y, x2: x, y2: y2 + (dir < 0 ? 6 : -6), stroke: ink, "stroke-width": 2, "stroke-linecap": "round" }));
        const isH = lbl === "H";
        let anchor = "middle", dx = 0;
        if (lbl.length > 3) { anchor = x < 190 ? "end" : "start"; dx = x < 190 ? 12 : -12; }
        svg.append(txt(x + dx, dir < 0 ? y2 - 2 : y2 + 14, lbl, anchor, isH ? 14 : 16, isH ? 500 : 600));
      };
      sub(pos.up, -1); sub(pos.down, 1);
    });
    return svg;
  }

  // Formula condensata verticale (stile Lehninger): una riga per carbonio
  function drawFischer(m) {
    const rows = m.fischer, ink = molInk();
    const FS = 21, STEP = 58, TOP = 30, CX = 190, CW = 7.2, BOND = 26, GAP = 5;
    const H = TOP * 2 + (rows.length - 1) * STEP + 8;
    const svg = svgEl("svg", { viewBox: `0 0 380 ${H}`, role: "img", "aria-label": "Formula di struttura condensata" });
    const font = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif";
    const text = (x, y, s, anchor) => { const t = svgEl("text", { x, y, "text-anchor": anchor, "font-size": FS, "font-weight": 600, fill: ink, "font-family": font }); t.textContent = s; return t; };
    const line = (x1, y1, x2, y2) => svgEl("line", { x1, y1, x2, y2, stroke: ink, "stroke-width": 2, "stroke-linecap": "round" });
    const hbond = (x1, x2, y, order) => {
      if (order === 2) { svg.append(line(x1, y - 3.5, x2, y - 3.5), line(x1, y + 3.5, x2, y + 3.5)); }
      else svg.append(line(x1, y, x2, y));
    };
    rows.forEach((r, i) => {
      const y = TOP + i * STEP, base = y + FS * .36;
      svg.append(text(CX - CW, base, r.c, "start"));
      if (r.l) { const x1 = CX - CW - GAP, x2 = x1 - BOND; hbond(x1, x2, y, r.lb); svg.append(text(x2 - GAP, base, r.l, "end")); }
      if (r.r) { const x1 = CX + CW + GAP, x2 = x1 + BOND; hbond(x1, x2, y, r.rb); svg.append(text(x2 + GAP, base, r.r, "start")); }
      if (r.down) {
        const y1 = y + FS * .62, y2 = y + STEP - FS * .62;
        if (r.down === 2) svg.append(line(CX - 3.5, y1, CX - 3.5, y2), line(CX + 3.5, y1, CX + 3.5, y2));
        else svg.append(line(CX, y1, CX, y2));
      }
    });
    return svg;
  }
  function molBox(id) {
    const m = MOL[id];
    const box = h("div", { class: "mol-box", "data-mol": id });
    box.append(h("div", { class: "mol-tag" }, m.haworth ? "Haworth" : "Formula condensata"));
    box.append(m.haworth ? drawHaworth(m) : drawFischer(m));
    return box;
  }
  function redrawMolecules() {
    document.querySelectorAll(".mol-box[data-mol]").forEach(box => box.replaceWith(molBox(box.dataset.mol)));
  }

  /* ---------------- Card ---------------- */
  /* ---------------- Segnalazioni ---------------- */
  const REASONS = ["Risposta sbagliata", "Spiegazione sbagliata o poco chiara", "Formula o struttura sbagliata", "Domanda ambigua", "Errore di battitura", "Altro"];
  const loadReports = () => { try { return JSON.parse(localStorage.getItem(REPORT_KEY) || "[]"); } catch (e) { return []; } };
  const saveReports = r => { try { localStorage.setItem(REPORT_KEY, JSON.stringify(r)); } catch (e) { } };
  let sending = false;
  // statistiche d'uso anonime: codice casuale, versione, sistema, tempo di studio, risposte per argomento e per tipo
  const usage = () => (S.usage = S.usage || { sec: 0, n: 0, ok: 0, top: {}, kind: {} });
  const kindKey = c => c.kind === "ex" ? (c.bank ? "q-" + (c.level || "m") : "ver") : c.kind;
  function countAnswer(id, r) {
    const c = CARD[id]; if (!c) return;
    const u = usage(), ok = r > 1 ? 1 : 0;
    u.n++; u.ok += ok;
    const add = (o, k) => { const x = o[k] = o[k] || [0, 0]; x[0]++; x[1] += ok; };
    add(u.top, (c.topics || [])[0] || "?"); add(u.kind, kindKey(c));
  }
  // tempo di studio: conta solo con l'app aperta e usata negli ultimi 2 minuti
  let lastAct = Date.now();
  ["pointerdown", "keydown", "scroll", "touchstart"].forEach(e => document.addEventListener(e, () => { lastAct = Date.now(); }, { passive: true, capture: true }));
  setInterval(() => { if (document.visibilityState === "visible" && Date.now() - lastAct < 120000) { usage().sec += 15; save(); } }, 15000);
  const pingBody = () => JSON.stringify({ kind: "ping", device: S.device, version: "v" + C.version, platform: platform(), standalone: standalone(), usage: S.usage || null });
  const pinged = () => { S.lastPing = today(); S.lastPingAt = Date.now(); S.usage = null; save(); };
  async function pingUsage() {
    if (!REPORT_URL || !navigator.onLine) return;
    // al massimo un segnale ogni 30 minuti: il foglio conta i giorni e registra l'ora dell'ultimo accesso
    if (S.lastPing === today() && Date.now() - (S.lastPingAt || 0) < 30 * 60 * 1000) return;
    try {
      await fetch(REPORT_URL, { method: "POST", mode: "no-cors", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: pingBody() });
      pinged();
    } catch (e) { }
  }
  // quando si chiude o si lascia l'app, manda subito il tempo e le risposte della sessione
  function pingOnLeave() {
    const u = S.usage;
    if (!REPORT_URL || !u || (u.n === 0 && u.sec < 60) || !navigator.sendBeacon) return;
    try { if (navigator.sendBeacon(REPORT_URL, new Blob([pingBody()], { type: "text/plain;charset=utf-8" }))) pinged(); } catch (e) { }
  }
  async function flushReports() {
    if (!REPORT_URL || sending || !navigator.onLine) return;
    sending = true;
    try {
      for (const r of loadReports().filter(x => !x.sent)) {
        try {
          // text/plain evita il preflight CORS; la risposta è opaca ma la richiesta arriva
          await fetch(REPORT_URL, { method: "POST", mode: "no-cors", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(r) });
          const all = loadReports(); const x = all.find(y => y.reportId === r.reportId); if (x) { x.sent = Date.now(); saveReports(all); }
        } catch (e) { break; }
      }
    } finally { sending = false; }
  }
  function cardSnapshot(card, cardId) {
    const c = CARD[cardId] || {};
    const opts = [...card.querySelectorAll(".opt-label")].map(x => x.textContent);
    const right = card.querySelector(".opt.right .opt-label"), wrong = card.querySelector(".opt.wrong .opt-label");
    const inp = card.querySelector(".write input");
    let correct = right ? right.textContent : "", given = wrong ? wrong.textContent : right ? right.textContent : "";
    if (c.kind === "mol") correct = MOL[c.mol].name;
    if (c.kind === "ex") correct = c.ex.opts[c.ex.ans];   // anche se la segnalazione arriva prima di rispondere
    if (inp && inp.value) given = inp.value;
    const q = card.querySelector(".q");
    return { cardId, topic: (c.topics || [])[0] || "", question: (q ? q.textContent : "") + (c.kind === "mol" || c.kind === "mv" ? ` [${MOL[c.mol].name}]` : ""), options: opts, correct, given: card.classList.contains("answered") ? given : "" };
  }
  function openReport(card, cardId) {
    const snap = cardSnapshot(card, cardId);
    let reason = null;
    const overlay = h("div", { class: "sheet-wrap", role: "dialog", "aria-modal": "true", "aria-label": "Segnala un errore" });
    const close = () => overlay.remove();
    overlay.addEventListener("click", e => { if (e.target === overlay) close(); });
    const chips = h("div", { class: "chips" });
    const send = h("button", { class: "btn btn-primary", type: "button", disabled: true }, "Invia");
    REASONS.forEach(r => {
      const b = h("button", { type: "button", class: "chip", "aria-pressed": "false" }, r);
      b.addEventListener("click", () => { reason = r; chips.querySelectorAll(".chip").forEach(x => x.setAttribute("aria-pressed", String(x === b))); send.disabled = false; });
      chips.append(b);
    });
    const note = h("textarea", { id: "report-note", rows: "3", maxlength: "800", placeholder: "Cosa non torna? Se puoi, scrivi la versione giusta e la pagina della sbobina." });
    const err = h("div", { class: "field-err", role: "alert" }); err.hidden = true;
    send.addEventListener("click", () => {
      const r = Object.assign({ reportId: Date.now().toString(36) + Math.random().toString(36).slice(2, 7), ts: new Date().toISOString(), version: "v" + C.version, device: S.device, reason, note: note.value.trim(),
        mode: S.mode, platform: platform() }, snap);
      const all = loadReports(); all.push(r); saveReports(all);
      close();
      toast(REPORT_URL ? (navigator.onLine ? "Segnalazione inviata, grazie" : "Segnalazione salvata: parte appena sei online") : "Segnalazione salvata sul telefono");
      flushReports();
    });
    overlay.append(h("div", { class: "sheet" },
      h("div", { class: "sheet-grip", "aria-hidden": "true" }),
      h("div", { class: "row-title", style: "font-size:18px" }, "Segnala un errore"),
      h("div", { class: "row-sub" }, snap.question.length > 110 ? snap.question.slice(0, 108) + "…" : snap.question),
      h("div", { class: "h2", style: "margin:4px 0 0" }, "Che tipo di errore?"), chips,
      h("label", { class: "h2", for: "report-note", style: "margin:4px 0 0" }, "Dettagli (facoltativo)"), note,
      err,
      h("div", { class: "sheet-btns" }, h("button", { class: "btn btn-ghost", type: "button", onclick: close }, "Annulla"), send)));
    document.body.append(overlay);
  }
  function reportLink(cardId) {
    const a = h("button", { class: "report", type: "button" }, svgIcon("flag"), "Segnala errore");
    a.addEventListener("click", () => openReport(a.closest(".card"), cardId));
    return a;
  }
  function shell(c, kicker, tileClass, icon) {
    const card = h("article", { class: "card" + (isHard() ? " hard" : ""), "data-card": c.id });
    const body = h("div", { class: "card-body" });
    body.append(h("div", { class: "card-head" },
      h("div", { class: "tile " + tileClass }, svgIcon(icon)),
      h("div", { style: "flex:1;min-width:0" }, h("div", { class: "card-kicker" }, kicker), h("div", { class: "card-topic" }, topicLabel(c))),
      isHard() && (c.kind === "mol" || c.kind === "rx") ? h("span", { class: "lv lv-h" }, "Difficile")
        : c.level ? h("span", { class: "lv lv-" + c.level }, LEVEL_NAME[c.level]) : null));
    const foot = h("div", { class: "card-foot" }, reportLink(c.id), h("span", { class: "next-hint" }, "Scorri", svgIcon("down")));
    card.append(body, foot);
    return { card, body };
  }
  function noteEl(text) { return h("div", { class: "note" }, h("div", {}, h("b", {}, "⚠ Sbobina · "), text)); }
  // Feedback: riquadro con la spiegazione sotto le opzioni (si può chiudere a tendina)
  function finish(card, anchor, ok, text, meta, note, g) {
    card.classList.add("answered");
    const last = false;
    let rate = null;
    if (g && ok && !g.extra) {
      // dopo una risposta giusta puoi dire quanto è stata facile (Buono è già applicato)
      rate = h("div", { class: "rate", role: "group", "aria-label": "Quanto è stata facile" });
      [[2, "Difficile"], [3, "Buono"], [4, "Facile"]].forEach(([r, l]) => {
        const b = h("button", { type: "button", class: "rate-b", "aria-pressed": String(r === 3) }, h("span", {}, l), h("small", {}, fmtIvl(g.preview(r))));
        b.addEventListener("click", e => { e.stopPropagation(); g.regrade(r); rate.querySelectorAll(".rate-b").forEach(x => x.setAttribute("aria-pressed", String(x === b))); });
        rate.append(b);
      });
    }
    const when = g && !ok ? `Torna tra ${fmtIvl(g.preview(1))}` : g && g.extra ? "Ripasso extra: la programmazione non cambia" : null;
    const pop = h("div", { class: "pop " + (ok ? "ok" : "ko") + (last ? " up" : ""), role: "status" },
      h("div", { class: "pop-head", role: "button", tabindex: "0", "aria-expanded": "true", title: "Chiudi o riapri la spiegazione" },
        h("span", { class: "pop-verdict" }, ok ? "Giusto" : "Sbagliato"),
        h("span", { class: "pop-toggle" }, h("span", { class: "pop-toggle-l" }, "Nascondi"), svgIcon("down"))),
      h("div", { class: "pop-body" },
        text ? h("div", { class: "pop-text" }, text) : null,
        meta ? h("div", { class: "pop-meta" }, meta) : null,
        when ? h("div", { class: "pop-meta" }, when) : null,
        note ? (/^Sbobina /.test(note)
          ? h("div", { class: "pop-note" }, h("b", {}, "⚠ " + note.split(":")[0] + ":"), note.slice(note.indexOf(":") + 1))
          : h("div", { class: "pop-note info" }, h("b", {}, "Nota · "), note)) : null),
      rate);
    // la spiegazione si chiude come un menu a tendina per vedere le opzioni sotto
    const head = pop.querySelector(".pop-head");
    const toggle = e => {
      e.preventDefault(); e.stopPropagation();
      const closed = pop.classList.toggle("collapsed");
      head.setAttribute("aria-expanded", String(!closed));
      if (!pop.classList.contains("below")) anchor.classList.toggle("pop-closed", closed);
      head.querySelector(".pop-toggle-l").textContent = closed ? "Mostra" : "Nascondi";
      // spiegazione chiusa: le opzioni tornano a grandezza piena; riaperta: si ricompattano
      card.classList.toggle("pop-hidden", closed);
      fitAnswered(card, pop, !closed);
    };
    head.addEventListener("click", toggle);
    head.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") toggle(e); });
    pop.addEventListener("click", e => e.stopPropagation());
    // la spiegazione va sotto le opzioni, nello spazio libero della card: non copre più le risposte
    const body = card.querySelector(".card-body");
    pop.classList.add("below");
    if (body) body.append(pop); else { anchor.classList.add("has-pop"); anchor.append(pop); }
    fitAnswered(card, pop, true);
    // vibrazione breve (solo dove il browser la permette, cioè Android) e animazione sulla risposta giusta
    try { if (navigator.vibrate) navigator.vibrate(ok ? 14 : [28, 45, 28]); } catch (e) { /* niente vibrazione */ }
    if (ok) { anchor.classList.add("just-right"); setTimeout(() => anchor.classList.remove("just-right"), 900); }
    else { anchor.classList.add("just-wrong"); setTimeout(() => anchor.classList.remove("just-wrong"), 500); }
  }
  // Dopo la risposta le opzioni non scelte si compattano su una riga (CSS .answered) per lasciare spazio alla spiegazione.
  // Se lo spazio non basta comunque, la card scorre al suo interno e porta in vista la spiegazione.
  function fitAnswered(card, pop, reveal) {
    const body = card.querySelector(".card-body"); if (!body) return;
    requestAnimationFrame(() => {
      body.classList.remove("scroll");
      if (body.scrollHeight <= body.clientHeight + 2) { body.scrollTop = 0; return; }
      body.classList.add("scroll");
      if (!reveal || !pop || pop.parentNode !== body) return;
      const popBottom = pop.offsetTop + pop.offsetHeight - body.offsetTop + 10;
      const need = popBottom - body.clientHeight;
      const maxUp = pop.offsetTop - body.offsetTop - 12; // non spingere l'inizio della spiegazione fuori dall'alto
      const top = Math.max(0, Math.min(need, maxUp));
      try { body.scrollTo({ top, behavior: "smooth" }); } catch (e) { body.scrollTop = top; }
    });
  }
  function optionList(opts, correct, onDone) {
    const wrap = h("div", { class: "options", role: "group" });
    opts.forEach((o, i) => {
      const b = h("button", { class: "opt", type: "button" }, h("span", { class: "key" }, "ABCDE"[i]), h("span", { class: "opt-label" }, o));
      b.addEventListener("click", () => {
        const ok = o === correct;
        wrap.querySelectorAll(".opt").forEach(x => { x.disabled = true; if (x.querySelector(".opt-label").textContent === correct) x.classList.add("right"); });
        if (!ok) b.classList.add("wrong");
        onDone(ok, b);
      });
      wrap.append(b);
    });
    return wrap;
  }

  // vie metaboliche in cui compare ogni molecola: "si" = compare, "forse" = escluso dai distrattori perché discutibile
  const PATHS = ["Glicolisi", "Gluconeogenesi", "Ciclo di Krebs", "Via dei pentoso fosfati", "Metabolismo del glicogeno", "Fermentazione alcolica",
    "Navetta malato-aspartato", "Navetta del glicerolo fosfato", "Ciclo di Cori", "Ciclo dell'urea", "β-ossidazione degli acidi grassi", "Chetogenesi"];
  const [GLI, GNG, TCA, PPP, GLY, FALC, NMA, NGP, CORI, UREA] = PATHS;
  const MOL_PATHS = {
    glc: [[GLI, GNG, GLY, CORI], [PPP]], g6p: [[GLI, GNG, GLY, PPP], [CORI]], f6p: [[GLI, GNG, PPP], [CORI]], fbp: [[GLI, GNG], [CORI]],
    dhap: [[GLI, GNG, NGP], [CORI]], ga3p: [[GLI, GNG, PPP], [CORI]], bpg13: [[GLI, GNG], [CORI]], pg3: [[GLI, GNG], [CORI]], pg2: [[GLI, GNG], [CORI]],
    pep: [[GLI, GNG], [CORI]], pyr: [[GLI, GNG, FALC, CORI], [TCA]], oaa: [[TCA, GNG, NMA], [UREA, CORI]], mal: [[TCA, GNG, NMA], [CORI]],
    lac: [[CORI, GNG], [GLI]], ala: [[GNG], [UREA]], gly: [[GNG], []], gro3p: [[NGP, GNG], []],
    cit: [[TCA], []], icit: [[TCA], []], akg: [[TCA], [NMA, UREA, GNG]], suc: [[TCA], []], fum: [[TCA, UREA], []],
    g1p: [[GLY], [GNG]], fru: [[GLI], [GNG, GLY]], gal: [[GLI], [GLY]], man: [[GLI], []],
    r5p: [[PPP], []], ru5p: [[PPP], []], xu5p: [[PPP], []], pg6: [[PPP], []], e4p: [[PPP], []], s7p: [[PPP], []],
    acal: [[FALC], []], etoh: [[FALC], []], asp: [[NMA, UREA], [GNG, TCA]], glu: [[NMA], [UREA, GNG, TCA]],
  };
  function mvCard(c) {
    const m = MOL[c.mol];
    const { card, body } = shell(c, "Riconosci la molecola", "t-rose", "hex");
    body.append(h("h2", { class: "q" }, "In quale di queste vie compare questa molecola?"), molBox(m.id));
    const [yes, maybe] = MOL_PATHS[m.id];
    const answer = yes[Math.floor(Math.random() * yes.length)];
    const pool = PATHS.filter(p => !yes.includes(p) && !maybe.includes(p));
    const opts = shuffle([answer, ...shuffle(pool).slice(0, 4)]);
    body.append(optionList(opts, answer, (ok, btn) => {
      const g = grade(c.id, ok ? 3 : 1, c.extra);
      finish(card, btn, ok, `È ${m.name}.`, "Compare in: " + yes.join(", ") + ".", null, g);
    }));
    return card;
  }
  function molCard(c) {
    const m = MOL[c.mol];
    const { card, body } = shell(c, "Riconosci la molecola", "t-rose", "hex");
    body.append(h("h2", { class: "q" }, "Che molecola è?"), molBox(m.id));
    const detail = `${m.formula} · PubChem CID ${m.cid}`;
    const done = (ok, anchor) => { const g = grade(c.id, ok ? 3 : 1, c.extra); finish(card, anchor, ok, ok ? m.name : `È ${m.name}.`, detail, null, g); };
    // distrattori: prima le molecole dello stesso argomento, poi le altre
    const near = shuffle(D.molecules.filter(x => x.id !== m.id && (C.moleculeTopics[x.id] || []).some(t => c.topics.includes(t))).map(x => x.name));
    const far = shuffle(D.molecules.filter(x => x.id !== m.id && !near.includes(x.name)).map(x => x.name));
    const opts = shuffle([m.name, ...near.concat(far).slice(0, 4)]);
    const showOptions = () => body.append(optionList(opts, m.name, done));
    if (S.mode === "choice" && !isHard()) showOptions();
    else {
      const inp = h("input", { type: "text", id: "ans-" + c.id.replace(/\W/g, "-") + "-" + shown, placeholder: "Scrivi il nome (va bene anche la sigla)", autocomplete: "off", autocapitalize: "off", spellcheck: "false", enterkeyhint: "done", "aria-label": "Nome della molecola" });
      const go = h("button", { class: "btn btn-primary", type: "button" }, "Verifica");
      const form = h("div", { class: "write" }, inp, go);
      const help = h("button", { class: "linkish", type: "button" }, "Non mi viene: mostra 5 opzioni");
      const check = () => {
        if (!inp.value.trim()) { inp.focus(); return; }
        const ok = matchName(inp.value, m); inp.disabled = go.disabled = true; help.remove(); inp.blur();
        form.classList.add(ok ? "right" : "wrong");
        done(ok, form);
      };
      go.addEventListener("click", check);
      inp.addEventListener("keydown", e => { if (e.key === "Enter") check(); });
      help.addEventListener("click", () => { form.remove(); help.remove(); showOptions(); });
      if (isHard()) { body.append(form); help.remove(); } else body.append(form, help);
    }
    return card;
  }

  // Domanda specifica in base a cosa manca nella reazione
  function rxQuestion(r, hid) {
    if (hid.kind === "enz") return "Quale enzima catalizza questa reazione?";
    if (hid.kind === "co") return "Quale coenzima usa questo enzima?";
    const left = hid.side === "left", v = hid.val;
    if (hid.kind === "mol") {
      const sameSide = (left ? r.left : r.right).filter(x => x[0] === "m").length;
      if (left) return sameSide > 1 ? "Quale altro substrato manca?" : "Qual è il substrato di questa reazione?";
      return sameSide > 1 ? "Qual è l'altro prodotto della scissione?" : "Qual è il prodotto di questa reazione?";
    }
    const Q = {
      "ATP": left ? "Quale nucleotide cede il fosfato?" : "Quale nucleotide si forma?",
      "GTP": left ? "Quale nucleotide cede il fosfato?" : "Quale nucleotide si forma?",
      "ADP": left ? "Quale nucleotide accetta il fosfato?" : "Quale nucleotide resta dopo il trasferimento del fosfato?",
      "GDP": left ? "Quale nucleotide accetta il fosfato?" : "Quale nucleotide resta dopo il trasferimento del fosfato?",
      "NAD⁺": left ? "Quale coenzima accetta gli elettroni (si riduce)?" : "In che forma torna il coenzima dopo aver ceduto gli elettroni?",
      "NADH + H⁺": left ? "Quale coenzima cede gli elettroni (si ossida)?" : "In che forma esce il coenzima ridotto?",
      "Pi": left ? "Cosa viene incorporato nel prodotto senza consumare ATP?" : "Cosa viene liberato dall'idrolisi?",
      "H₂O": left ? "Quale molecola serve per l'idrolisi?" : "Quale molecola viene eliminata?",
      "CO₂": "Cosa viene liberato con la decarbossilazione?",
      "HCO₃⁻": "Da dove viene il carbonio aggiunto al piruvato?",
    };
    if (v === "ATP" && left && r.left.some(x => x[1] === "HCO₃⁻")) return "Quale nucleotide viene idrolizzato per attivare il bicarbonato?";
    return Q[v] || "Cosa manca per completare la reazione?";
  }
  const eqText = r => {
    const t = x => x[0] === "m" ? molName(x[1]) : x[1];
    return `${r.left.map(t).join(" + ")} ${r.irreversible ? "→" : "⇌"} ${r.right.map(t).join(" + ")}`;
  };
  function rxCard(c) {
    const r = c.rx;
    const { card, body } = shell(c, "Completa la reazione", "t-peach", "rxn");
    // elementi nascondibili: molecole, cofattori, enzima, coenzima
    const slots = [];
    r.left.forEach((x, i) => slots.push({ side: "left", i, kind: x[0] === "m" ? "mol" : "cof", val: x[1] }));
    r.right.forEach((x, i) => slots.push({ side: "right", i, kind: x[0] === "m" ? "mol" : "cof", val: x[1] }));
    slots.push({ kind: "enz", val: r.enzyme });
    if (r.coenzyme) slots.push({ kind: "co", val: r.coenzyme });
    // in hard mode si nasconde solo una molecola o l'enzima, e la risposta va scritta
    const hidable = isHard() ? slots.filter(s => s.kind === "mol" || s.kind === "enz") : slots;
    const hid = hidable[Math.floor(Math.random() * hidable.length)];
    const question = rxQuestion(r, hid);
    const label = s => s.kind === "mol" ? molName(s.val) : s.val;
    const answer = label(hid);
    const patch = h("span", { class: "patch" }, "?");
    const side = (arr, sideName) => {
      const row = h("div", { class: "rx-side" });
      arr.forEach((x, i) => {
        if (i) row.append(h("span", { class: "rx-plus" }, "+"));
        const isHid = hid.side === sideName && hid.i === i;
        row.append(isHid ? patch : h("span", { class: "rx-item" + (x[0] === "c" ? " cof" : "") }, x[0] === "m" ? molName(x[1]) : x[1]));
      });
      return row;
    };
    const enz = hid.kind === "enz" ? patch : h("span", { class: "enz" }, r.enzyme);
    const co = r.coenzyme ? h("span", { class: "co" }, "coenzima: ", hid.kind === "co" ? patch : r.coenzyme) : null;
    const where = r.where ? h("span", { class: "co" }, "sede: ", r.where) : null;
    body.append(
      h("h2", { class: "q" }, question),
      h("div", { class: "rx" }, side(r.left, "left"),
        h("div", { class: "rx-arrow" }, h("span", { class: "stem" + (r.irreversible ? "" : " rev"), "aria-label": r.irreversible ? "irreversibile" : "reversibile" }), h("div", { class: "rx-enz" }, enz, co, where)),
        side(r.right, "right")));
    let pool;
    if (hid.kind === "mol") pool = D.molecules.map(m => m.name);
    else if (hid.kind === "enz") pool = ALL_ENZYMES;
    else pool = C.cofactorPool;
    const present = slots.filter(s => s !== hid).map(label);
    const opts = shuffle([answer, ...sample(pool, 4, [answer, ...present])]);
    let note = r.note || null;
    if (hid.kind === "enz" && r.enzymeNotInNotes && !note) note = "Il nome dell'enzima non è nelle sbobine.";
    const done = (ok, btn) => {
      const g = grade(c.id, ok ? 3 : 1, c.extra);
      patch.textContent = answer; patch.classList.add("revealed"); if (!ok) patch.classList.add("miss");
      finish(card, btn, ok, `${r.enzyme}: ${eqText(r)}`, ref(subjectOf(r.topic), r.page), note, g);
    };
    if (isHard()) body.append(writeBox(c, hid.kind === "mol" ? "Scrivi il nome della molecola" : "Scrivi il nome dell'enzima",
      v => hid.kind === "mol" ? matchName(v, MOL[hid.val]) : matchText(v, answer), done));
    else body.append(optionList(opts, answer, done));
    return card;
  }

  function nxCard(c) {
    const p = c.path, st = c.step;
    const { card, body } = shell(c, "Cosa succede dopo", "t-sage", "path");
    const askEnzyme = Math.random() < .4;
    const where = st.where ? ` ${st.where}` : "";
    const withTxt = st.with ? ` (insieme al ${MOL[st.with].name.toLowerCase()})` : "";
    const pathName = p.name.charAt(0).toUpperCase() + p.name.slice(1);
    body.append(
      h("h2", { class: "q" }, askEnzyme
        ? `${pathName}: quale enzima agisce ${prep("su", st.from)}${where}?`
        : `${pathName}: cosa si forma ${prep("da", st.from)}${withTxt}${where}?`),
      molBox(st.from));
    const answer = askEnzyme ? st.enzyme : st.to.map(molName).join(" + ");
    let pool;
    if (askEnzyme) pool = ALL_ENZYMES;
    else {
      const inPath = [...new Set(p.steps.flatMap(s => [s.from, ...s.to]))].map(molName);
      pool = [...new Set([...inPath, ...D.molecules.map(m => m.name)])];
      if (st.to.length > 1) pool = ["2 Piruvato", "Glucosio 6-fosfato + Pi", "Fosfoenolpiruvato + Gliceraldeide 3-fosfato", "Diidrossiacetone fosfato + 3-fosfoglicerato", "2 Gliceraldeide 3-fosfato + ATP"];
    }
    const opts = shuffle([answer, ...sample(pool, 4, [answer, molName(st.from)])]);
    body.append(optionList(opts, answer, (ok, btn) => {
      const g = grade(c.id, ok ? 3 : 1, c.extra);
      const full = `${molName(st.from)} → ${st.to.map(molName).join(" + ")} · ${st.enzyme}`;
      const tp = st.topic || p.topic;
      finish(card, btn, ok, full, [ok ? null : `Risposta giusta: ${answer}`, ref(subjectOf(tp), (TOPICS[tp] || {}).pages)].filter(Boolean).join(" · ") || null, st.note || null, g);
    }));
    return card;
  }

  // Domanda verificata (proposta a lezione): opzioni nell'ordine originale (alcune rimandano alle altre: "Tutte e tre", "Nessuno")
  function examCard(c) {
    const x = c.ex;
    const kicker = c.bank ? (x.level === "h" ? "Domanda in stile esame" : x.level === "l" ? "Rifinitura da 30 e lode" : "Domanda")
      : x.unverified ? "Domanda d'esame"
      : h("span", { class: "verified" }, "Verificata", h("span", { class: "vbadge", role: "img", "aria-label": "verificata", html: VERIFIED_SVG }), x.times > 1 ? ` · uscita ${x.times} volte` : "");
    const { card, body } = shell(c, kicker, c.bank ? (x.level === "h" ? "t-peach" : x.level === "l" ? "t-lilac" : "t-rose") : "t-sky", c.bank ? (x.level === "h" ? "flame" : x.level === "l" ? "star" : "hex") : "board");
    const qEl = h("h2", { class: "q ex-q" });
    // evidenzia le negazioni, come si fa a penna sul compito
    x.q.split(/(\bnon\b|\bfalsa\b|\btranne\b)/i).forEach(part => qEl.append(/^(non|falsa|tranne)$/i.test(part) ? h("u", {}, part) : part));
    body.append(qEl);
    const correct = x.opts[x.ans];
    const opts = c.bank && !x.fixed ? shuffle(x.opts) : x.opts;
    const letter = "ABCDE"[opts.indexOf(correct)];
    body.append(optionList(opts, correct, (ok, btn) => {
      const g = grade(c.id, ok ? 3 : 1, c.extra);
      finish(card, btn, ok, ok ? x.why : `Risposta: ${letter}. ${x.why}`, x.page ? ref(x.src || subjectOf(x.topic), x.page) : "Non è nelle sbobine", x.note, g);
    }));
    return card;
  }

  /* ---------------- Feed ---------------- */
  const feed = () => $("#feed");
  function emptyFeed() {
    const f = feed(); f.innerHTML = "";
    const any = Object.values(TOPICS).some(t => t.ready);
    f.append(h("div", { class: "empty" }, h("div", { class: "box" },
      h("div", { class: "tile t-lilac" }, svgIcon("topics")),
      h("div", { class: "row-title" }, "Scegli cosa ripassare"),
      h("div", { class: "lead" }, any ? "Spunta gli argomenti che hai già studiato: le domande usciranno solo da quelli." : "Nessun argomento disponibile."),
      h("button", { class: "btn btn-primary", type: "button", onclick: () => go("topics") }, "Vai agli argomenti"))));
  }
  function doneSlide() {
    const pool = eligible();
    const next = pool.map(c => S.cards[c.id]).filter(Boolean).filter(x => x.type !== "new").map(x => x.due).sort((a, b) => a - b)[0];
    const d = S.days[today()] || { n: 0, ok: 0 };
    const goOn = () => { doneShown = false; moreBtn.disabled = extraBtn.disabled = true; if (appendSlide()) setTimeout(() => feed().scrollBy({ top: feed().clientHeight, behavior: "smooth" }), 50); };
    // domande mai viste ancora disponibili: si può andare avanti con quelle, non solo ripetere le stesse
    const nMore = Math.min(S.newPerDay, pool.filter(isUnseen).length);
    const moreBtn = h("button", { class: "btn btn-primary", type: "button" }, nMore === 1 ? "Un'altra domanda nuova" : `Altre ${nMore} domande nuove`);
    moreBtn.addEventListener("click", () => {
      const t = today(), day = S.days[t] = S.days[t] || { n: 0, ok: 0, new: 0 };
      day.more = Math.max(0, newToday() - S.newPerDay) + nMore; extraMode = false; save(); goOn();
    });
    const extraBtn = h("button", { class: "btn btn-ghost", type: "button" }, "Ripeti quelle già viste");
    extraBtn.addEventListener("click", () => { extraMode = true; extraLeft = EXTRA_ROUND; goOn(); });
    return h("article", { class: "card done-card" }, h("div", { class: "card-body", style: "justify-content:center;align-items:center;text-align:center" },
      h("div", { class: "tile t-sage", style: "width:56px;height:56px;border-radius:18px" }, svgIcon("check")),
      h("h2", { class: "q" }, "Per oggi hai finito"),
      h("p", { class: "lead" }, `${d.n} risposte oggi, ${d.n ? Math.round(d.ok / d.n * 100) : 0}% giuste. ` + (next ? `Prossimo ripasso: tra ${fmtIvl(next - Date.now())}.` : "")),
      h("p", { class: "lead", style: "font-size:13px" }, `Card nuove: ${Math.min(newToday(), newLimit())}/${newLimit()} oggi. Il limite si cambia in Altro.`),
      nMore ? moreBtn : null, extraBtn));
  }
  function appendSlide() {
    const pick = pickNext(); if (!pick) return false;
    if (pick.done) {
      if (doneShown) return false;
      doneShown = true; feed().append(h("section", { class: "slide" }, doneSlide())); return true;
    }
    doneShown = false;
    const c = Object.assign({}, pick.c, { extra: !!pick.extra });
    shown++; recent.push(c.id); while (recent.length > Math.min(CFG.recentWin, Math.max(1, eligible().length - 1))) recent.shift();
    const el = c.kind === "mol" ? molCard(c) : c.kind === "mv" ? mvCard(c) : c.kind === "rx" ? rxCard(c) : c.kind === "ex" ? examCard(c) : nxCard(c);
    feed().append(h("section", { class: "slide" }, el));
    fitCard(el);
    return true;
  }
  function fitCard(card) {
    requestAnimationFrame(() => {
      const b = card.querySelector(".card-body"); if (!b || !b.clientHeight) return;
      if (b.scrollHeight > b.clientHeight + 2) card.classList.add("tight");
    });
  }
  /* ---------------- Modalità di studio ---------------- */
  const MODE_INFO = {
    grad: "Parti dalle domande facili. In ogni argomento il livello successivo si sblocca quando hai imparato il 70% di quello prima.",
    free: "Scegli tu quali livelli includere, tutti già sbloccati.",
    hard: "Solo domande difficili: ragionate, in stile esame, a 5 opzioni. Servono per capire se hai davvero capito l'argomento. Se sbagli, la domanda torna dopo un minuto.",
  };
  function setStudy(v) {
    S.study = v; S.progressive = v === "grad"; save(); renderModebar(); resetFeed();
    if (!$("#view-info").hidden) renderInfo();
    if (!$("#view-topics").hidden) renderTopics();
  }
  function levelChips() {
    const chips = h("div", { class: "chips" });
    LEVELS.forEach(l => {
      const b = h("button", { type: "button", class: "chip lv-chip lvc-" + l, "aria-pressed": String(!!S.levels[l]) }, LEVEL_NAME[l]);
      b.addEventListener("click", () => {
        const next = !S.levels[l];
        if (!next && LEVELS.filter(x => S.levels[x]).length === 1) { toast("Lascia attivo almeno un livello"); return; }
        S.levels[l] = next; b.setAttribute("aria-pressed", String(next)); save(); resetFeed();
      });
      chips.append(b);
    });
    return chips;
  }
  function studyPicker(onPick) {
    const list = h("div", { class: "mode-list", role: "group", "aria-label": "Modalità di studio" });
    ["grad", "free", "hard"].forEach(v => {
      const b = h("button", { type: "button", class: "mode-opt", "aria-pressed": String(S.study === v) },
        h("div", { class: "tile " + ({ grad: "t-sage", free: "t-sky", hard: "t-peach" })[v] }, svgIcon(({ grad: "path", free: "topics", hard: "flame" })[v])),
        h("div", { class: "row-text" }, h("div", { class: "row-title" }, STUDY_NAME[v]), h("div", { class: "row-sub" }, MODE_INFO[v])));
      b.addEventListener("click", () => onPick(v));
      list.append(b);
    });
    return list;
  }
  function openModeSheet(focusLevels) {
    const overlay = h("div", { class: "sheet-wrap", role: "dialog", "aria-modal": "true", "aria-label": "Modalità di studio" });
    const close = () => overlay.remove();
    overlay.addEventListener("click", e => { if (e.target === overlay) close(); });
    const draw = () => {
      const sheet = h("div", { class: "sheet" }, h("div", { class: "sheet-grip", "aria-hidden": "true" }),
        h("div", { class: "row-title", style: "font-size:18px" }, "Come vuoi studiare?"),
        studyPicker(v => { setStudy(v); if (v === "free") draw(); else close(); }));
      if (S.study === "free") sheet.append(h("div", { class: "h2", style: "margin:4px 0 0" }, "Livelli inclusi"), levelChips());
      sheet.append(h("div", { class: "sheet-btns" }, h("button", { class: "btn btn-ghost", type: "button", onclick: close }, "Fatto")));
      overlay.innerHTML = ""; overlay.append(sheet);
    };
    draw(); document.body.append(overlay);
  }
  function renderModebar() {
    const bar = $("#modebar"); if (!bar) return; bar.innerHTML = "";
    const seg = h("div", { class: "seg", role: "group", "aria-label": "Modalità di studio" },
      ...["grad", "free", "hard"].map(v => {
        const b = h("button", { type: "button", class: v === "hard" ? "hard-b" : "", "aria-pressed": String(S.study === v) },
          v === "hard" ? svgIcon("flame") : null, v === "free" && S.study === "free" ? "Libera ▾" : STUDY_NAME[v]);
        b.addEventListener("click", () => { if (v === S.study) openModeSheet(); else { setStudy(v); if (v === "free") openModeSheet(); else toast(STUDY_NAME[v] + (v === "hard" ? ": solo domande toste" : ": livelli a sblocco")); } });
        return b;
      }));
    bar.append(seg);
    // primo avvio: si parte da tutto il programma, ma lo si dice e si offre la scorciatoia per restringere
    if (!S.scopeHint) {
      const ready = allReadyIds();
      const tutto = ready.length && ready.every(id => S.selected.includes(id));
      if (tutto) {
        const hint = h("div", { class: "feed-hint" },
          h("span", {}, "Stai ripassando tutto il programma."),
          h("button", { type: "button", class: "feed-hint-go" }, "Scegli gli argomenti"),
          h("button", { type: "button", class: "feed-hint-x", "aria-label": "Nascondi il suggerimento",
            html: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M7 7l10 10M17 7L7 17"/></svg>' }));
        hint.querySelector(".feed-hint-go").addEventListener("click", () => { S.scopeHint = true; save(); renderModebar(); go("topics"); });
        hint.querySelector(".feed-hint-x").addEventListener("click", () => { S.scopeHint = true; save(); renderModebar(); });
        bar.append(hint);
      }
    }
  }
  function resetFeed() {
    shown = 0; recent = []; extraMode = false; doneShown = false; pendingNew.clear();
    const f = feed(); f.innerHTML = ""; f.scrollTop = 0;
    if (!eligible().length) { emptyFeed(); return; }
    appendSlide(); appendSlide();
  }
  function onFeedScroll() {
    const f = feed(); const slides = f.querySelectorAll(".slide"); if (!slides.length) return;
    const idx = Math.round(f.scrollTop / f.clientHeight);
    if (idx >= slides.length - 2) appendSlide();
  }

  /* ---------------- Argomenti ---------------- */
  // ricerca: senza accenti e maiuscole; resta attiva anche quando la pagina si ridisegna (spunte)
  let topicQuery = "", topicScope = "*", topicIndex = [];
  const normQ = s => String(s).toLowerCase().replace(/α/g, "alfa").replace(/β/g, "beta").replace(/γ/g, "gamma").replace(/ω/g, "omega")
    .normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[-‐–—'’/,.()]+/g, " ");
  function filterTopics() {
    const q = normQ(topicQuery.trim()), words = q.split(/\s+/).filter(Boolean);
    const hit = txt => words.every(w => normQ(txt).includes(w));
    let found = 0;
    topicIndex.forEach(sec => {
      let secHits = 0;
      sec.blocks.forEach(b => {
        if (!words.length) { b.row.hidden = false; b.list.hidden = b.closed(); b.topics.forEach(t => { t.el.hidden = false; }); secHits++; return; }
        const whole = hit(b.name);
        let n = 0;
        b.topics.forEach(t => { const ok = whole || hit(t.name); t.el.hidden = !ok; if (ok) n++; });
        b.row.hidden = !n; b.list.hidden = !n;
        if (n) { secHits++; found += n; }
      });
      sec.title.hidden = sec.box.hidden = !!words.length && !secHits;
    });
    const none = $("#topics-none"); if (none) none.hidden = !words.length || found > 0;
  }
  function renderTopics() {
    const root = $("#topics-inner"); root.innerHTML = ""; topicIndex = [];
    const last = S.lastChecked && TOPICS[S.lastChecked];
    root.append(h("h1", { class: "h1" }, "Argomenti"),
      h("p", { class: "lead" }, "Spunta quello che hai già studiato. Le domande escono solo da qui."));
    const q = h("input", { type: "search", class: "search-in", placeholder: "Cerca un argomento", "aria-label": "Cerca un argomento", autocomplete: "off", enterkeyhint: "search" });
    q.value = topicQuery;
    const clr = h("button", { type: "button", class: "search-x", "aria-label": "Cancella la ricerca", html: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M7 7l10 10M17 7L7 17"/></svg>' });
    clr.hidden = !topicQuery;
    q.addEventListener("input", () => { topicQuery = q.value; clr.hidden = !q.value; filterTopics(); });
    q.addEventListener("keydown", e => { if (e.key === "Enter") q.blur(); if (e.key === "Escape") { q.value = ""; q.dispatchEvent(new Event("input")); } });
    clr.addEventListener("click", () => { q.value = ""; q.dispatchEvent(new Event("input")); q.focus(); });
    root.append(h("div", { class: "search" }, h("span", { class: "search-ic", "aria-hidden": "true", html: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>' }), q, clr));
    // togli tutte le spunte con un solo tocco (con "Annulla" nel toast, per i tocchi involontari)
    const nSel = S.selected.filter(id => TOPICS[id]).length;
    const clearAll = h("button", { type: "button", class: "sel-clear", disabled: nSel ? null : "" }, "Togli tutti");
    clearAll.addEventListener("click", () => {
      const prev = { selected: S.selected.slice(), lastChecked: S.lastChecked };
      S.selected = []; S.lastChecked = null;
      save(); renderTopics(); resetFeed();
      toast("Spunte tolte", { label: "Annulla", fn: () => { S.selected = prev.selected; S.lastChecked = prev.lastChecked; save(); renderTopics(); resetFeed(); } });
    });
    root.append(h("div", { class: "sel-bar" }, h("span", { class: "sel-n" }, nSel ? `${nSel} ${nSel === 1 ? "argomento spuntato" : "argomenti spuntati"}` : "Nessun argomento spuntato"), clearAll));
    // spunta in blocco: tutti gli argomenti, oppure quelli di una sola materia
    const scopeSel = h("select", { class: "scope-sel", "aria-label": "Quali argomenti spuntare" },
      h("option", { value: "*" }, "Tutti gli argomenti"),
      ...C.topics.map(sub => h("option", { value: sub.subject }, "Solo " + sub.subject)));
    scopeSel.value = topicScope;
    const scopeIds = () => C.topics
      .filter(sub => topicScope === "*" || sub.subject === topicScope)
      .flatMap(sub => sub.blocks.flatMap(b => b.topics.filter(t => t.ready).map(t => t.id)));
    const checkAll = h("button", { type: "button", class: "sel-all" }, "Spunta tutti");
    const syncScope = () => {
      const ids = scopeIds();
      checkAll.disabled = !ids.length || ids.every(id => S.selected.includes(id));
    };
    scopeSel.addEventListener("change", () => { topicScope = scopeSel.value; syncScope(); });
    checkAll.addEventListener("click", () => {
      const ids = scopeIds();
      if (!ids.length) return;
      const prev = { selected: S.selected.slice(), lastChecked: S.lastChecked };
      S.selected = ids.slice(); S.lastChecked = ids[ids.length - 1];
      save(); renderTopics(); resetFeed();
      const what = topicScope === "*" ? "Tutti gli argomenti spuntati" : topicScope + ": argomenti spuntati";
      toast(`${what} (${ids.length})`, { label: "Annulla", fn: () => { S.selected = prev.selected; S.lastChecked = prev.lastChecked; save(); renderTopics(); resetFeed(); } });
    });
    syncScope();
    root.append(h("div", { class: "sel-bar scope-bar" }, scopeSel, checkAll));
    const onlyLast = h("input", { type: "checkbox", id: "only-last", role: "switch", "aria-label": "Solo l'ultimo argomento spuntato" });
    onlyLast.checked = !!S.onlyLast;
    onlyLast.addEventListener("change", () => { S.onlyLast = onlyLast.checked; save(); resetFeed(); });
    root.append(h("div", { class: "box" }, h("div", { class: "switch-row" },
      h("div", { class: "tile t-sky" }, svgIcon("pen")),
      h("div", { class: "row-text" }, h("div", { class: "row-title" }, "Solo l'ultimo spuntato"), h("div", { class: "row-sub" }, last ? last.name : "Nessun argomento spuntato")),
      h("label", { class: "switch" }, onlyLast, h("span")))));
    const tiles = ["t-rose", "t-peach", "t-sage", "t-sky", "t-lilac"];
    C.topics.forEach(sub => {
      const title = h("div", { class: "h2" }, sub.subject);
      root.append(title);
      if (!sub.blocks.length) { const ph = h("div", {}); topicIndex.push({ title, box: ph, blocks: [] }); root.append(h("div", { class: "box" }, h("div", { class: "row" }, h("div", { class: "tile t-lilac" }, svgIcon("book")), h("div", { class: "row-text" }, h("div", { class: "row-title" }, "In preparazione"), h("div", { class: "row-sub" }, "Arriva dopo Biochimica II"))))); return; }
      const box = h("div", { class: "box" });
      const sec = { title, box, blocks: [] }; topicIndex.push(sec);
      sub.blocks.forEach((b, bi) => {
        const readyN = b.topics.filter(t => t.ready).length;
        const selN = b.topics.filter(t => S.selected.includes(t.id)).length;
        const head = h("button", { class: "block-head", type: "button", "aria-expanded": readyN ? "true" : "false" },
          h("div", { class: "tile " + tiles[bi % tiles.length] }, h("span", { style: "font-weight:800;font-size:15px" }, String(bi + 1))),
          h("div", { class: "row-text" }, h("div", { class: "row-title" }, b.name),
            h("div", { class: "row-sub" }, `${pg(b.pages)} · ${readyN ? `${selN}/${readyN} spuntati` : "domande in arrivo"}`),
            readyN ? (p => h("div", { class: "bar two blk", title: `${p.seen}/${p.tot} card viste` },
              h("i", { style: `width:${p.tot ? Math.round(p.mature / p.tot * 100) : 0}%` }),
              h("i", { class: "young", style: `width:${p.tot ? Math.round(p.young / p.tot * 100) : 0}%` })))(progressOf(b.topics.filter(t => t.ready).map(t => t.id))) : null));
        const chev = h("button", { class: "chev-b", type: "button", "aria-label": "Mostra o nascondi gli argomenti", "aria-expanded": readyN ? "true" : "false" }, h("span", { class: "chev", html: ICON.chev }));
        const list = h("div", { class: "topics" }); list.hidden = !readyN;
        let closed = !readyN;
        const toggle = () => { list.hidden = !list.hidden; if (!topicQuery.trim()) closed = list.hidden; [head, chev].forEach(x => x.setAttribute("aria-expanded", String(!list.hidden))); };
        head.addEventListener("click", toggle); chev.addEventListener("click", toggle);
        // spunta unica sul titolo del macroargomento: seleziona o toglie tutti i suoi argomenti pronti
        const ready = b.topics.filter(t => t.ready).map(t => t.id);
        const all = readyN && selN === readyN, some = selN > 0 && !all;
        const allB = readyN ? h("button", { class: "check all-check" + (all ? " on" : some ? " some" : ""), type: "button", role: "checkbox",
          "aria-checked": all ? "true" : some ? "mixed" : "false", "aria-label": (all ? "Togli tutto: " : "Spunta tutto: ") + b.name,
          html: all ? ICON.check : some ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M7 12h10"/></svg>' : ICON.check }) : null;
        if (allB) allB.addEventListener("click", () => {
          S.selected = S.selected.filter(x => !ready.includes(x));
          if (!all) { S.selected.push(...ready); S.lastChecked = ready[ready.length - 1]; }
          else if (ready.includes(S.lastChecked)) S.lastChecked = S.selected[S.selected.length - 1] || null;
          save(); renderTopics(); resetFeed();
        });
        const headRow = h("div", { class: "row block-row" }, head, allB, chev);
        const ent = { name: b.name, row: headRow, list, closed: () => closed, topics: [] }; sec.blocks.push(ent);
        b.topics.forEach(t => {
          const id = "tp-" + t.id;
          if (!t.ready) { const el = h("div", { class: "topic soon" }, h("span", { class: "check" }), h("span", { class: "tname" }, t.name), h("span", { class: "tmeta" }, "presto")); ent.topics.push({ name: t.name, el }); list.append(el); return; }
          const cb = h("input", { type: "checkbox", id });
          cb.checked = S.selected.includes(t.id);
          cb.addEventListener("change", () => {
            S.selected = S.selected.filter(x => x !== t.id);
            if (cb.checked) { S.selected.push(t.id); S.lastChecked = t.id; }
            else if (S.lastChecked === t.id) S.lastChecked = S.selected[S.selected.length - 1] || null;
            save(); renderTopics(); resetFeed();
          });
          const isNew = t.added && (Date.now() - new Date(t.added).getTime()) < 14 * DAY;
          const el = h("label", { class: "topic", for: id }, cb, h("span", { class: "check", html: ICON.check }),
            h("span", { class: "tname" }, t.name), isNew ? h("span", { class: "badge new" }, "nuovo") : null, h("span", { class: "tmeta" }, topicMeta(t.id)));
          ent.topics.push({ name: t.name, el }); list.append(el);
        });
        box.append(headRow, list);
      });
      root.append(box);
    });
    root.append(h("div", { class: "box", id: "topics-none", hidden: "" }, h("div", { class: "row" }, h("div", { class: "row-text" },
      h("div", { class: "row-title" }, "Nessun argomento trovato"), h("div", { class: "row-sub" }, "Prova con un'altra parola, per esempio un enzima o una via metabolica.")))));
    filterTopics();
  }

  /* ---------------- Avanzamento (statistiche e pagina Argomenti) ---------------- */
  const dayKey = t => { const d = new Date(t); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
  // card viste / in studio / mature su un insieme di argomenti (una card in più argomenti conta una volta)
  function progressOf(topicIds) {
    const ids = new Set(topicIds), cs = CARDS.filter(c => c.topics.some(t => ids.has(t)));
    let mature = 0, young = 0;
    cs.forEach(c => { const s = S.cards[c.id]; if (!s || s.type === "new") return; if (s.type === "review" && s.ivl >= CFG.mature) mature++; else young++; });
    return { tot: cs.length, mature, young, seen: mature + young };
  }
  function ring(pct, size, stroke, label) {
    const r = (size - stroke) / 2, cf = 2 * Math.PI * r, p = Math.max(0, Math.min(1, pct));
    return h("div", { class: "ring", style: `width:${size}px;height:${size}px`, html:
      `<svg viewBox="0 0 ${size} ${size}"><circle cx="${size / 2}" cy="${size / 2}" r="${r}" fill="none" stroke="var(--surface-2)" stroke-width="${stroke}"/>` +
      (p > 0 ? `<circle cx="${size / 2}" cy="${size / 2}" r="${r}" fill="none" stroke="var(--accent)" stroke-width="${stroke}" stroke-linecap="round" stroke-dasharray="${(cf * p).toFixed(1)} ${cf.toFixed(1)}" transform="rotate(-90 ${size / 2} ${size / 2})"/>` : "") + `</svg>` +
      `<span class="ring-l">${label}</span>` });
  }
  function heatmap() {
    const weeks = 15, t0 = dayStart(Date.now()), dow = (new Date(t0).getDay() + 6) % 7; // lunedì = 0
    const start = t0 - (dow + (weeks - 1) * 7) * DAY;
    const grid = h("div", { class: "heat", role: "img", "aria-label": "Giorni di studio delle ultime 15 settimane" });
    let active = 0, total = 0;
    for (let w = 0; w < weeks; w++) for (let d = 0; d < 7; d++) {
      const t = start + (w * 7 + d) * DAY, x = S.days[dayKey(t)], n = x ? x.n : 0;
      if (t > t0) { grid.append(h("i", { class: "fut" })); continue; }
      if (n) { active++; total += n; }
      grid.append(h("i", { class: "l" + (n === 0 ? 0 : n < 10 ? 1 : n < 30 ? 2 : n < 60 ? 3 : 4) + (t === t0 ? " today" : ""), title: `${dayKey(t)}: ${n} risposte` }));
    }
    return { grid, active, total };
  }

  /* ---------------- Statistiche ---------------- */
  const statsOpen = new Set(); // macroargomenti aperti nelle statistiche (solo per questa sessione)
  const LEVEL_SHORT = { m: "Interm." };
  function renderStats() {
    const root = $("#stats-inner"); root.innerHTML = "";
    const pool = eligible(), now = Date.now(), eod = dayStart(now) + DAY;
    const st = Object.values(S.cards);
    const tot = st.reduce((a, s) => a + s.seen, 0), ok = st.reduce((a, s) => a + s.right, 0);
    const dueToday = pool.filter(c => S.cards[c.id] && S.cards[c.id].type !== "new" && S.cards[c.id].due < eod).length;
    const dayKeys = new Set(Object.keys(S.days));
    let streak = 0;
    for (let t = dayStart(now); ; t -= DAY) {
      const d = new Date(t), k = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
      if (dayKeys.has(k)) streak++; else if (t !== dayStart(now)) break;
      if (streak > 999) break;
    }
    const nd = (S.days[today()] || {}).new || 0;
    root.append(h("h1", { class: "h1" }, "Statistiche"), h("p", { class: "lead" }, "Salvate solo su questo telefono."),
      h("div", { class: "stats-grid" },
        h("div", { class: "stat" }, h("div", { class: "num" }, String(dueToday)), h("div", { class: "lbl" }, "da ripassare oggi")),
        h("div", { class: "stat" }, h("div", { class: "num" }, `${Math.min(nd, newLimit())}/${newLimit()}`), h("div", { class: "lbl" }, "nuove oggi")),
        h("div", { class: "stat" }, h("div", { class: "num" }, String(streak)), h("div", { class: "lbl" }, streak === 1 ? "giorno di fila" : "giorni di fila")),
        h("div", { class: "stat" }, h("div", { class: "num" }, String(tot)), h("div", { class: "lbl" }, "risposte in tutto")),
        h("div", { class: "stat" }, h("div", { class: "num" }, tot ? Math.round(ok / tot * 100) + "%" : "–"), h("div", { class: "lbl" }, "corrette")),
        h("div", { class: "stat" }, h("div", { class: "num" }, String(st.filter(s => s.leech).length)), h("div", { class: "lbl" }, "ostiche"))));
    // quanto programma hai coperto (sugli argomenti pronti)
    const readyIds = Object.values(TOPICS).filter(t => t.ready).map(t => t.id), all = progressOf(readyIds);
    const sel = progressOf(S.selected);
    root.append(h("div", { class: "box cover" },
      ring(all.tot ? all.seen / all.tot : 0, 72, 8, `${all.tot ? Math.round(all.seen / all.tot * 100) : 0}%`),
      h("div", { class: "row-text" }, h("div", { class: "row-title" }, "Programma coperto"),
        h("div", { class: "row-sub" }, `${all.seen} card viste su ${all.tot} · ${all.mature} mature`),
        S.selected.length ? h("div", { class: "row-sub" }, `Negli argomenti spuntati: ${sel.tot ? Math.round(sel.seen / sel.tot * 100) : 0}%`) : null)));
    // calendario dei giorni di studio
    const hm = heatmap();
    root.append(h("div", { class: "h2" }, "Giorni di studio"), h("div", { class: "box heat-box" },
      h("div", { class: "heat-wrap" }, h("div", { class: "heat-days", "aria-hidden": "true" }, ...["L", "", "M", "", "V", "", "D"].map(x => h("span", {}, x))), hm.grid),
      h("div", { class: "heat-foot" }, h("span", {}, `${hm.active} giorni attivi · ${hm.total} risposte`),
        h("span", { class: "heat-leg", "aria-hidden": "true" }, "meno", ...[0, 1, 2, 3, 4].map(l => h("i", { class: "l" + l })), "più"))));
    // per argomento: macroargomenti chiusi (una riga con % e barra), si aprono al tocco; righe argomento compatte
    root.append(h("div", { class: "h2" }, "Per argomento"));
    const pc = (n, d) => d ? Math.round(n / d * 100) : 0;
    const twoBar = (m, y, n) => h("div", { class: "bar two", "aria-hidden": "true" }, h("i", { style: `width:${pc(m, n)}%` }), h("i", { class: "young", style: `width:${pc(y, n)}%` }));
    const tbox = h("div", { class: "box" });
    C.topics.forEach(sub => sub.blocks.forEach(b => {
      const ready = b.topics.filter(t => t.ready); if (!ready.length) return;
      const p = progressOf(ready.map(t => t.id));
      const open = statsOpen.has(b.name);
      const list = h("div", { class: "st-list" }); list.hidden = !open;
      const head = h("button", { type: "button", class: "block-head st-head", "aria-expanded": String(open) },
        h("div", { class: "row-text" },
          h("div", { class: "st-top" }, h("span", { class: "row-title" }, b.name), h("span", { class: "st-pct", title: `${p.seen}/${p.tot} card viste · ${p.mature} mature` }, pc(p.seen, p.tot) + "%")),
          twoBar(p.mature, p.young, p.tot)),
        h("span", { class: "chev", html: ICON.chev }));
      head.addEventListener("click", () => {
        list.hidden = !list.hidden; head.setAttribute("aria-expanded", String(!list.hidden));
        list.hidden ? statsOpen.delete(b.name) : statsOpen.add(b.name);
      });
      ready.forEach(t => {
        const cs = CARDS.filter(c => c.topics.includes(t.id));
        const s_ = c => S.cards[c.id];
        const mature = cs.filter(c => s_(c) && s_(c).type === "review" && s_(c).ivl >= CFG.mature).length;
        const young = cs.filter(c => s_(c) && s_(c).type !== "new" && !(s_(c).type === "review" && s_(c).ivl >= CFG.mature)).length;
        const ls = topicLevelState(t.id);
        const lv = LEVELS.filter(l => ls.by[l].n).map(l => `${LEVEL_SHORT[l] || LEVEL_NAME[l]} ${ls.by[l].ok}/${ls.by[l].n}`);
        const hs = S.hardStats[t.id];
        if (hs && hs.n) lv.push(`Diff. ${pc(hs.ok, hs.n)}%`);
        list.append(h("div", { class: "st-row" },
          h("div", { class: "st-top" }, h("span", { class: "st-name" }, t.name), h("span", { class: "st-pct" }, pc(mature + young, cs.length) + "%")),
          twoBar(mature, young, cs.length),
          h("div", { class: "st-lv" }, lv.join(" · "))));
      });
      tbox.append(h("div", { class: "st-block" }, head, list));
    }));
    root.append(tbox);
    const weak = Object.entries(S.cards).filter(([id, s]) => CARD[id] && (s.lapses > 0 || s.wrong > 0))
      .sort((a, b) => (b[1].lapses - a[1].lapses) || (a[1].ease - b[1].ease) || (b[1].wrong - a[1].wrong)).slice(0, 6);
    if (weak.length) {
      root.append(h("div", { class: "h2" }, "Da rinforzare"));
      const wb = h("div", { class: "box" });
      weak.forEach(([id, s]) => {
        const c = CARD[id];
        const name = c.kind === "mol" ? MOL[c.mol].name : c.kind === "mv" ? MOL[c.mol].name + " · argomento" : c.kind === "rx" ? c.rx.enzyme : c.kind === "ex" ? (c.ex.q.length > 70 ? c.ex.q.slice(0, 68) + "…" : c.ex.q) : `${MOL[c.step.from].name} → ${c.step.to.map(molName).join(" + ")}`;
        wb.append(h("div", { class: "row" }, h("div", { class: "tile " + ({ mol: "t-rose", rx: "t-peach", ex: "t-sky" }[c.kind] || "t-sage") }, svgIcon({ mol: "hex", rx: "rxn", ex: "board" }[c.kind] || "path")),
          h("div", { class: "row-text" }, h("div", { class: "row-title" }, name),
            h("div", { class: "row-sub" }, `${s.wrong} errori · facilità ${Math.round(s.ease * 100)}%` + (s.leech ? " · ostica" : "")))));
      });
      root.append(wb);
    }
    root.append(h("p", { class: "lead", style: "font-size:13px" }, `Le card "mature" sono quelle con intervallo di almeno ${CFG.mature} giorni. Una card diventa "ostica" dopo ${CFG.leech} errori su card già imparate.`));
  }


  /* ---------------- Info e impostazioni ---------------- */
  function platform() {
    const ua = navigator.userAgent;
    const ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    return ios ? "ios" : /Android/.test(ua) ? "android" : "other";
  }
  const standalone = () => matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
  function installSteps(pf) {
    const steps = h("div", { class: "box steps" });
    const S_ = (...k) => steps.append(h("div", { class: "step" }, h("div", {}, ...k)));
    if (pf === "ios") {
      S_("Apri questa pagina in ", h("b", {}, "Safari"), ".");
      S_("Tocca ", h("b", {}, "Condividi "), h("span", { class: "inline-ico", html: ICON.share }), " in basso (su iPad è in alto).");
      S_("Scorri e scegli ", h("b", {}, "Aggiungi alla schermata Home"), ", poi ", h("b", {}, "Aggiungi"), ".");
      S_("Apri l'app dall'icona: parte a schermo intero e funziona anche offline.");
    } else if (pf === "android") {
      S_("Apri questa pagina in ", h("b", {}, "Chrome"), ".");
      S_("Tocca il menu ", h("span", { class: "inline-ico", html: ICON.dots }), " in alto a destra.");
      S_("Scegli ", h("b", {}, "Installa app"), " oppure ", h("b", {}, "Aggiungi a schermata Home"), ".");
      S_("Apri l'app dall'icona: parte a schermo intero e funziona anche offline.");
    } else {
      S_("Apri questo link dal telefono.");
      S_("Su iPhone usa Safari → Condividi → Aggiungi alla schermata Home. Su Android usa Chrome → menu ⋮ → Installa app.");
    }
    return steps;
  }
  let deferredPrompt = null;
  window.addEventListener("beforeinstallprompt", e => { e.preventDefault(); deferredPrompt = e; });
  function renderInfo() {
    const root = $("#info-inner"); root.innerHTML = "";
    root.append(h("h1", { class: "h1" }, "Impostazioni"));
    const modeSeg = h("div", { class: "seg", role: "group", "aria-label": "Modalità risposta" },
      ...[["write", "Scrivo il nome"], ["choice", "Scelta multipla"]].map(([v, l]) => {
        const b = h("button", { type: "button", "aria-pressed": String(S.mode === v) }, l);
        b.addEventListener("click", () => { S.mode = v; save(); renderInfo(); });
        return b;
      }));
    const themeSeg = h("div", { class: "seg", role: "group", "aria-label": "Tema" },
      ...[["system", "Sistema"], ["light", "Chiaro"], ["dark", "Scuro"]].map(([v, l]) => {
        const b = h("button", { type: "button", "aria-pressed": String(S.theme === v) }, l);
        b.addEventListener("click", () => { S.theme = v; save(); applyTheme(); renderInfo(); });
        return b;
      }));
    const newSeg = h("div", { class: "seg", role: "group", "aria-label": "Card nuove al giorno" },
      ...[10, 20, 30, 50].map(v => {
        const b = h("button", { type: "button", "aria-pressed": String(S.newPerDay === v) }, String(v));
        b.addEventListener("click", () => { S.newPerDay = v; save(); renderInfo(); resetFeed(); });
        return b;
      }));
    root.append(h("div", { class: "box" },
      h("div", { class: "row" }, h("div", { class: "tile t-rose" }, svgIcon("hex")), h("div", { class: "row-text" }, h("div", { class: "row-title" }, "Riconosci la molecola"), h("div", { class: "row-sub" }, "Come vuoi rispondere"))),
      h("div", { style: "padding:0 12px 12px" }, modeSeg),
      h("div", { class: "row" }, h("div", { class: "tile t-lilac" }, svgIcon("moon")), h("div", { class: "row-text" }, h("div", { class: "row-title" }, "Tema"))),
      h("div", { style: "padding:0 12px 12px" }, themeSeg),
      h("div", { class: "row" }, h("div", { class: "tile t-peach" }, svgIcon("feed")), h("div", { class: "row-text" }, h("div", { class: "row-title" }, "Card nuove al giorno"), h("div", { class: "row-sub" }, "I ripassi in scadenza vengono sempre prima"))),
      h("div", { style: "padding:0 12px 12px" }, newSeg)));

    root.append(h("div", { class: "h2" }, "Modalità di studio"));
    const lvBox = h("div", { class: "box", style: "padding:12px" }, studyPicker(v => setStudy(v)));
    if (S.study === "free") lvBox.append(h("div", { class: "row-sub", style: "margin:12px 0 8px" }, "Livelli inclusi nel ripasso:"), levelChips());
    root.append(lvBox);

    root.append(h("div", { class: "h2" }, "Installa sul telefono"));
    if (standalone()) root.append(h("div", { class: "box" }, h("div", { class: "row" }, h("div", { class: "tile t-sage" }, svgIcon("check")), h("div", { class: "row-text" }, h("div", { class: "row-title" }, "App già installata")))));
    else {
      if (deferredPrompt) root.append(h("button", { class: "btn btn-primary", type: "button", onclick: async () => { deferredPrompt.prompt(); deferredPrompt = null; } }, "Installa l'app"));
      root.append(installSteps(platform()));
    }

    root.append(h("div", { class: "h2" }, "Da dove vengono le domande"));
    root.append(h("div", { class: "box" }, h("div", { class: "row" }, h("div", { class: "tile t-peach" }, svgIcon("book")), h("div", { class: "row-text" },
      h("div", { class: "row-title" }, "Sbobine del corso"),
      h("div", { class: "row-sub" }, "Sbobine di Biochimica II e domande d'esame proposte a lezione. Strutture da PubChem, zuccheri in Haworth, gruppi ionizzati a pH fisiologico. Dove la sbobina sbaglia, la card lo segnala con ⚠.")))));
    root.append(h("div", { class: "h2" }, "Privacy"));
    root.append(h("div", { class: "box" }, h("div", { class: "row" }, h("div", { class: "tile t-sage" }, svgIcon("check")), h("div", { class: "row-text" },
      h("div", { class: "row-title" }, "Niente account, niente dati personali"),
      h("div", { class: "row-sub" }, `I progressi restano su questo telefono. Quando la apri e quando la chiudi, l'app invia solo un codice casuale (${S.device}), la versione, il sistema, il tempo di studio e quante risposte hai dato per argomento e per tipo di domanda, per capire come viene usata. Niente nomi. Le segnalazioni contengono la domanda e la tua nota.`)))));

    const reps = loadReports(), pending = reps.filter(x => !x.sent);
    root.append(h("div", { class: "h2" }, "Segnalazioni"));
    const repBox = h("div", { class: "box" }, h("div", { class: "row" }, h("div", { class: "tile t-rose" }, svgIcon("flag")),
      h("div", { class: "row-text" }, h("div", { class: "row-title" }, reps.length ? `${reps.length} ${reps.length === 1 ? "segnalazione" : "segnalazioni"} da questo telefono` : "Nessuna segnalazione"),
        h("div", { class: "row-sub" }, pending.length ? (REPORT_URL ? `${pending.length} in attesa di connessione` : `${pending.length} salvate qui: copiale e mandale a chi cura l'app`) : "Usa «Segnala errore» sotto ogni card"))));
    if (pending.length && !REPORT_URL) {
      const copy = h("button", { class: "btn btn-ghost", type: "button", style: "margin:0 12px 12px" }, "Copia segnalazioni");
      copy.addEventListener("click", async () => {
        const txt = JSON.stringify(pending, null, 1);
        try { await navigator.clipboard.writeText(txt); toast("Copiate negli appunti"); }
        catch (e) { const ta = h("textarea", { class: "copy-area", readonly: true, id: "copy-reports" }); ta.value = txt; repBox.append(ta); ta.select(); toast("Seleziona il testo e copialo"); }
      });
      repBox.append(copy);
    }
    root.append(repBox);
    root.append(h("div", { class: "h2" }, "Dati"));
    root.append(backupBox());
    const resetBox = h("div", { class: "box" });
    const askReset = () => {
      resetBox.innerHTML = "";
      resetBox.append(h("div", { class: "confirm" }, h("div", { class: "row-title" }, "Cancellare tutti i progressi?"), h("div", { class: "row-sub" }, "Argomenti spuntati, errori e statistiche di questo telefono. Non si può annullare."),
        h("div", { class: "btns" }, h("button", { class: "btn btn-danger", type: "button", onclick: () => { const keep = { welcomed: true, theme: S.theme, study: "grad" }; S = Object.assign(blank(), keep); save(); applyTheme(); renderAll(); toast("Progressi cancellati"); } }, "Cancella tutto"),
          h("button", { class: "btn btn-ghost", type: "button", onclick: renderInfo }, "Annulla"))));
    };
    resetBox.append(h("button", { class: "row", type: "button", style: "width:100%;background:none;border:0;text-align:left;cursor:pointer", onclick: askReset },
      h("div", { class: "tile t-rose" }, svgIcon("flag")), h("div", { class: "row-text" }, h("div", { class: "row-title" }, "Azzera i progressi"), h("div", { class: "row-sub" }, "Tutto è salvato solo su questo telefono"))));
    root.append(resetBox,
      h("div", { class: "box credit" }, h("div", { class: "mono", "aria-hidden": "true" }, "GP"),
        h("div", { class: "row-text" }, h("div", { class: "role" }, "Creata da"), h("div", { class: "who" }, "Gabriele Polonio"),
          h("div", { class: "row-sub" }, `Corso di Laurea in Medicina e Chirurgia · Sapienza Università di Roma, Polo Pontino · 2026 · versione ${C.version}`))));
  }

  /* ---------------- Backup dei progressi ---------------- */
  const BACKUP_FIELDS = ["selected", "lastChecked", "onlyLast", "mode", "theme", "newPerDay", "levels", "progressive", "study", "hardStats", "cards", "days"];
  function backupBox() {
    const box = h("div", { class: "box" });
    const status = h("div", { class: "row-sub", style: "padding:0 12px 12px" }); status.hidden = true;
    const say = t => { status.textContent = t; status.hidden = false; };
    const exp = h("button", { class: "row", type: "button", style: "width:100%;background:none;border:0;text-align:left;cursor:pointer" },
      h("div", { class: "tile t-sky" }, svgIcon("share")), h("div", { class: "row-text" }, h("div", { class: "row-title" }, "Esporta i progressi"), h("div", { class: "row-sub" }, "Salva un file da riaprire su un altro telefono")));
    exp.addEventListener("click", async () => {
      const data = {}; BACKUP_FIELDS.forEach(k => data[k] = S[k]);
      const txt = JSON.stringify({ app: "biochiquiz", v: 1, date: new Date().toISOString(), data });
      const name = `biochiquiz-progressi-${today()}.json`;
      const file = typeof File === "function" ? new File([txt], name, { type: "application/json" }) : null;
      try {
        if (file && navigator.canShare && navigator.canShare({ files: [file] })) { await navigator.share({ files: [file], title: "Progressi Biochiquiz" }); say("File pronto: salvalo in File o mandalo all'altro telefono."); return; }
      } catch (e) { if (e && e.name === "AbortError") return; }
      if (isHosted()) {
        const a = h("a", { href: URL.createObjectURL(new Blob([txt], { type: "application/json" })), download: name }); document.body.append(a); a.click(); a.remove();
        say("File scaricato: " + name);
      } else say("Il file si può salvare solo dall'app installata.");
    });
    const inp = h("input", { type: "file", accept: ".json,application/json", id: "import-file", class: "visually-hidden" });
    const imp = h("label", { class: "row", for: "import-file", style: "cursor:pointer;border-top:1px solid var(--line)" },
      h("div", { class: "tile t-lilac" }, svgIcon("feed")), h("div", { class: "row-text" }, h("div", { class: "row-title" }, "Importa i progressi"), h("div", { class: "row-sub" }, "Apri un file esportato: sostituisce i progressi di questo telefono")));
    inp.addEventListener("change", async () => {
      const f = inp.files && inp.files[0]; inp.value = ""; if (!f) return;
      try {
        const j = JSON.parse(await f.text());
        if (j.app !== "biochiquiz" || !j.data || typeof j.data.cards !== "object") throw new Error("formato");
        BACKUP_FIELDS.forEach(k => { if (k in j.data) S[k] = j.data[k]; });
        save(); applyTheme(); renderTopics(); resetFeed();
        toast(`Progressi importati: ${Object.keys(S.cards).length} card`); renderInfo();
      } catch (e) { say("Questo file non è un backup di Biochiquiz. Scegli il file che hai esportato."); }
    });
    box.append(exp, inp, imp, status);
    return box;
  }

  /* Avviso a comparsa: chi tocca "Inizia" senza aver installato l'app vede perché conviene farlo */
  function installNudge(pf, onSkip, welcomeInner) {
    const wrap = h("div", { class: "nudge-wrap", role: "dialog", "aria-modal": "true", "aria-label": "Installa l'app" });
    const close = () => wrap.remove();
    const perk = (ico, title, sub) => h("div", { class: "perk" }, h("div", { class: "perk-ico", html: ico }), h("div", {}, h("div", { class: "perk-t" }, title), h("div", { class: "perk-s" }, sub)));
    const P = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">';
    const box = h("div", { class: "nudge" },
      h("div", { class: "nudge-logo", html: LOGO_SVG }),
      h("div", { class: "nudge-title" }, welcomeInner ? "Prima di iniziare: installala" : "Ci sei tornato: installala"),
      h("p", { class: "nudge-lead" }, "Ci vogliono 10 secondi e studi meglio:"),
      perk(P + '<path d="M3 7l9 6 9-6"/><path d="M2 2l20 20"/><path d="M8.5 5H19a2 2 0 012 2v9"/><path d="M17 19H5a2 2 0 01-2-2V7"/></svg>', "Funziona anche senza rete", "In aula, in treno, in biblioteca col Wi-Fi che non va."),
      perk(P + '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/></svg>', "Si apre dall'icona, come un'app", "A schermo intero, senza barre del browser: un tocco e ripassi."),
      perk(P + '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>', "I tuoi progressi più al sicuro",
        pf === "ios" ? "Da Safari, se non apri il sito per qualche giorno, iPhone può cancellare i dati salvati. Dall'app installata no."
          : "I ripassi restano legati all'app e non li perdi pulendo le schede o la cronologia del browser."),
      h("div", { class: "nudge-btns" },
        h("button", { class: "btn btn-primary", type: "button", onclick: async () => {
          if (deferredPrompt) { close(); deferredPrompt.prompt(); deferredPrompt = null; return; }
          const st = welcomeInner && welcomeInner.querySelector(".steps");
          if (st) { close(); st.scrollIntoView({ behavior: "smooth", block: "center" }); st.classList.remove("flash"); void st.offsetWidth; st.classList.add("flash"); return; }
          // nessun benvenuto sotto: le istruzioni le mostra il riquadro stesso, che quindi NON va chiuso prima
          showSteps();
        } }, deferredPrompt ? "Installa ora" : "Ok, ti seguo: come si fa?"),
        h("button", { class: "nudge-skip", type: "button", onclick: () => { close(); onSkip(); } }, "Continua dal browser")));
    const showSteps = () => {
      const b2 = h("div", { class: "nudge" },
        h("div", { class: "nudge-logo", html: LOGO_SVG }),
        h("div", { class: "nudge-title" }, pf === "ios" ? "Installala su iPhone" : pf === "android" ? "Installala su Android" : "Installala sul telefono"),
        installSteps(pf),
        h("div", { class: "nudge-btns" }, h("button", { class: "btn btn-ghost", type: "button", onclick: () => { close(); onSkip(); } }, "Fatto")));
      wrap.innerHTML = ""; wrap.append(b2);
      b2.querySelector(".btn").focus({ preventScroll: true });
    };
    wrap.addEventListener("click", e => { if (e.target === wrap) close(); });
    wrap.append(box); document.body.append(wrap);
    box.querySelector(".btn").focus({ preventScroll: true });
  }

  /* ---------------- Guida al primo utilizzo (3 schermate) ---------------- */
  function showTour(done) {
    const P = '<svg viewBox="0 0 120 120" fill="none" stroke-linecap="round" stroke-linejoin="round">';
    const pages = [
      { t: "Una domanda per schermata", s: "Rispondi, leggi la spiegazione sotto le opzioni e scorri verso l'alto per la domanda dopo.",
        art: P + '<rect x="30" y="8" width="60" height="104" rx="14" stroke="currentColor" stroke-width="4"/><rect x="40" y="22" width="40" height="7" rx="3.5" fill="var(--ink)" opacity=".8"/>' +
          '<rect x="40" y="38" width="40" height="10" rx="5" fill="var(--surface-2)"/><rect x="40" y="52" width="40" height="10" rx="5" fill="var(--good-soft)" stroke="var(--good)" stroke-width="2"/><rect x="40" y="66" width="40" height="10" rx="5" fill="var(--surface-2)"/>' +
          '<path class="t-swipe" d="M60 104V84M52 92l8-8 8 8" stroke="var(--accent-2)" stroke-width="5"/></svg>' },
      { t: "Le sbagliate tornano presto", s: "Se sbagli, la card ricompare dopo pochi minuti. Quelle che sai tornano sempre più di rado, così ripassi solo dove serve.",
        art: P + '<path d="M86 42a32 32 0 10 6 30" stroke="currentColor" stroke-width="6"/><path d="M96 28v18H78" stroke="currentColor" stroke-width="6"/>' +
          '<circle cx="60" cy="60" r="13" fill="var(--bad-soft)" stroke="var(--bad)" stroke-width="3"/><path d="M55 55l10 10M65 55L55 65" stroke="var(--bad)" stroke-width="3.5"/></svg>' },
      { t: "Spunta cosa hai studiato", s: "Le domande escono solo dagli argomenti spuntati. Con la spunta sul titolo prendi un macroargomento intero.",
        art: P + '<rect x="18" y="20" width="84" height="80" rx="16" stroke="currentColor" stroke-width="4"/>' +
          [36, 56, 76].map((y, i) => `<rect x="30" y="${y - 7}" width="14" height="14" rx="4" fill="${i < 2 ? "var(--accent)" : "none"}" stroke="var(--accent)" stroke-width="2.5"/>` +
            (i < 2 ? `<path d="M33.5 ${y}l3 3 5-6" stroke="#fff" stroke-width="2.5"/>` : "") + `<rect x="52" y="${y - 4}" width="${i === 1 ? 30 : 40}" height="8" rx="4" fill="var(--surface-2)"/>`).join("") + '</svg>' },
    ];
    let i = 0;
    const wrap = h("div", { class: "tour", role: "dialog", "aria-modal": "true", "aria-label": "Come funziona" });
    const finish = () => { S.tour = true; save(); wrap.classList.add("out"); setTimeout(() => wrap.remove(), 200); done(); };
    const draw = () => {
      const p = pages[i];
      wrap.innerHTML = "";
      wrap.append(h("div", { class: "tour-inner" },
        h("button", { class: "tour-skip", type: "button", onclick: finish }, "Salta"),
        h("div", { class: "tour-art", html: p.art }),
        h("div", { class: "tour-text" }, h("div", { class: "tour-step" }, `${i + 1} di ${pages.length}`), h("h2", { class: "h1 tour-t" }, p.t), h("p", { class: "lead" }, p.s)),
        h("div", { class: "tour-dots", "aria-hidden": "true" }, ...pages.map((_, k) => h("i", { class: k === i ? "on" : "" }))),
        h("button", { class: "btn btn-primary", type: "button", onclick: () => { if (i < pages.length - 1) { i++; draw(); } else finish(); } }, i < pages.length - 1 ? "Avanti" : "Ho capito, iniziamo")));
    };
    draw(); document.body.append(wrap);
  }

  // Tour e invito a installare non stanno più sulla strada della prima domanda:
  // compaiono a una riapertura successiva, quando l'app è già stata provata.
  function onboardingCheck() {
    const tot = totalAnswers();
    if (!S.tour && tot >= 3) { showTour(() => {}); return; }
    if (!S.nudged && tot >= 8 && !standalone() && !/claude\.(ai|site)|claudeusercontent/.test(location.hostname)) {
      S.nudged = true; save();
      installNudge(platform(), () => {}, null);
    }
  }

  /* ---------------- Benvenuto ---------------- */
  function showWelcome() {
    const w = h("div", { class: "welcome", role: "dialog", "aria-modal": "true", "aria-label": "Benvenuto" });
    const inner = h("div", { class: "welcome-inner" });
    const pf = platform();
    inner.append(h("div", { class: "hero-mark", html: LOGO_SVG }),
      h("h1", { class: "h1" }, "Ripassa ", h("span", { class: "hl" }, "Biochimica"), " dalle sbobine"),
      h("p", { class: "lead" }, "Una domanda per schermata: rispondi e scorri giù. Le card che sbagli tornano più spesso. I progressi restano solo sul tuo telefono, senza account."));
    const start = () => {
      S.welcomed = true;
      // al primo avvio si parte dall'intero programma: la prima cosa che si vede è una domanda,
      // non una lista di caselle da spuntare. Da Argomenti si restringe poi.
      if (!S.selected.length) { S.selected = allReadyIds(); S.lastChecked = S.selected[S.selected.length - 1] || null; }
      save(); w.remove(); renderModebar(); renderTopics(); resetFeed(); go(S.selected.length ? "feed" : "topics");
    };
    inner.append(h("button", { class: "btn btn-primary", type: "button", onclick: start }, "Inizia"));
    w.append(inner); document.body.append(w);
  }

  /* ---------------- Navigazione e tema ---------------- */
  const VIEWS = ["feed", "topics", "stats", "info"];
  function go(v) {
    VIEWS.forEach(x => { $("#view-" + x).hidden = x !== v; $("#tab-" + x).setAttribute("aria-selected", String(x === v)); });
    if (v === "stats") renderStats();
    if (v === "info") renderInfo();
    if (v === "topics") renderTopics();
  }
  function applyTheme() {
    if (S.theme === "system") delete document.documentElement.dataset.theme;
    else document.documentElement.dataset.theme = S.theme;
    // colore della barra di stato/del browser sempre uguale allo sfondo del tema in uso
    const bg = getComputedStyle(document.documentElement).getPropertyValue("--bg").trim();
    document.querySelectorAll('meta[name="theme-color"]').forEach(m => { m.content = bg; m.removeAttribute("media"); });
    redrawMolecules();
  }
  try { matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => { if (S.theme === "system") applyTheme(); }); } catch (e) { /* browser vecchio */ }
  function renderAll() { renderModebar(); renderTopics(); resetFeed(); go(S.selected.length ? "feed" : "topics"); }

  /* ---------------- Aggiornamenti (solo app installata / GitHub Pages) ---------------- */
  const isHosted = () => location.protocol === "https:" && !/claude/.test(location.hostname);
  let updateShown = false;
  async function checkUpdate() {
    if (!isHosted() || updateShown || !navigator.onLine) return;
    try {
      const r = await fetch("version.json?t=" + Date.now(), { cache: "no-store" });
      const v = (await r.json()).version;
      if (v && v !== C.version) {
        updateShown = true;
        const bar = h("div", { class: "update-bar", role: "status" }, h("span", {}, "Nuova versione con domande aggiornate"),
          h("button", { type: "button", class: "btn btn-primary", onclick: async () => {
            try { const reg = await navigator.serviceWorker.getRegistration(); if (reg) await reg.update(); } catch (e) { }
            location.reload();
          } }, "Aggiorna"));
        document.body.append(bar);
      }
    } catch (e) { }
  }

  function init() {
    const tabbar = $("#tabbar");
    [["feed", "Studia"], ["topics", "Argomenti"], ["stats", "Statistiche"], ["info", "Altro"]].forEach(([v, l]) => {
      tabbar.append(h("button", { class: "tab", id: "tab-" + v, type: "button", role: "tab", "aria-selected": "false", "aria-controls": "view-" + v, onclick: () => go(v) },
        h("span", { class: "pill", html: ICON[v] }), l));
    });
    feed().addEventListener("scroll", () => requestAnimationFrame(onFeedScroll), { passive: true });
    matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => { if (S.theme === "system") applyTheme(); });
    applyTheme();
    renderAll();
    if (!S.welcomed) showWelcome(); else onboardingCheck();
    if ("serviceWorker" in navigator && isHosted()) navigator.serviceWorker.register("sw.js").catch(() => { });
    flushReports(); checkUpdate(); pingUsage();
    window.addEventListener("online", () => { flushReports(); checkUpdate(); pingUsage(); });
    document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") { flushReports(); checkUpdate(); pingUsage(); } else pingOnLeave(); });
    window.addEventListener("pagehide", pingOnLeave);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
