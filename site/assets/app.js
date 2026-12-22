(() => {
'use strict';
const D = window.DATA;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const app = $('#app');
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* ================= Speicher ================= */
const KEY = 'studium.ws2627.v1';
let S = {};
try { S = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { S = {}; }
S.done = S.done || {}; S.lec = S.lec || {}; S.ui = S.ui || {}; S.place = S.place || {}; S.custom = S.custom || {};
S.savedAt = S.savedAt || 0; S.lastSync = S.lastSync || 0;
const dataSig = () => JSON.stringify([S.done, S.lec, S.place, S.custom]);
let lastSig = null;
const save = () => {
  if (lastSig === null) lastSig = dataSig();
  const sig = dataSig(), changed = sig !== lastSig;
  if (changed) { S.savedAt = Date.now(); lastSig = sig; }
  try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {}
  if (changed && window.__sync) window.__sync.schedule();
};
const isDone = id => !!S.done[id];
const setDone = (id, v) => { if (v) S.done[id] = Date.now(); else delete S.done[id];
  const t = typeof TASKS !== 'undefined' && TASKS[id];
  if (t && t.kind === 'nacharbeiten' && t.ref.course) { const l = (D.lectures[t.ref.course] || []).find(x => x.date === t.ref.date); if (l) { if (v) S.lec[l.id] = Date.now(); else delete S.lec[l.id]; } }
  save(); };
function markLec(lid, v) {
  if (v) S.lec[lid] = Date.now(); else delete S.lec[lid];
  const l = lecById(lid); if (l) Object.values(TASKS).forEach(t => { if (t.kind === 'nacharbeiten' && t.ref.course === l.course && t.ref.date === l.date) { if (v) S.done[t.id] = Date.now(); else delete S.done[t.id]; } });
  save();
}

/* ================= Theme ================= */
const setTheme = t => { document.documentElement.dataset.theme = t; S.ui.theme = t; save();
  $('meta[name=theme-color]').content = t === 'dark' ? '#0c0b0b' : '#f6f5f3'; };
setTheme(S.ui.theme || (matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark'));
$('#themeBtn').onclick = () => setTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark');

/* ================= Datum ================= */
const WD = ['So','Mo','Di','Mi','Do','Fr','Sa'];
const WDL = ['Sonntag','Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag'];
const MON = ['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'];
const pad = n => String(n).padStart(2, '0');
const iso = d => `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}`;
const parse = s => { const [y,m,d] = s.split('-').map(Number); return new Date(y, m-1, d); };
const addDays = (d, n) => { const x = new Date(d); x.setDate(x.getDate()+n); return x; };
const monday = d => addDays(d, -((d.getDay()+6)%7));
const today = () => { const n = new Date(); return new Date(n.getFullYear(), n.getMonth(), n.getDate()); };
const fmtShort = d => `${WD[d.getDay()]} ${pad(d.getDate())}.${pad(d.getMonth()+1)}.`;
const fmtLong = d => `${WDL[d.getDay()]}, ${d.getDate()}. ${MON[d.getMonth()]}`;
const toMin = hm => { const [h, m] = hm.split(':').map(Number); return h * 60 + m; };
const hm = m => `${pad(Math.floor(m / 60))}:${pad(m % 60)}`;
const nowMin = () => { const n = new Date(); return n.getHours() * 60 + n.getMinutes(); };
const P = D.plan;
const inBreak = d => P.breaks.some(b => iso(d) >= b.from && iso(d) <= b.to);
const breakLabel = d => (P.breaks.find(b => iso(d) >= b.from && iso(d) <= b.to) || {}).label;
const inSemester = d => iso(d) >= P.semStart && iso(d) <= P.semEnd;
function lectureWeek(d) { let k = 0, m = parse(P.semStart); const mo = monday(d); while (m <= mo) { if (!inBreak(m)) k++; m = addDays(m, 7); } return k; }
const courseName = c => (D.courses[c] || P.extraCourses[c] || {name: 'Allgemein'}).name;
const courseShort = c => (D.courses[c] || P.extraCourses[c] || {short: 'Alle'}).short;
const chip = c => `<span class="chip cc c-${c}">${esc(courseShort(c))}</span>`;

/* ================= Vorlesungen laden ================= */
const LEC = {}; const pending = {};
window.__lec = (id, blocks) => { LEC[id] = blocks; (pending[id] || []).forEach(f => f(blocks)); delete pending[id]; };
function loadLec(id) {
  if (LEC[id]) return Promise.resolve(LEC[id]);
  return new Promise((res, rej) => {
    (pending[id] = pending[id] || []).push(res);
    if (pending[id].length > 1) return;
    const s = document.createElement('script'); s.src = `data/lec/${id}.js`; s.onerror = rej; document.head.appendChild(s);
  });
}
const NACH = {}; const npend = {};
window.__nach = (id, blocks) => { NACH[id] = blocks; (npend[id] || []).forEach(f => f(blocks)); delete npend[id]; };
function loadNach(id) {
  if (NACH[id]) return Promise.resolve(NACH[id]);
  return new Promise((res, rej) => { (npend[id] = npend[id] || []).push(res); if (npend[id].length > 1) return;
    const s = document.createElement('script'); s.src = `data/nach/${id}.js`; s.onerror = rej; document.head.appendChild(s); });
}
const nachLink = l => l.nach ? `#/nach/${l.id}` : lecLink(l);
const allLecs = c => D.lectures[c];
const lecById = id => { for (const c in D.lectures) { const l = D.lectures[c].find(x => x.id === id); if (l) return l; } };
const lecByDate = (c, date) => (D.lectures[c] || []).find(l => l.date === date);
const secById = id => { for (const c in D.topics) { const s = D.topics[c].find(x => x.id === id); if (s) return s; } };
const PLAIN = {}; D.search.forEach(r => PLAIN[r[1]] = r[5]);
const lecLink = l => `#/skript/${l.course}/${l.secs[0]}/lm-${l.id}`;
const ABBR = {Definition: 'Def.', Proposition: 'Prop.', Korollar: 'Kor.', Beispiel: 'Bsp.', Bemerkung: 'Bem.', Notation: 'Not.'};
const MINOR = new Set(['beispiel', 'bemerkung', 'notation']);
const secLabel = s => (s.num ? s.num + ' ' : '') + s.title;

/* ================= Router ================= */
const routes = { eip: viewEip, lektion: viewLesson, test: viewTest, nach: viewNach, hochladen: viewUpload, heute: viewHeute, woche: viewWoche, skript: viewSkript, ueben: viewUeben };
function route() {
  const h = location.hash.replace(/^#\/?/, '') || 'heute';
  const [name, ...args] = h.split('/');
  let f = routes[name] || viewHeute;
  if (name === 'woche' && innerWidth < 860) { f = viewHeute; args.length = 0; }
  const tab = routes[name] ? name : 'heute';
  $$('[data-tab]').forEach(a => a.classList.toggle('on', a.dataset.tab === tab || (tab === 'eip' && a.closest('#bottombar') && a.dataset.tab === 'skript') || (['test', 'lektion'].includes(tab) && a.closest('#bottombar') && a.dataset.tab === 'ueben')));
  hidePop(); selected = null;
  f(...args.map(decodeURIComponent));
}
window.addEventListener('hashchange', route);

/* ================= Aufgaben-Modell ================= */
const TASKS = {};
Object.entries(P.tasks).forEach(([date, lst]) => lst.forEach(t => TASKS[t.id] = {...t, date}));
const effDate = t => (S.place[t.id] && S.place[t.id].date) || t.date;
function tasksOn(dateIso) {
  const out = Object.values(TASKS).filter(t => effDate(t) === dateIso && !(S.place[t.id] && S.place[t.id].hidden));
  return out;
}
const customOn = dateIso => Object.values(S.custom).filter(c => c.date === dateIso);
const slotsFor = d => (!inSemester(d) || inBreak(d)) ? [] : P.timetable.filter(s => s.day === WD[d.getDay()]);
const weekOf = d => P.weeks.find(w => iso(d) >= w.mon && iso(d) <= w.sun);
const weekMonIso = dIso => iso(monday(parse(dIso)));
/* Lernblöcke: ein Block pro Übungsblatt, von Abgabe zu Abgabe (LAG Mi→Mi, Ana Fr→Fr) */
const dueTs = i => new Date(`${i.due}T${i.dueTime || '23:59'}:00`).getTime();
const _blk = {};
function blocksOf(c) {
  if (_blk[c]) return _blk[c];
  const arr = P.weeks.map(W => { const it = W.items.find(i => i.course === c && i.type === 'Abgabe'); return it ? {W, it, c, end: it.due, endTs: dueTs(it)} : null; }).filter(Boolean);
  arr.forEach((b, k) => { b.prev = arr[k - 1]; b.next = arr[k + 1]; b.start = b.prev ? b.prev.end : iso(addDays(parse(b.end), -7)); b.nr = b.it.sheet.replace(/\D/g, ''); });
  return (_blk[c] = arr);
}
const blockOf = (c, ts) => { const a = blocksOf(c); return a.find(b => b.endTs >= ts) || a[a.length - 1]; };
const blockLink = (c, dIso) => `#/ueben/${dIso}/${c}`;
const lecBlockLink = l => blockLink(l.course, iso(addDays(parse(l.date), 1)));

function taskHref(t) {
  const r = t.ref || {};
  if (r.course && r.date) { const l = lecByDate(r.course, r.date); return l ? lecLink(l) : ''; }
  if (r.ladder) { const L = D.ueb.ladders.find(x => x.id === r.ladder); return blockLink(L ? L.course : t.course, t.date); }
  if (r.sheet) return blockLink(r.sheet.startsWith('lag') ? 'lag' : 'ana', t.date);
  return '';
}
function taskLinkText(t, d) {
  const r = t.ref || {};
  if (r.course && r.date) {
    const l = lecByDate(r.course, r.date);
    if (l) return `<a href="${lecLink(l)}">Zum Skript →</a>`;
    if (d > today()) return '';
    return photoCount(r.course, r.date) ? `<span>📷 ${photoCount(r.course, r.date)} Fotos da · Skript folgt</span>` : '<a href="#/hochladen">Fotos hochladen →</a>';
  }
  if (r.ladder) { const L = D.ueb.ladders.find(x => x.id === r.ladder); return `<a href="${taskHref(t)}">${L ? L.title : 'Üben'} →</a>`; }
  if (r.sheet) { const has = D.ueb.sheets.some(x => x.id === r.sheet); return `<a href="${taskHref(t)}">${has ? 'Wegweiser' : 'Zur Woche'} →</a>`; }
  return '';
}

/* ---------- Ereignisse eines Tages (Vorlesungen, Aufgaben, eigene Blöcke) ---------- */
const GRID_S = 8 * 60, GRID_E = 18 * 60;
const lecKey = (dIso, i) => `L|${dIso}|${i}`;
const lecBase = key => { const [, dIso, i] = key.split('|'); return {dIso, slot: P.timetable[+i]}; };
function lecturesOn(d) {
  const di = iso(d), out = [];
  // eigene Vorlesungen dieses Tages (nicht weggeschoben)
  if (inSemester(d) && !inBreak(d)) P.timetable.forEach((s, i) => { if (s.day !== WD[d.getDay()]) return; const k = lecKey(di, i); const p = S.place[k];
    if (!p) out.push({key: k, s, start: toMin(s.start), end: toMin(s.end), moved: false});
    else if (!p.tray && !p.hidden && p.date === di) out.push({key: k, s, start: p.start, end: p.start + p.dur, moved: true}); });
  // von anderen Tagen hierher verschoben
  Object.entries(S.place).forEach(([k, p]) => { if (!k.startsWith('L|') || p.tray || p.hidden || p.date !== di) return; const b = lecBase(k); if (b.dIso === di) return; out.push({key: k, s: b.slot, start: p.start, end: p.start + p.dur, moved: true}); });
  return out;
}
const lecTrayOn = di => Object.entries(S.place).filter(([k, p]) => k.startsWith('L|') && p.tray && p.date === di).map(([k]) => ({key: k, s: lecBase(k).slot}));
function dayLayout(d) {
  const di = iso(d);
  const slots = lecturesOn(d).map(x => ({kind: 'lec', ...x}));
  const busy = slots.map(x => [x.start, x.end]);
  const blocks = [], tray = [];
  const ts = tasksOn(di);
  ts.forEach(t => { const p = S.place[t.id];
    if (p && p.hidden) return;
    if (p && p.tray) tray.push(t);
    else if (p && p.start != null) { const du = p.dur || t.dur; blocks.push({kind: 'task', t, key: t.id, start: p.start, end: p.start + du, sugg: false}); busy.push([p.start, p.start + du]); } });
  customOn(di).forEach(c => { blocks.push({kind: 'custom', c, key: c.id, start: c.start, end: c.start + c.dur}); busy.push([c.start, c.start + c.dur]); });
  ts.filter(t => !S.place[t.id]).forEach(t => tray.push(t));
  (P.events || []).filter(e => e.date === di).forEach(e => slots.push({kind: 'fix', key: 'E|' + di + '|' + e.start, s: e, start: toMin(e.start), end: toMin(e.end)}));
  return {slots, blocks, tray, lecTray: lecTrayOn(di)};
}
function lanes(evs) {
  evs.sort((a, b) => a.start - b.start || b.end - a.end);
  let cluster = [], cEnd = -1;
  const flush = () => { const cols = []; cluster.forEach(e => { let i = cols.findIndex(end => end <= e.start); if (i < 0) { i = cols.length; cols.push(0); } cols[i] = e.end; e.lane = i; }); cluster.forEach(e => e.lanes = cols.length); cluster = []; };
  evs.forEach(e => { if (e.start >= cEnd) { flush(); cEnd = -1; } cluster.push(e); cEnd = Math.max(cEnd, e.end); });
  flush();
  return evs;
}

/* ================= Kalender-Raster (8–18 Uhr, ohne Scrollen) ================= */
const HOUR = () => innerWidth < 860 ? 46 : 52;
const clampT = m => Math.max(GRID_S, Math.min(GRID_E, m));
function gridHTML(days, opts = {}) {
  const H = HOUR(), td = iso(today()), nm = nowMin();
  const hours = []; for (let h = GRID_S / 60; h < GRID_E / 60; h++) hours.push(h);
  const head = days.map(d => {
    const dl = P.deadlines.filter(x => x.date === iso(d));
    return `<div class="gh ${iso(d) === td ? 'today' : ''}"><a href="#/heute/${iso(d)}"><b>${WD[d.getDay()]}</b> <span>${d.getDate()}.${d.getMonth()+1}.</span></a>
      ${dl.map(x => `<span class="flag c-${x.course}" title="${esc(x.text)}">⚑ ${esc(x.text.replace('Abgabeaufgaben', 'Abgabe'))}${x.time && x.time !== '23:59' ? ' · ' + x.time : ''}</span>`).join('')}
      ${inBreak(d) ? '<span class="dim small">vorlesungsfrei</span>' : ''}</div>`; }).join('');
  const cols = days.map(d => {
    const L = dayLayout(d);
    const fixes = L.slots.filter(e => e.kind === 'fix').map(e => `<div class="ev fixbar c-${e.s.course}" style="top:${(clampT(e.start) - GRID_S) / 60 * H - 9}px" title="${esc(e.s.note || '')}">⚑ ${esc(courseShort(e.s.course))} ${esc(e.s.type)} · ${hm(e.start)} s.t.${e.s.room ? ' · ' + esc(e.s.room) : ''}</div>`).join('');
    const evs = lanes([...L.slots.filter(e => e.kind !== 'fix'), ...L.blocks]).filter(e => e.end > GRID_S && e.start < GRID_E);
    const body = evs.map(e => {
      const s0 = clampT(e.start), e0 = clampT(e.end);
      const top = (s0 - GRID_S) / 60 * H, h = Math.max(22, (e0 - s0) / 60 * H - 2);
      const w = 100 / e.lanes, left = e.lane * w;
      const pos = `top:${top}px;height:${h}px;left:calc(${left}% + 2px);width:calc(${w}% - 4px)`;
      const small = (e.end - e.start) <= 30 ? 'sm' : '';
      if (e.kind === 'fix') return `<div class="ev lec fix c-${e.s.course} ${small}" style="${pos}" title="${esc(e.s.note || '')}"><b>${esc(courseShort(e.s.course))} ${esc(e.s.type)}</b><span>${hm(e.start)} s.t.${e.s.room ? ' · ' + esc(e.s.room) : ''}</span></div>`;
      if (e.kind === 'lec') return `<div class="ev lec c-${e.s.course} ${small} ${e.moved ? 'moved' : ''}" style="${pos}" data-drag="lec" data-key="${e.key}" title="${esc(courseName(e.s.course))} ${esc(e.s.type)}"><b>${esc(courseShort(e.s.course))} ${esc(e.s.type)}</b><span>${hm(e.start)}–${hm(e.end)}${e.s.room ? ' · ' + esc(e.s.room) : ''}</span><button class="evx" data-rm="lec" data-k="${e.key}" title="Diese Woche entfernen">×</button><i class="rs"></i></div>`;
      if (e.kind === 'custom') return `<div class="ev blk custom c-${e.c.course || 'all'} ${e.c.course ? 'ueb' : ''} ${small}" style="${pos}" data-drag="custom" data-key="${e.c.id}"><span class="evt">${esc(e.c.title)}</span><span class="evm">${hm(e.start)}–${hm(e.end)}${e.c.course ? ' · ' + uebProg(e.c.course, e.c.date) : ''}</span>${e.c.course ? `<a class="evl" href="#/ueben/${weekMonIso(e.c.date)}/${e.c.course}" title="Zum Lernpfad">↗</a>` : ''}<button class="evx" data-rm="custom" data-k="${e.c.id}" title="Löschen">×</button><i class="rs"></i></div>`;
      const t = e.t, done = isDone(t.id), href = taskHref(t);
      return `<div class="ev blk c-${t.course} k-${t.kind} ${done ? 'done' : ''} ${e.sugg ? 'sugg' : ''} ${small}" style="${pos}" data-drag="task" data-key="${t.id}" title="${esc(t.text)}">
        <input type="checkbox" class="chk" data-task="${t.id}" ${done ? 'checked' : ''}><span class="evt">${esc(t.short)}</span><span class="evm">${hm(e.start)}–${hm(e.end)}</span>${href ? `<a class="evl" href="${href}" title="Öffnen">↗</a>` : ''}<button class="evx" data-rm="task" data-k="${t.id}" title="Zurück in die Seitenleiste">×</button><i class="rs"></i></div>`;
    }).join('');
    const now = iso(d) === td && nm > GRID_S && nm < GRID_E ? `<div class="nowline" style="top:${(nm - GRID_S) / 60 * H}px"></div>` : '';
    return `<div class="daycol ${iso(d) === td ? 'today' : ''}" data-date="${iso(d)}" style="height:${(GRID_E - GRID_S) / 60 * H}px">${hours.map(h => `<div class="hl" style="top:${(h * 60 - GRID_S) / 60 * H}px;--hh:${H / 2}px"></div>`).join('')}${body}${fixes}${now}</div>`;
  }).join('');
  return `<div class="cal ${opts.single ? 'single' : ''}" style="--n:${days.length}">
    <div class="cal-h"><div class="gut"></div>${head}</div>
    <div class="cal-b"><div class="gut">${hours.map(h => `<div class="hr" style="top:${(h * 60 - GRID_S) / 60 * H}px">${pad(h)}:00</div>`).join('')}</div>${cols}</div></div>`;
}
function trayHTML(tasks, lecs = []) {
  const n = tasks.length + lecs.length;
  return `<div class="tray" data-tray="1"><div class="tray-h">Ohne Uhrzeit</div>
    <div class="palette">${['ana', 'lag'].map(c => `<div class="tchip pal c-${c}" data-drag="new" data-key="ueben-${c}" title="In den Kalender ziehen (beliebig oft)"><span class="dot"></span><span>Üben: ${courseShort(c)}</span><span class="dim small">${uebProg(c)}</span></div>`).join('')}</div>
    ${lecs.map(l => `<div class="tchip lecchip c-${l.s.course}" data-drag="lec" data-key="${l.key}"><span class="dot"></span><span>${esc(courseShort(l.s.course))} ${esc(l.s.type)}</span><span class="dim small">${fmtShort(parse(l.key.split('|')[1]))}</span><button class="tx" data-rm="lechide" data-k="${l.key}" title="Löschen">×</button></div>`).join('')}
    ${tasks.map(t => `<div class="tchip c-${t.course} ${isDone(t.id) ? 'done' : ''}" title="${esc(t.text)}" data-drag="task" data-key="${t.id}"><input type="checkbox" class="chk" data-task="${t.id}" ${isDone(t.id) ? 'checked' : ''}><span class="dot"></span><span>${esc(t.short)}</span><span class="dim small">${fmtShort(parse(effDate(t)))}</span><button class="tx" data-rm="hide" data-k="${t.id}" title="Löschen">×</button></div>`).join('')}
    <button class="btn sm ghost addblk" id="addBlk">+ eigener Block</button></div>`;
}

/* ---------- Ziehen & Ablegen ---------- */
let drag = null, selected = null, rerender = null;
const snap = m => Math.round(m / 15) * 15;
function evInfo(kind, key) {
  if (kind === 'new') return {date: null, start: null, dur: 60};
  if (kind === 'custom') { const c = S.custom[key]; return {date: c.date, start: c.start, dur: c.dur}; }
  if (kind === 'lec') { const p = S.place[key]; const b = lecBase(key); if (p && !p.tray) return {date: p.date, start: p.start, dur: p.dur}; return {date: (p && p.date) || b.dIso, start: toMin(b.slot.start), dur: toMin(b.slot.end) - toMin(b.slot.start)}; }
  const t = TASKS[key], p = S.place[key];
  if (p && p.start != null) return {date: p.date, start: p.start, dur: p.dur || t.dur};
  return {date: effDate(t), start: null, dur: t.dur};
}
function setEv(kind, key, v) {
  if (kind === 'new') { const c = key.replace('ueben-', ''); const id = 'c' + Date.now().toString(36); S.custom[id] = {id, date: v.date, start: v.start, dur: v.dur, title: 'Üben: ' + courseShort(c), course: c}; save(); return; }
  if (kind === 'custom') Object.assign(S.custom[key], {date: v.date, start: v.start, dur: v.dur});
  else S.place[key] = v;
  save();
}
function toTray(kind, key) { if (kind === 'custom' || kind === 'new') return; const i = evInfo(kind, key); S.place[key] = {tray: true, date: i.date}; save(); }
function colAt(x, y) {
  const els = document.elementsFromPoint(x, y);
  const col = els.find(n => n.classList && n.classList.contains('daycol'));
  if (col) return {col};
  if (els.find(n => n.dataset && n.dataset.tray)) return {tray: true};
  return null;
}
function bindGrid(root, re) {
  rerender = re;
  $$('input[data-task]', root).forEach(cb => { cb.onpointerdown = e => e.stopPropagation(); cb.onchange = () => { setDone(cb.dataset.task, cb.checked); re(); }; });
  $$('[data-rm]', root).forEach(b => { b.onpointerdown = e => e.stopPropagation(); b.onclick = e => { e.stopPropagation(); const k = b.dataset.k, m = b.dataset.rm;
    if (m === 'custom') delete S.custom[k];
    else if (m === 'task') S.place[k] = {tray: true, date: effDate(TASKS[k])};
    else if (m === 'hide') S.place[k] = {hidden: true, date: effDate(TASKS[k])};
    else if (m === 'lec') { const i = evInfo('lec', k); S.place[k] = {tray: true, date: i.date}; }
    else if (m === 'lechide') S.place[k] = {hidden: true, date: (S.place[k] || {}).date || lecBase(k).dIso};
    save(); re(); }; });
  $$('.evl', root).forEach(a => a.onpointerdown = e => e.stopPropagation());
  $$('[data-drag]', root).forEach(el => el.addEventListener('pointerdown', onDown));
  $$('.daycol', root).forEach(col => {
    col.addEventListener('click', e => {
      if (!selected || (e.target !== col && !e.target.classList.contains('hl'))) return;
      const r = col.getBoundingClientRect(); const i = evInfo(selected.kind, selected.key);
      const st = Math.max(GRID_S, Math.min(GRID_E - i.dur, snap((e.clientY - r.top) / HOUR() * 60 + GRID_S - i.dur / 2)));
      setEv(selected.kind, selected.key, {date: col.dataset.date, start: st, dur: i.dur}); selected = null; re();
    });
    col.addEventListener('dblclick', e => {
      if (e.target !== col && !e.target.classList.contains('hl')) return;
      const r = col.getBoundingClientRect(); addCustom(col.dataset.date, Math.max(GRID_S, Math.min(GRID_E - 60, snap((e.clientY - r.top) / HOUR() * 60 + GRID_S - 30))), re);
    });
  });
  const tray = $('[data-tray]', root);
  if (tray) tray.addEventListener('click', e => { if (selected && !e.target.closest('[data-drag],button,input')) { toTray(selected.kind, selected.key); selected = null; re(); } });
  const ab = $('#addBlk', root); if (ab) ab.onclick = () => addCustom(root.dataset.day || iso(today()), null, re);
}
function addCustom(dateIso, start, re) {
  const title = prompt('Titel für den Block (z. B. „Arbeit iC-Haus“, „Sport“):'); if (!title) return;
  if (start == null) { const L = dayLayout(parse(dateIso)); let st = GRID_S; const busy = [...L.slots, ...L.blocks].map(e => [e.start, e.end]); while (st < GRID_E - 60 && !busy.every(([a, b]) => st + 60 <= a || st >= b)) st += 15; start = st; }
  const id = 'c' + Date.now().toString(36);
  S.custom[id] = {id, date: dateIso, start, dur: 60, title}; save(); re();
}
function onDown(e) {
  if (e.pointerType === 'mouse' && e.button !== 0) return;
  const el = e.currentTarget, kind = el.dataset.drag, key = el.dataset.key;
  const resize = e.target.classList.contains('rs');
  if (e.pointerType === 'touch') {           // Touch: antippen, dann Ziel antippen
    if (resize) return;
    const was = selected && selected.key === key;
    $$('.sel').forEach(x => x.classList.remove('sel'));
    if (was) { selected = null; return; }
    selected = {kind, key}; el.classList.add('sel');
    
    return;
  }
  e.preventDefault();
  endDrag();
  const r = el.getBoundingClientRect();
  drag = {el, kind, key, resize, x0: e.clientX, y0: e.clientY, offY: Math.min(e.clientY - r.top, 20), moved: false, h0: r.height, info: evInfo(kind, key)};
  window.addEventListener('pointermove', onMove);
  window.addEventListener('pointerup', onUp);
  window.addEventListener('blur', endDrag);
}
function onMove(e) {
  if (!drag) return;
  const dx = e.clientX - drag.x0, dy = e.clientY - drag.y0;
  if (!drag.moved && Math.hypot(dx, dy) < 5) return;
  drag.moved = true;
  const H = HOUR();
  if (drag.resize) {
    const st = drag.info.start == null ? GRID_S : drag.info.start;
    const dur = Math.max(15, Math.min(GRID_E - st, snap((drag.h0 + dy) / H * 60)));
    drag.el.style.height = (dur / 60 * H - 2) + 'px'; drag.newDur = dur;
    const m = drag.el.querySelector('.evm, span:not(.evt)'); if (m) m.textContent = `${hm(st)}–${hm(st + dur)}`;
    return;
  }
  drag.el.classList.add('dragging');
  document.body.classList.add('is-dragging');
  const t = colAt(e.clientX, e.clientY);
  $$('.over').forEach(x => x.classList.remove('over'));
  let pv = $('#dropPrev');
  if (t && t.col) {
    const cr = t.col.getBoundingClientRect(), dur = drag.info.dur;
    const st = Math.max(GRID_S, Math.min(GRID_E - dur, snap((e.clientY - cr.top - drag.offY) / H * 60 + GRID_S)));
    if (!pv || pv.parentElement !== t.col) { if (pv) pv.remove(); pv = document.createElement('div'); pv.id = 'dropPrev'; t.col.appendChild(pv); }
    pv.style.top = ((st - GRID_S) / 60 * H) + 'px'; pv.style.height = (dur / 60 * H - 2) + 'px';
    pv.textContent = `${hm(st)}–${hm(st + dur)}`;
    drag.target = {date: t.col.dataset.date, start: st, dur};
  } else {
    if (pv) pv.remove();
    drag.target = t && t.tray ? 'tray' : null;
    if (t && t.tray) $('[data-tray]').classList.add('over');
  }
}
function onUp() {
  if (!drag) return;
  const d = drag; endDrag();
  if (!d.moved) return;
  if (d.resize && d.newDur) { const i = d.info; setEv(d.kind, d.key, {date: i.date, start: i.start == null ? GRID_S : i.start, dur: d.newDur}); }
  else if (d.target === 'tray') toTray(d.kind, d.key);
  else if (d.target) setEv(d.kind, d.key, d.target);
  rerender && rerender();
}
function endDrag() {
  window.removeEventListener('pointermove', onMove); window.removeEventListener('pointerup', onUp); window.removeEventListener('blur', endDrag);
  const pv = $('#dropPrev'); if (pv) pv.remove();
  $$('.over,.dragging').forEach(x => x.classList.remove('over', 'dragging'));
  document.body.classList.remove('is-dragging');
  drag = null;
}
window.addEventListener('hashchange', endDrag);

/* ================= Heute ================= */
function abgabenNext(fromTs, n = 2) {
  const out = [];
  P.weeks.forEach(W => W.items.filter(i => i.type === 'Abgabe').forEach(i => {
    const ts = new Date(`${i.due}T${i.dueTime || '23:59'}:00`).getTime(); if (ts <= fromTs) return;
    const sh = D.ueb.sheets.find(x => x.id === i.sheet);
    const tasks = sh ? sh.tasks.filter(t => t.typ !== 'Präsenz').map(t => ({nr: t.nr, done: isDone(`${sh.id}-${t.nr}`)})) : null;
    out.push({...i, ts, W, tasks});
  }));
  return out.sort((x, y) => x.ts - y.ts).slice(0, n);
}
function abgabenHTML(list, fromTs) {
  const cd = ts => { const h = (ts - fromTs) / 36e5; if (h < 24) return [`${Math.max(1, Math.round(h))} Std`, true]; const dd = Math.round(h / 24); return [dd === 1 ? 'morgen' : `${dd} Tage`, dd <= 2]; };
  return `<section class="card abg"><h2>Abgaben</h2>${list.length ? list.map(x => {
    const [t, urg] = cd(x.ts); const dn = x.tasks ? x.tasks.filter(k => k.done).length : 0, tot = x.tasks ? x.tasks.length : 0;
    return `<a class="ab c-${x.course} ${urg ? 'urgent' : ''} ${tot && dn === tot ? 'fertig' : ''}" href="${blockLink(x.course, x.due)}">
      <div class="ab-h"><span class="dot"></span><b>${esc(x.title.replace(' · Abgabeaufgaben', ''))}</b><span class="cd">${t}</span></div>
      <div class="ab-m">${fmtShort(parse(x.due))}${x.dueTime && x.dueTime !== '23:59' ? ' · ' + x.dueTime : ''}${x.tasks ? ` · ${dn}/${tot} erledigt` : ' · Blatt noch nicht da'}</div>
      ${x.tasks ? `<div class="ab-bar"><i style="width:${tot ? 100 * dn / tot : 0}%"></i></div><div class="ab-t">${x.tasks.map(k => `<span class="${k.done ? 'ok' : ''}">${k.done ? '✓ ' : ''}${esc(k.nr)}</span>`).join('')}</div>` : ''}</a>`;
  }).join('') : '<div class="empty">Keine anstehenden Abgaben.</div>'}</section>`;
}
function dayEvents(d) {
  const L = dayLayout(d);
  return [...L.slots.map(e => ({start: e.start, end: e.end, time: e.kind === 'fix' ? hm(e.start) + ' s.t.' : '', course: e.s.course, title: `${courseShort(e.s.course)} ${e.s.type}`, room: e.s.room || '', lec: e.s.type === 'Vorlesung', href: ''})),
    ...L.blocks.map(e => e.kind === 'custom' ? {start: e.start, end: e.end, course: e.c.course || 'all', title: e.c.title, room: e.c.course ? uebProg(e.c.course, e.c.date) : '', href: e.c.course ? blockLink(e.c.course, e.c.date) : ''}
      : {start: e.start, end: e.end, course: e.t.course, title: e.t.short, room: '', href: taskHref(e.t) || ''})].sort((x, y) => x.start - y.start);
}
function viewHeute(dateStr) {
  const d = dateStr ? parse(dateStr) : today();
  const di = iso(d), isToday = di === iso(today());
  const w = lectureWeek(d);
  const fromTs = isToday ? Date.now() : d.getTime();
  const breakTxt = inBreak(d) ? breakLabel(d) : (!inSemester(d) ? 'Außerhalb der Vorlesungszeit' : '');
  const mobile = innerWidth < 860;
  const draw = () => { const y = scrollY; viewHeute(dateStr); scrollTo(0, y); };
  const head = `<div class="page-h">
    <div><div class="hero-date">${isToday ? 'Heute' : (di < iso(today()) ? 'Vergangener Tag' : 'Vorschau')}${w && !breakTxt ? ` · Woche ${w}` : ''}</div><h1>${fmtLong(d)}</h1>${breakTxt ? `<div class="sub">${esc(breakTxt)}</div>` : ''}</div>
    <div class="right daynav"><a class="btn" href="#/heute/${iso(addDays(d,-1))}">←</a>${isToday ? '' : '<a class="btn" href="#/heute">Heute</a>'}<a class="btn" href="#/heute/${iso(addDays(d,1))}">→</a></div>
  </div>`;
  const tb = isToday ? upcomingTests(7).map(testBanner).join('') : '';
  const abg = tb + abgabenHTML(abgabenNext(fromTs, 2), fromTs);
  if (!mobile) {
    app.innerHTML = `${head}<div class="heute"><section class="card cal-card" data-day="${di}">${gridHTML([d], {single: true})}</section><div class="stack">${abg}</div></div>`;
    bindGrid($('.cal-card'), draw);
    return;
  }
  // ---- Handy
  const evs = dayEvents(d), nm = isToday ? nowMin() : -1;
  const evRow = (e, cls = '') => `<${e.href ? `a href="${e.href}"` : 'div'} class="nx ${cls} c-${e.course}"><span class="bar"></span><div class="nx-b"><b>${esc(e.title)}</b><span>${e.time || hm(e.start) + '–' + hm(e.end)}${e.room ? ' · ' + esc(e.room) : ''}</span></div>${cls === 'now' ? `<span class="nx-r">noch ${Math.max(1, e.end - nm)} Min</span>` : cls === 'next' && isToday ? `<span class="nx-r">in ${fmtDur(e.start - nm)}</span>` : ''}</${e.href ? 'a' : 'div'}>`;
  let jetzt;
  if (isToday) {
    const now = evs.find(e => e.start <= nm && nm < e.end), rest = evs.filter(e => e.start > nm);
    let more = '';
    if (!now && !rest.length) {
      let dd = addDays(d, 1), ev2 = []; for (let k = 0; k < 7 && !ev2.length; k++, dd = addDays(dd, 1)) ev2 = dayEvents(dd);
      dd = addDays(dd, -1);
      more = ev2.length ? `<div class="nx-l">Als Nächstes · ${iso(dd) === iso(addDays(d, 1)) ? 'morgen' : esc(WDL[dd.getDay()])}</div>${evRow(ev2[0])}` : '';
    }
    jetzt = `<section class="card jetzt">${now ? `<div class="nx-l">Jetzt</div>${evRow(now, 'now')}` : ''}
      ${rest.length ? `<div class="nx-l">${now ? 'Danach' : 'Als Nächstes'}</div>${evRow(rest[0], 'next')}${rest.slice(1).map(e => evRow(e, 'later')).join('')}` : ''}
      ${!now && !rest.length ? `<div class="nx-l">Heute nichts mehr</div>${more}` : ''}
      ${weiterHTML()}</section>`;
  } else {
    jetzt = `<section class="card jetzt"><div class="nx-l">Ablauf</div>${evs.length ? evs.map(e => evRow(e, 'later')).join('') : '<div class="empty">Nichts geplant.</div>'}</section>`;
  }
  app.innerHTML = `${head}<div class="heute-m">${tb}${jetzt}${isToday ? fotoHTML(d) : ''}${abgabenHTML(abgabenNext(fromTs, 2), fromTs)}</div>`;
}
const fmtDur = m => m < 60 ? `${m} Min` : `${Math.floor(m / 60)} Std${m % 60 ? ' ' + (m % 60) + ' Min' : ''}`;
function weiterHTML() {
  if (!P.weeks.length) return '';
  const rows = ['ana', 'lag'].map(c => { const B = blockOf(c, Date.now()); const st = buildPath(B, c).filter(x => !isPh(x)), k = st.findIndex(x => !stepDone(x)); if (k < 0) return ''; const s = st[k];
    const t = s.type === 'nach' ? `${s.lec.day} ${s.lec.dateLabel.slice(0, 6)}` : s.type === 'nachfehlt' ? 'Skript folgt' : s.ladder ? stripTags(s.t.title) : s.t ? `${s.t.nr}: ${stripTags(s.t.title)}` : s.title || '';
    return `<a class="wt c-${c}" href="${s.type === 'nach' ? nachLink(s.lec) : blockLink(c, B.end)}">${chip(c)}<span class="wt-t"><span class="dim">${STEP_T[s.type]}${s.t && s.t.level ? ' · L' + s.t.level : ''}</span> ${esc(t)}</span><span class="wt-p">${st.filter(stepDone).length}/${st.length}</span></a>`; }).join('');
  return rows ? `<div class="nx-l">Weiter lernen</div>${rows}` : '';
}
function fotoHTML(d) {
  const di = iso(d), nm = nowMin();
  const due = P.timetable.filter(x => x.type === 'Vorlesung' && (x.course === 'ana' || x.course === 'lag') && x.day === WD[d.getDay()] && toMin(x.end) <= nm + 5)
    .filter(x => inSemester(d) && !inBreak(d) && !lecByDate(x.course, di) && !photoCount(x.course, di));
  if (!due.length) return '';
  return `<a class="card foto" href="#/hochladen"><span class="foto-i">📷</span><div><b>Tafelfotos hochladen</b><div class="small dim">${due.map(x => esc(courseShort(x.course)) + ' Vorlesung ' + x.start).join(' · ')} – noch keine Fotos da</div></div><span class="foto-a">→</span></a>`;
}

/* ================= Woche ================= */
function viewWoche(dateStr) {
  const d = dateStr ? parse(dateStr) : today();
  const mo = monday(d), w = lectureWeek(mo);
  const days = [...Array(7)].map((_, k) => addDays(mo, k));
  const lays = days.map(dd => dayLayout(dd)); const trayTasks = lays.flatMap(x => x.tray), trayLecs = lays.flatMap(x => x.lecTray);
  const draw = () => { const y = scrollY; viewWoche(dateStr); scrollTo(0, y); };
  app.innerHTML = `
  <div class="page-h"><div><div class="hero-date">${inBreak(mo) ? esc(breakLabel(mo)) : (w ? 'Woche ' + w : '')}</div><h1>${fmtShort(days[0])} – ${fmtShort(days[6])}</h1></div>
    <div class="right daynav"><button class="btn sm ghost" id="resetW" title="Alle eigenen Verschiebungen dieser Woche zurücksetzen">Zurücksetzen</button>
      <a class="btn" href="#/woche/${iso(addDays(mo,-7))}">←</a>${iso(monday(today())) === iso(mo) ? '' : '<a class="btn" href="#/woche">Diese Woche</a>'}<a class="btn" href="#/woche/${iso(addDays(mo,7))}">→</a></div></div>
  <div class="woche" data-day="${iso(today()) >= iso(mo) && iso(today()) <= iso(days[6]) ? iso(today()) : iso(mo)}">
    <div class="card cal-card wide">${gridHTML(days)}</div>
    ${trayHTML(trayTasks, trayLecs)}
  </div>`;
  bindGrid($('.woche'), draw);
  $('#resetW').onclick = () => { if (!confirm('Eigene Verschiebungen dieser Woche zurücksetzen?')) return; const inW = x => x >= iso(mo) && x <= iso(days[6]); Object.keys(S.place).forEach(k => { const p = S.place[k]; const orig = k.startsWith('L|') ? k.split('|')[1] : (TASKS[k] || {}).date; if (inW(p.date || '') || inW(orig || '')) delete S.place[k]; }); save(); draw(); };
}

/* ================= Skript (nach Themen) ================= */
function courseSeg(c, base, eip) {
  return `<div class="seg">${['ana', 'lag'].map(x => `<a href="#/${base}/${x}" class="${x === c ? 'on' : ''}">${x === 'ana' ? 'Analysis 1' : 'Lin. Algebra 1'}</a>`).join('')}${eip ? `<a href="#/eip" class="${c === 'eip' ? 'on' : ''}">EiP</a>` : ''}</div>`;
}
function blockHTML(b, c) {
  const k = b.kind;
  if (k === 'heading') return b.secHead ? '' : `<div class="bh ${b.level} blk" id="${b.id}">${b.html}</div>`;
  if (k === 'text') return `<div class="blk k-text" id="${b.id}">${b.html}</div>`;
  if (k === 'beweis') return `<details class="proof blk" id="${b.id}"><summary>${b.title || 'Beweis'}</summary>${b.html}<div class="qed">□</div></details>`;
  if (k === 'ergaenzung') return `<div class="side-note erg blk" id="${b.id}"><div class="nl">Ergänzung</div><div class="nb">${b.html}</div></div>`;
  if (k === 'zsf') return `<div class="side-note zsf blk" id="${b.id}"><div class="nl">Aus der Zusammenfassung</div><div class="nb">${b.html}</div></div>`;
  if (k === 'luecke') return `<div class="luecke blk" id="${b.id}"><b>Lücke:</b> ${b.html.replace(/^<p>|<\/p>$/g, '')}</div>`;
  return `<section class="box k-${k} blk c-${c}" id="${b.id}"><div class="bt"><span class="lb">${esc(b.label)}${b.nr ? ' ' + esc(b.nr) : ''}</span>${b.title ? `<span class="ti">${b.title}</span>` : ''}<a class="lnk" href="#" data-copy="${b.id}" title="Link kopieren">#</a></div><div class="bb">${b.html}</div></section>`;
}
function viewSkript(c = 'ana', sid, anchor) {
  if (!D.courses[c]) c = 'ana';
  const secs = D.topics[c];
  // Alt-Links: Vorlesungs-ID
  if (sid && /^\w+-\d{4}$/.test(sid)) { const l = lecById(sid); if (l) { anchor = anchor || 'lm-' + l.id; sid = l.secs[0]; } }
  if (sid && sid.startsWith('lm-')) { anchor = sid; sid = null; }
  let sec = secs.find(s => s.id === sid);
  if (!sec) { sec = secs.find(s => s.id === S.ui['sec-' + c]) || secs.filter(s => s.chap !== 'G').pop(); }
  S.ui['sec-' + c] = sec.id; save();
  const main = secs.filter(s => s.chap !== 'G'), idx = main.indexOf(sec);
  const prev = idx > 0 ? main[idx - 1] : null, next = idx >= 0 && idx < main.length - 1 ? main[idx + 1] : null;
  const chaps = []; secs.forEach(s => { let ch = chaps.find(x => x.chap === s.chap); if (!ch) chaps.push(ch = {chap: s.chap, title: s.chapTitle, secs: []}); ch.secs.push(s); });
  const lecDates = sec.parts.map(p => lecById(p.lec)).filter((l, i, a) => a.indexOf(l) === i);
  app.innerHTML = `<div class="skript c-${c}">
    <aside class="side" id="side">${courseSeg(c, 'skript', true)}
      <button class="btn side-toggle" id="sideT"><span>${esc(secLabel(sec))}</span><span class="dim">Inhalt ▾</span></button>
      <div class="lecs">${chaps.map(ch => `<details class="chap" ${ch.secs.includes(sec) ? 'open' : ''}><summary>${ch.chap === 'G' ? '' : '<span class="cn">' + esc(ch.chap) + '</span>'}${esc(ch.title)}</summary>${ch.secs.map(s => `<a class="lec ${s.id === sec.id ? 'on' : ''}" href="#/skript/${c}/${s.id}"><b>${esc(secLabel(s))}</b>${s.range ? `<span class="rg">${esc(s.range)}</span>` : ''}</a>`).join('')}</details>`).join('')}</div>
    </aside>
    <article class="doc">
      <div class="doc-h"><div class="k">${chip(c)}<span>${sec.chap === 'G' ? '' : 'Kapitel ' + esc(sec.chap) + ' · '}${esc(sec.chapTitle)}</span></div>
        <h1>${esc(secLabel(sec))}</h1>
        <div class="q">aus ${lecDates.map(l => `<a href="#" data-goto="lm-${l.id}">${esc(l.day)} ${esc(l.dateLabel.slice(0, 6))}</a>`).join(', ')}</div></div>
      <div class="content" id="content"><div class="loading">Lade …</div></div>
      <div class="lec-foot">${prev ? `<a class="btn" href="#/skript/${c}/${prev.id}">← ${esc(secLabel(prev))}</a>` : '<span></span>'}${next ? `<a class="btn" href="#/skript/${c}/${next.id}">${esc(secLabel(next))} →</a>` : ''}</div>
    </article>
    <nav class="toc" id="toc"></nav></div>`;
  $('#sideT').onclick = () => $('#side').classList.toggle('open');
  $$('.doc-h [data-goto]').forEach(a => a.onclick = e => { e.preventDefault(); goBlock(a.dataset.goto); });
  Promise.all(sec.parts.map(p => loadLec(p.lec))).then(() => {
    if (S.ui['sec-' + c] !== sec.id || !$('#content')) return;
    let html = '', items = [];
    const seen = {};
    sec.parts.forEach(p => {
      const l = lecById(p.lec); const blocks = LEC[p.lec]; const ids = new Set(p.ids);
      const mid = seen[l.id] ? '' : `id="lm-${l.id}"`; seen[l.id] = 1;
      html += `<div class="lecmark" ${mid}><span>Vorlesung ${esc(l.dayLong)}, ${esc(l.dateLabel)} · Woche ${l.week}</span><label title="Als nachgearbeitet markieren"><input type="checkbox" class="chk mini" data-lec="${l.id}" ${S.lec[l.id] ? 'checked' : ''}>nachgearbeitet</label></div>`;
      blocks.filter(b => ids.has(b.id)).forEach(b => { html += blockHTML(b, c); if (b.label && b.nr) items.push(b); else if (b.kind === 'heading' && !b.secHead && b.level !== 'h4') items.push({id: b.id, head: b.html}); });
    });
    $('#content').innerHTML = html;
    $('#toc').innerHTML = items.length ? `<h4>In diesem Abschnitt</h4>${items.map(t => t.head ? `<a href="#" class="h" data-goto="${t.id}">${stripTags(t.head)}</a>` : `<a href="#" class="${MINOR.has(t.kind) ? 'mn' : ''}" data-goto="${t.id}"><span class="tn">${esc(ABBR[t.label] || t.label)} ${esc(t.nr)}</span>${t.title ? ' ' + stripTags(t.title).replace(/\s*—\s*wichtig!?/i, '') : ''}</a>`).join('')}` : '';
    $$('#toc a').forEach(a => a.onclick = e => { e.preventDefault(); goBlock(a.dataset.goto); });
    $$('[data-copy]').forEach(a => a.onclick = e => { e.preventDefault(); const u = location.href.split('#')[0] + `#/skript/${c}/${sec.id}/${a.dataset.copy}`; navigator.clipboard && navigator.clipboard.writeText(u); toast('Link kopiert'); });
    $$('input[data-lec]').forEach(cb => cb.onchange = () => { markLec(cb.dataset.lec, cb.checked); $$(`input[data-lec="${cb.dataset.lec}"]`).forEach(x => x.checked = cb.checked); toast(cb.checked ? 'Als nachgearbeitet markiert' : 'Markierung entfernt'); });
    bindXrefs($('#content'));
    if (anchor) setTimeout(() => goBlock(anchor), 60); else window.scrollTo(0, 0);
    spy();
  });
}
function goBlock(id) {
  const el = document.getElementById(id); if (!el) return;
  if (el.tagName === 'DETAILS') el.open = true;
  el.scrollIntoView({behavior: 'smooth', block: 'start'});
  el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash');
}
function spy() {
  const links = $$('#toc a'); if (!links.length || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver(ents => ents.forEach(en => { if (en.isIntersecting) links.forEach(l => l.classList.toggle('act', l.dataset.goto === en.target.id)); }), {rootMargin: '-90px 0px -70% 0px'});
  links.forEach(l => { const t = document.getElementById(l.dataset.goto); if (t) io.observe(t); });
}
const stripTags = h => { const t = document.createElement('div'); t.innerHTML = h; $$('.katex-mathml', t).forEach(x => x.remove()); return esc(t.textContent.replace(/\s+/g, ' ').trim()); };

/* ================= Querverweise ================= */
function bindXrefs(root) {
  $$('a.xref[data-ref]', root).forEach(a => {
    const r = D.index[a.dataset.ref];
    if (!r) { a.removeAttribute('data-ref'); a.classList.add('unres'); return; }
    const c = a.dataset.ref.split(':')[0];
    a.href = `#/skript/${c}/${r.sec}/${r.id}`;
    a.onclick = e => { if (document.getElementById(r.id) && location.hash.startsWith(`#/skript/${c}/${r.sec}`)) { e.preventDefault(); history.replaceState(null, '', a.href); goBlock(r.id); } };
    a.onmouseenter = () => showPop(a, c, r);
    a.onmouseleave = () => { popTimer = setTimeout(hidePop, 200); };
  });
}
let popTimer;
const pop = $('#pop');
pop.onmouseenter = () => clearTimeout(popTimer);
pop.onmouseleave = () => { popTimer = setTimeout(hidePop, 200); };
function hidePop() { pop.hidden = true; }
function showPop(a, c, r) {
  if (matchMedia('(hover: none)').matches) return;
  clearTimeout(popTimer);
  loadLec(r.lec).then(blocks => {
    const b = blocks.find(x => x.id === r.id); if (!b) return;
    const s = secById(r.sec);
    pop.innerHTML = blockHTML(b, c).replace('<div class="bb">', `<div class="bb"><div class="small dim" style="margin:4px 0">${s ? esc(secLabel(s)) : ''}</div>`);
    pop.hidden = false;
    const rc = a.getBoundingClientRect(), pw = pop.offsetWidth, ph = pop.offsetHeight;
    let x = Math.min(Math.max(8, rc.left), innerWidth - pw - 8), y = rc.bottom + 8;
    if (y + ph > innerHeight - 8) y = Math.max(8, rc.top - ph - 8);
    pop.style.left = x + 'px'; pop.style.top = y + 'px';
  });
}

/* ================= Übersicht ================= */
const GROUPS = {alle: null, def: ['definition', 'notation'], saetze: ['satz', 'prop', 'lemma', 'korollar'], bem: ['bemerkung'], bsp: ['beispiel']};
function viewUebersicht(c = 'ana', mode) {
  if (!D.courses[c]) c = 'ana';
  if (mode === 'technik') return viewTechnik(c);
  const g = S.ui.ovGroup || 'saetze';
  app.innerHTML = `<div class="page-h"><div><h1>Übersicht</h1></div>
    <div class="right">${courseSeg(c, 'uebersicht')}</div></div>
    <div class="filters"><div class="seg" id="grp">${[['saetze', 'Sätze'], ['def', 'Definitionen'], ['bem', 'Bemerkungen'], ['bsp', 'Beispiele'], ['alle', 'Alle']].map(([k, n]) => `<button data-g="${k}" class="${k === g ? 'on' : ''}">${n}</button>`).join('')}</div>
      <input id="ovq" placeholder="Filtern: Nummer oder Stichwort …" value="${esc(S.ui.ovq || '')}">
      <a class="btn" href="#/uebersicht/${c}/technik">Beweistechniken →</a></div>
    <div id="ovl"><div class="loading">Lade …</div></div>`;
  $$('#grp button').forEach(b => b.onclick = () => { S.ui.ovGroup = b.dataset.g; save(); viewUebersicht(c); });
  Promise.all(allLecs(c).map(l => loadLec(l.id))).then(() => {
    const draw = () => {
      const q = ($('#ovq').value || '').toLowerCase().trim(); S.ui.ovq = q; save();
      const kinds = GROUPS[S.ui.ovGroup || 'saetze'];
      let html = '';
      D.topics[c].forEach(sec => {
        let part = '';
        sec.parts.forEach(p => { const ids = new Set(p.ids); const l = lecById(p.lec); LEC[p.lec].forEach(b => {
          if (!ids.has(b.id) || !b.label || (kinds && !kinds.includes(b.kind))) return;
          if (b.title && b.title.includes('Wiederholung')) return;
          if (q) { const txt = (b.label + ' ' + b.nr + ' ' + stripTags(b.title || '') + ' ' + (PLAIN[b.id] || '')).toLowerCase(); if (!q.split(/\s+/).every(w => txt.includes(w))) return; }
          part += `<details class="ov-item k-${b.kind} c-${c}"><summary><span class="lb">${esc(b.label)} ${esc(b.nr)}</span><span class="ti">${b.title || `<span class="dim">${esc((PLAIN[b.id] || '').slice(0, 100))}…</span>`}</span><span class="wk">${esc(l.day)} ${esc(l.dateLabel.slice(0, 6))}</span></summary>
            <div class="ob">${b.html}<div class="go"><a href="#/skript/${c}/${sec.id}/${b.id}">im Skript öffnen →</a></div></div></details>`;
        }); });
        if (part) html += `<div class="ov-week">${esc(secLabel(sec))}</div>` + part;
      });
      $('#ovl').innerHTML = html || '<div class="empty">Keine Treffer.</div>';
      bindXrefs($('#ovl'));
    };
    let tm; $('#ovq').oninput = () => { clearTimeout(tm); tm = setTimeout(draw, 120); };
    draw();
  });
}
function viewTechnik(c) {
  app.innerHTML = `<div class="page-h"><div><h1>Beweistechniken</h1></div><div class="right">${courseSeg(c, 'uebersicht').replace(/#\/uebersicht\/(\w+)/g, '#/uebersicht/$1/technik')}</div></div>
    <p><a class="btn sm" href="#/uebersicht/${c}">← Sätze &amp; Definitionen</a></p>
    <div class="tech c-${c}">${D.tech[c].map(t => `<div class="card"><h3>${t.title}</h3><div class="content" style="font-size:15px">${t.html}</div></div>`).join('')}</div>`;
  bindXrefs(app);
}

/* ================= Üben (aktuelle Woche) ================= */
function viewUeben(a1, a2, a3) {
  // Routen: #/ueben, #/ueben/<datum>, #/ueben/<datum>/<fach|anker> – Datum wählt den Block, der es enthält
  let ts = Date.now(), c = S.ui.uebC || 'ana', focus = null;
  [a1, a2, a3].forEach(a => { if (!a) return; if (/^\d{4}-\d{2}-\d{2}$/.test(a)) ts = parse(a).getTime(); else if (a === 'ana' || a === 'lag') c = a; else focus = a; });
  if (focus) { const m = focus.match(/^(ana|lag)-/); if (m) c = m[1]; }
  S.ui.uebC = c; save();
  const B = blockOf(c, ts); if (!B) { app.innerHTML = '<div class="empty">Noch keine Blöcke.</div>'; return; }
  const curB = blockOf(c, Date.now()), isCur = B === curB;
  const steps = buildPath(B, c), real = steps.filter(s => !isPh(s));
  const doneN = real.filter(stepDone).length;
  const cur = steps.findIndex(s => !isPh(s) && !stepDone(s));
  let num = 0;
  const sheetName = c === 'ana' ? 'Blatt ' + B.nr : 'Abgabe ' + B.nr;
  const wd = dIso => fmtShort(parse(dIso));
  let rest = '';
  if (isCur && B.prev) { const ps = buildPath(B.prev, c).filter(x => x.ladder && !stepDone(x)); if (ps.length) rest = `<a class="u-rest" href="${blockLink(c, B.prev.end)}">Aus dem letzten Block noch offen: ${ps.length} Leiter-Aufgabe${ps.length > 1 ? 'n' : ''} →</a>`; }
  app.innerHTML = `<div class="ueben2 c-${c}">
    <div class="page-h"><div><div class="hero-date">${isCur ? 'Aktueller Block' : 'Block'} · ${wd(B.start)} – ${wd(B.end)}</div><h1>Üben · ${sheetName}</h1></div>
      <div class="right daynav">${B.prev ? `<a class="btn sm ghost" href="${blockLink(c, B.prev.end)}">←</a>` : ''}${isCur ? '' : `<a class="btn sm" href="#/ueben/${c}">Aktuell</a>`}${B.next ? `<a class="btn sm ghost" href="${blockLink(c, B.next.end)}">→</a>` : ''}</div></div>
    <div class="u-head">${courseSeg(c, 'ueben/' + B.end)}
      <div class="u-prog"><div class="prog"><i style="width:${real.length ? 100 * doneN / real.length : 0}%"></i></div><span class="small dim">${doneN}/${real.length}</span></div>
      <span class="u-due">⚑ ${sheetName} · ${wd(B.end)}${B.it.dueTime && B.it.dueTime !== '23:59' ? ' ' + B.it.dueTime : ''}</span>
    </div>
    ${rest}
    ${upcomingTests(7).filter(T => T.course === c).map(testBanner).join('')}
    <ol class="path">${steps.map((s, i) => isPh(s) ? phHTML(s) : stepHTML(s, num++, i === cur)).join('')}</ol>
    ${cur < 0 && real.length ? '<div class="u-done">Alles erledigt in diesem Block.</div>' : ''}
    ${praesHTML(B.W, c)}
  </div>`;
  bindPath(B, c);
  bindXrefs(app);
  const target = focus ? (document.getElementById('st-' + focus) || document.getElementById(focus)) : null;
  if (target) { target.open = true; setTimeout(() => target.scrollIntoView({block: 'start', behavior: 'smooth'}), 30); }
  else if (cur > 0) setTimeout(() => { const el = $$('.path > li')[cur]; el && el.scrollIntoView({block: 'center'}); }, 30);
  else window.scrollTo(0, 0);
}
const STEP_T = {leiterfehlt: 'Leiter', nach: 'Nachbereiten', nachfehlt: 'Nachbereiten', train: 'Einstieg', praesenz: 'Präsenz', mittel: 'Training', abgabe: 'Abgabe', tief: 'Vertiefung', fehlt: 'Abgabe'};
function buildPath(B, c) {
  const W = B.W, steps = [];
  // Nachbereiten: alle Vorlesungen, die in den Block fallen (Start-Tag inkl., Abgabetag exkl.), bis heute
  const from = B.start, to = iso(addDays(parse(B.end), -1));
  const lecSteps = [];
  for (let dd = parse(from); iso(dd) <= to && dd <= today(); dd = addDays(dd, 1)) {
    if (!inSemester(dd) || inBreak(dd)) continue;
    if (!P.timetable.some(x => x.course === c && x.type === 'Vorlesung' && x.day === WD[dd.getDay()])) continue;
    const l = lecByDate(c, iso(dd));
    lecSteps.push(l ? {type: 'nach', id: 'nach-' + l.id, lec: l, date: iso(dd)} : {type: 'nachfehlt', id: `nachfehlt-${c}-${iso(dd)}`, date: iso(dd), course: c});
  }
  allLecs(c).filter(l => l.date >= from && l.date <= to && !lecSteps.some(x => x.date === l.date)).forEach(l => lecSteps.push({type: 'nach', id: 'nach-' + l.id, lec: l, date: l.date}));
  lecSteps.sort((a, b) => a.date < b.date ? -1 : 1);
  const fresh = lecSteps;
  const L = W.ladders.map(id => D.ueb.ladders.find(x => x.id === id)).find(x => x && x.course === c);
  const lad = lv => L ? L.tasks.filter(t => lv.includes(t.level)).map(t => ({type: lv[0] >= 4 ? 'tief' : lv[0] >= 3 ? 'mittel' : 'train', id: t.id, t, ladder: L})) : [];
  if (!L) steps.push({type: 'leiterfehlt', id: `leiterfehlt-${c}-${B.end}`, title: 'Übungsleiter zu diesem Block'});
  steps.push(...lad([1, 2]));
  const sheetTasks = (type) => W.items.filter(i => i.course === c && i.type === type).flatMap(i => {
    const sh = D.ueb.sheets.find(s => s.id === i.sheet);
    if (!sh) return type === 'Abgabe' ? [{type: 'fehlt', id: `${i.sheet}-fehlt`, title: i.title, item: i}] : [];
    return sh.tasks.filter(t => type === 'Abgabe' ? t.typ !== 'Präsenz' : t.typ === 'Präsenz').map(t => ({type: type === 'Abgabe' ? 'abgabe' : 'praesenz', id: `${sh.id}-${t.nr}`, t, sheet: sh, item: i}));
  });
  steps.push(...lad([3]));
  steps.push(...sheetTasks('Abgabe'));
  steps.push(...lad([4]));
  // neue Vorlesungen dieser Woche dort einfügen, wo man gerade steht
  if (fresh.length) { let k = steps.findIndex(x => !stepDone(x)); if (k < 0) k = steps.length; steps.splice(k, 0, ...fresh); }
  return steps;
}
function praesHTML(W, c) {
  const it = W.items.find(i => i.course === c && i.type === 'Präsenz'); if (!it) return '';
  const sh = D.ueb.sheets.find(s => s.id === it.sheet);
  const tasks = sh ? sh.tasks.filter(t => t.typ === 'Präsenz') : [];
  return `<details class="praes"><summary><span class="stype t-praesenz">Präsenz</span><b>${esc(it.title)}</b><span class="dim small">${esc(it.where || '')} · ${fmtShort(parse(it.due))}</span></summary>
    ${tasks.length ? tasks.map(t => `<div class="pt"><div class="content"><b>${esc(t.nr)}: ${t.title}</b>${t.statement}</div></div>`).join('') : '<div class="nosheet">Blatt noch nicht da.</div>'}</details>`;
}
function uebProg(c, dIso) {
  if (!P.weeks.length) return '';
  const st = buildPath(blockOf(c, dIso ? parse(dIso).getTime() : Date.now()), c).filter(x => !isPh(x)); return `${st.filter(stepDone).length}/${st.length}`;
}
const isPh = s => s.type === 'nachfehlt' || s.type === 'leiterfehlt';
const stepDone = s => s.type === 'nach' ? !!S.lec[s.lec.id] : (s.type === 'nachfehlt' || s.type === 'leiterfehlt') ? false : isDone(s.id);
function needsFrom(html, c) {
  const refs = [...new Set([...String(html).matchAll(/data-ref="([^"]+)"/g)].map(m => m[1]))].filter(r => D.index[r]);
  return refs.map(r => `<a class="xref need" data-ref="${r}">${esc(D.index[r].label.replace('Definition', 'Def.').replace('Proposition', 'Prop.').replace('Korollar', 'Kor.'))} ${esc(r.split(':')[1])}</a>`).join('');
}
function phHTML(s) {
  if (s.type === 'leiterfehlt') return `<li class="ph"><span class="ph-t">Übungsleiter kommt mit dem neuen Blatt</span></li>`;
  const d = parse(s.date), n = photoCount(s.course, s.date);
  return `<li class="ph"><span class="ph-t">Vorlesung ${WDL[d.getDay()]} ${pad(d.getDate())}.${pad(d.getMonth() + 1)}.: ${n ? `${n} Fotos da, Skript folgt` : 'noch kein Skript'}</span>${n ? '' : '<a class="ph-a" href="#/hochladen">Fotos hochladen</a>'}</li>`;
}
function stepHTML(s, i, isCur) {
  const done = stepDone(s);
  const head = (title, sub) => `<summary><span class="sn">${done ? '✓' : i + 1}</span><span class="stype t-${s.type}">${STEP_T[s.type]}${s.t && s.t.level ? ' · L' + s.t.level : ''}</span><span class="sti">${title}</span>${sub ? `<span class="ssub">${sub}</span>` : ''}</summary>`;
  const chk = `<label class="sdone"><input type="checkbox" class="chk" data-step="${s.id}" ${done ? 'checked' : ''}> erledigt</label>`;
  let body = '';
  if (s.type === 'nach') {
    const l = s.lec;
    return `<li class="${done ? 'done' : ''} ${isCur ? 'cur' : ''} st-nach"><a class="nrow" href="${nachLink(l)}"><span class="sn">${done ? '✓' : i + 1}</span><span class="sti">Vorlesung nachbereiten</span><span class="ssub">${esc(l.day)} ${esc(l.dateLabel.slice(0, 6))}</span><span class="nr-go">→</span></a></li>`;
  } else if (s.type === 'nachfehlt') {
    const d = parse(s.date), n = photoCount(s.course, s.date);
    body = `${head(`Vorlesung ${WDL[d.getDay()]}, ${pad(d.getDate())}.${pad(d.getMonth() + 1)}.`, n ? `📷 ${n} Fotos da · Skript folgt` : 'noch keine Fotos')}<div class="sb"><div class="nosheet">${n ? 'Die Fotos sind da, das Skript kommt bald.' : 'Für diese Vorlesung sind noch keine Tafelfotos hochgeladen.'} Sobald das Skript da ist, steht hier der Stoff zum Nachbereiten.</div>${n ? '' : '<div class="reveal"><a class="btn sm" href="#/hochladen">Fotos hochladen →</a></div>'}</div>`;
  } else if (s.type === 'leiterfehlt') {
    body = `${head(esc(s.title), 'kommt mit dem Blatt')}<div class="sb"><div class="nosheet">Die Leiter zu diesem Block entsteht, sobald das neue Blatt da ist. Sie deckt dann den ganzen Stoff des Blatts ab. Bis dahin: Vorlesungen nachbereiten.</div></div>`;
  } else if (s.type === 'fehlt') {
    body = `${head(esc(s.title), '')}<div class="sb"><div class="nosheet">Das Blatt ist noch nicht da. Sobald es auf Moodle ist, kommen die Aufgaben hier rein.</div></div>`;
  } else if (s.ladder) {
    const t = s.t;
    const nd = needsFrom(t.statement + t.hint + t.solution, s.ladder.course);
    body = `${head(t.title, esc(stripTags(s.ladder.title)))}<div class="sb"><div class="content">${t.statement}</div>
      <div class="reveal">${nd ? '<button class="btn sm" data-rv="need">Du brauchst</button>' : ''}<button class="btn sm" data-rv="hint">Tipp</button><button class="btn sm" data-rv="sol">Lösung</button>${chk}</div>
      ${nd ? `<div class="rv need" hidden><div class="nl">Du brauchst</div><div class="needs">${nd}</div></div>` : ''}
      <div class="rv hint content" hidden><div class="nl">Tipp</div>${t.hint}</div><div class="rv sol content" hidden><div class="nl">Lösung</div>${t.solution}</div></div>`;
  } else {
    const t = s.t;
    const nd = needsFrom(t.needs + t.approach, s.item.course);
    body = `${head(`${esc(t.nr)}: ${t.title}`, esc(s.sheet.title) + (s.type === 'abgabe' ? ' · fällig ' + fmtShort(parse(s.item.due)) : ''))}<div class="sb"><div class="content">${t.statement}</div>
      <div class="reveal"><button class="btn sm" data-rv="need">Du brauchst</button><button class="btn sm" data-rv="hint">Ansatz</button><button class="btn sm" data-rv="sol">Stolperfalle</button>${chk}</div>
      <div class="rv need content" hidden><div class="nl">Du brauchst</div>${t.needs}${nd ? `<div class="needs">${nd}</div>` : ''}</div>
      <div class="rv hint content" hidden><div class="nl">Ansatz</div>${t.approach}</div><div class="rv warn content" hidden><div class="nl">Stolperfalle</div>${t.pitfall}</div></div>`;
  }
  return `<li class="${done ? 'done' : ''} ${isCur ? 'cur' : ''} st-${s.type}"><details id="st-${s.id}" ${isCur ? 'open' : ''}>${body}</details></li>`;
}
function bindPath(B, c) {
  const re = () => { const y = scrollY; viewUeben(B.end, c); scrollTo(0, y); };
  $$('[data-rv]').forEach(b => b.onclick = () => { const sb = b.closest('.sb'); const cls = b.dataset.rv === 'sol' ? (sb.querySelector('.rv.sol') ? 'sol' : 'warn') : b.dataset.rv; const box = sb.querySelector('.rv.' + cls); box.hidden = !box.hidden; b.classList.toggle('on', !box.hidden); });
  $$('[data-step]').forEach(cb => cb.onchange = () => { setDone(cb.dataset.step, cb.checked); re(); if (cb.checked) setTimeout(() => { const nx = $('.path > li.cur'); nx && nx.scrollIntoView({block: 'center', behavior: 'smooth'}); }, 60); });
  $$('[data-lecdone]').forEach(cb => cb.onchange = () => { markLec(cb.dataset.lecdone, cb.checked); re(); });
  const fillNach = det => { const box = $('.nach-body', det); if (!box || box.dataset.ok) return; const lid = box.dataset.lec; loadLec(lid).then(blocks => {
      const keep = blocks.filter(b => ['definition', 'satz', 'prop', 'lemma', 'korollar', 'bemerkung', 'notation'].includes(b.kind) && !(b.title || '').includes('Wiederholung'));
      box.innerHTML = keep.length ? keep.map(b => blockHTML(b, c)).join('') : '<p class="dim">Keine Definitionen oder Sätze in dieser Vorlesung.</p>'; box.dataset.ok = 1; bindXrefs(box); }); };
  $$('.path details').forEach(det => { if (det.open) fillNach(det); det.addEventListener('toggle', () => det.open && fillNach(det)); });
  $$('[data-card]').forEach(cb => cb.onchange = () => { setDone(cb.dataset.card, cb.checked); cb.closest('.mcard').classList.toggle('ok', cb.checked); const st = cb.closest('details'); const all = $$('[data-card]', st); const n = all.filter(x => x.checked).length; $('.ssub', st).textContent = `${n}/${all.length} sitzen`; if (n === all.length) re(); });
  $$('[data-flip]').forEach(b => b.onclick = () => {
    const [lec, , bid] = b.dataset.flip.split('|'); const card = b.closest('.mcard'); const box = $('.mc-b', card);
    if (!box.hidden) { box.hidden = true; b.textContent = 'Aufdecken'; return; }
    loadLec(lec).then(blocks => { const bl = blocks.find(x => x.id === bid); box.innerHTML = bl ? bl.html : '<span class="dim">nicht gefunden</span>'; box.hidden = false; b.textContent = 'Verdecken'; bindXrefs(box); });
  });
}

/* ================= EiP ================= */
const EIP_TAG = {start: ['Start', 'start'], neu: ['Neu für dich', 'neu'], wichtig: ['Klausurwichtig', 'wichtig'], ueberfliegen: ['Kurz überfliegen', 'skim'], aufgaben: ['Üben', 'auf']};
let EIP_P = null;
function loadEip() {
  if (window.EIP) return Promise.resolve(window.EIP);
  if (!EIP_P) EIP_P = new Promise((res, rej) => { const sc = document.createElement('script'); sc.src = 'data/eip.js?v=' + (D.built || Date.now()); sc.onload = () => res(window.EIP); sc.onerror = rej; document.head.appendChild(sc); });
  return EIP_P;
}
function viewEip(sid) {
  app.innerHTML = '<div class="empty">Lade EiP …</div>';
  loadEip().then(E => {
    const T = (D.events || P.events || []).find(e => e.course === 'eip');
    const dn = E.filter(x => isDone('eip-' + x.id)).length;
    const days = T ? Math.round((parse(T.date) - today()) / 864e5) : null;
    app.innerHTML = `<div class="eip c-eip">
      <div class="eip-seg">${courseSeg('eip', 'skript', true)}</div>
      <div class="page-h"><div><div class="hero-date">Einführung in die Programmierung · Prof. Schömer</div><h1>EiP</h1></div></div>
      ${T && days >= 0 ? `<div class="eip-banner"><span class="eb-i">⚑</span><div><b>Zwischenklausur</b><div class="small dim">${fmtShort(parse(T.date))} · ${T.start} s.t. · ${esc(T.room)} · ${days === 0 ? 'heute' : days === 1 ? 'morgen' : 'in ' + days + ' Tagen'}</div></div><span class="small dim" style="margin-left:auto">${dn}/${E.length} Abschnitte</span></div>` : ''}
      <div class="u-prog"><div class="prog"><i style="width:${100 * dn / E.length}%"></i></div><span class="small dim">${dn}/${E.length}</span></div>
      ${E.map((x, i) => `<details class="eip-sec ${isDone('eip-' + x.id) ? 'done' : ''}" id="eip-${x.id}" ${sid === x.id ? 'open' : ''}>
        <summary><span class="et-n">${isDone('eip-' + x.id) ? '✓' : i}</span><span class="es-t">${esc(x.title)}</span><span class="etag t-${EIP_TAG[x.tag][1]}">${EIP_TAG[x.tag][0]}</span></summary>
        <div class="eip-body content">${x.html}
          <label class="sdone big"><input type="checkbox" class="chk" data-eip="${x.id}" ${isDone('eip-' + x.id) ? 'checked' : ''}> durchgearbeitet</label></div></details>`).join('')}
    </div>`;
    $$('[data-eip]').forEach(cb => cb.onchange = () => { setDone('eip-' + cb.dataset.eip, cb.checked); const y = scrollY; viewEip(cb.checked ? (E[E.findIndex(x => x.id === cb.dataset.eip) + 1] || {}).id : cb.dataset.eip); if (!cb.checked) scrollTo(0, y); });
    if (sid) setTimeout(() => { const el = document.getElementById('eip-' + sid); el && el.scrollIntoView({block: 'start', behavior: 'smooth'}); }, 30); else scrollTo(0, 0);
  }).catch(() => { app.innerHTML = '<div class="empty">EiP-Daten konnten nicht geladen werden.</div>'; });
}

/* ================= Testvorbereitung ================= */
const testIds = T => [...T.topics.flatMap(x => [`${T.id}-${x.id}-lesson`, `${T.id}-${x.id}-must`, ...x.tasks.map(k => k.id)]), ...T.probe.tasks.map(k => k.id)];
const testProg = T => { const ids = testIds(T); return [ids.filter(isDone).length, ids.length]; };
const upcomingTests = (n = 7) => (D.tests || []).filter(T => { const dd = (parse(T.date) - today()) / 864e5; return dd >= 0 && (dd <= n || (T.days && T.days.length && iso(today()) >= T.days[0].date)); });
function testBanner(T) {
  const [dn, tot] = testProg(T); const dd = Math.round((parse(T.date) - today()) / 864e5);
  return `<a class="tbanner c-${T.course}" href="#/test/${T.id}"><span class="tb-i">⚑</span><div><b>${esc(courseShort(T.course))} ${esc(T.title)}</b><div class="small">${fmtShort(parse(T.date))} · ${T.time} s.t. · ${esc(T.room)} · ${dd === 0 ? 'heute' : dd === 1 ? 'morgen' : 'in ' + dd + ' Tagen'}</div></div><span class="tb-p">${dn}/${tot}</span><span class="tb-go">Vorbereitung →</span></a>`;
}
let probeTimer = null;
function viewTest(id) {
  const T = (D.tests || []).find(x => x.id === id); if (!T) { location.hash = '#/heute'; return; }
  const c = T.course, top = Object.fromEntries(T.topics.map(x => [x.id, x]));
  const [dn, tot] = testProg(T), ti = iso(today());
  let n = 0, curSet = false;
  const step = (sid, title, kind, inner, sub = '') => {
    const done = isDone(sid); const cur = !done && !curSet; if (cur) curSet = true; n++;
    return `<li class="${done ? 'done' : ''} ${cur ? 'cur' : ''}"><details id="st-${sid}" ${cur ? 'open' : ''}><summary><span class="sn">${done ? '✓' : n}</span><span class="stype t-${kind === 'Können' ? 'nach' : kind === 'Probetest' ? 'abgabe' : 'mittel'}">${esc(kind)}</span><span class="sti">${title}</span>${sub ? `<span class="ssub">${sub}</span>` : ''}</summary><div class="sb">${inner}</div></details></li>`;
  };
  const chk = sid => `<label class="sdone"><input type="checkbox" class="chk" data-step="${sid}" ${isDone(sid) ? 'checked' : ''}> erledigt</label>`;
  const taskStep = (k) => step(k.id, esc(k.title), k.kind, `<div class="content">${k.statement}</div><div class="reveal"><button class="btn sm" data-rv="sol">Lösung</button>${chk(k.id)}</div><div class="rv sol content" hidden><div class="nl">Lösung</div>${k.solution}</div>`);
  const topicSteps = x => {
    const secs = x.secs.map(sid => { const sec = D.topics[c].find(y => y.id === sid); return sec ? `<a class="btn sm ghost" href="#/skript/${c}/${sid}">${esc(secLabel(sec))}</a>` : ''; }).join('');
    const lecs = [...new Set(x.secs.flatMap(sid => { const sec = D.topics[c].find(y => y.id === sid); return sec ? sec.parts.map(p => p.lec) : []; }))].map(lecById).filter(l => l && l.nach);
    const nachL = lecs.map(l => `<a class="btn sm ghost" href="#/nach/${l.id}">Nachbereiten ${esc(l.day)} ${esc(l.dateLabel.slice(0, 6))}</a>`).join('');
    const mid = `${T.id}-${x.id}-must`, lid = `${T.id}-${x.id}-lesson`;
    const ldone = isDone(lid), lcur = !ldone && !curSet; if (lcur) curSet = true; n++;
    const lrow = `<li class="st-nach ${ldone ? 'done' : ''} ${lcur ? 'cur' : ''}"><a class="nrow" href="#/lektion/${T.id}/${x.id}"><span class="sn">${ldone ? '✓' : n}</span><span class="stype t-nach">Lektion</span><span class="sti">${esc(x.title)}</span><span class="nr-go">→</span></a></li>`;
    return lrow + step(mid, 'Kannst du das? Selbst-Check', 'Können', `<div class="content">${x.must}</div><div class="reveal">${secs}${nachL}${chk(mid)}</div>`) + x.tasks.map(taskStep).join('')
  };
  const days = T.days.map(d => {
    const dt = parse(d.date), isT = d.date === ti, past = d.date < ti;
    const body = d.topics.map(tid => tid === 'probe'
      ? T.probe.tasks.map(k => step(k.id, esc(k.title), 'Probetest', `<div class="content">${k.statement}</div><div class="reveal"><button class="btn sm" data-rv="sol">Lösung</button>${chk(k.id)}</div><div class="rv sol content" hidden><div class="nl">Lösung</div>${k.solution}</div>`)).join('')
      : topicSteps(top[tid])).join('');
    const names = d.topics.map(tid => tid === 'probe' ? 'Probetest + Merkblatt' : top[tid].title).join(' · ');
    return `<section class="tday ${isT ? 'today' : ''} ${past ? 'past' : ''}"><h2><span class="td-d">${fmtShort(dt)}${isT ? ' · heute' : ''}</span>${esc(names)}</h2>
      ${d.topics.includes('probe') ? `<div class="probe-bar"><span>Probetest unter Testbedingungen: ${T.probe.minutes} Minuten, ohne Skript.</span><button class="btn sm" id="probeStart">⏱ ${T.probe.minutes}:00 starten</button></div>` : ''}
      <ol class="path">${body}</ol></section>`;
  }).join('');
  const dd = Math.round((parse(T.date) - today()) / 864e5);
  app.innerHTML = `<div class="testpage ueben2 c-${c}">
    <a class="back" href="#/ueben/${c}">← Üben</a>
    <div class="page-h"><div><div class="hero-date">${chip(c)} ${fmtShort(parse(T.date))} · ${T.time} s.t. · ${esc(T.room)}</div><h1>${esc(T.title)}</h1></div>
      <div class="right"><div class="t-count"><b>${dd === 0 ? 'Heute' : dd < 0 ? 'vorbei' : dd}</b>${dd > 0 ? `<span>${dd === 1 ? 'Tag' : 'Tage'}</span>` : ''}</div></div></div>
    <div class="u-head"><div class="u-prog"><div class="prog"><i style="width:${tot ? 100 * dn / tot : 0}%"></i></div><span class="small dim">${dn}/${tot}</span></div></div>
    <details class="t-scope small"><summary>Stoff, Plan und Hinweise</summary>${T.scope}</details>
    ${days}
    <section class="tday"><h2><span class="td-d">Zum Schluss</span>Merkblatt</h2><div class="card merk content">${T.merk}</div></section>
  </div>`;
  const re = () => { const y = scrollY; viewTest(id); scrollTo(0, y); };
  $$('[data-rv]').forEach(b => b.onclick = () => { const box = b.closest('.sb').querySelector('.rv.sol'); box.hidden = !box.hidden; b.classList.toggle('on', !box.hidden); });
  $$('[data-step]').forEach(cb => cb.onchange = () => { setDone(cb.dataset.step, cb.checked); re(); });
  bindXrefs(app);
  const pb = $('#probeStart');
  if (pb) pb.onclick = () => {
    if (probeTimer) { clearInterval(probeTimer); probeTimer = null; pb.textContent = `⏱ ${T.probe.minutes}:00 starten`; return; }
    let left = T.probe.minutes * 60; const tick = () => { pb.textContent = `⏱ ${Math.floor(left / 60)}:${pad(left % 60)} · stoppen`; if (left-- <= 0) { clearInterval(probeTimer); probeTimer = null; pb.textContent = 'Zeit um!'; } };
    tick(); probeTimer = setInterval(() => { if (!document.body.contains(pb)) { clearInterval(probeTimer); probeTimer = null; return; } tick(); }, 1000);
  };
  const cur = $('.testpage li.cur'); if (cur) setTimeout(() => cur.scrollIntoView({block: 'center'}), 30); else window.scrollTo(0, 0);
}

function viewLesson(tid, topId) {
  const T = (D.tests || []).find(x => x.id === tid); if (!T) { location.hash = '#/heute'; return; }
  const k = T.topics.findIndex(x => x.id === topId); if (k < 0) { location.hash = '#/test/' + tid; return; }
  const x = T.topics[k], c = T.course, nx = T.topics[k + 1], lid = `${T.id}-${x.id}-lesson`;
  app.innerHTML = `<div class="nachpage c-${c}">
    <a class="back" href="#/test/${T.id}">← ${esc(T.title)}</a>
    <div class="nach-h">${chip(c)}<span class="dim">${esc(T.title)} · Lektion ${k + 1} von ${T.topics.length}</span></div>
    <h1>${esc(x.title)}</h1>
    <div class="content nach-content" id="nachC"><div class="loading">Lade …</div></div>
    <div class="nach-foot"><label class="sdone big"><input type="checkbox" class="chk" id="lesDone" ${isDone(lid) ? 'checked' : ''}> durchgearbeitet</label>
      <a class="btn ghost" href="#/test/${T.id}">Zu den Aufgaben</a>${nx ? `<a class="btn" href="#/lektion/${T.id}/${nx.id}">Nächste Lektion: ${esc(nx.title)} →</a>` : ''}</div></div>`;
  $('#lesDone').onchange = e => setDone(lid, e.target.checked);
  loadNach(x.lesson).then(bl => { const box = $('#nachC'); if (!box) return; box.innerHTML = bl.map(b => blockHTML(b, c)).join(''); bindXrefs(box); })
    .catch(() => { const box = $('#nachC'); if (box) box.innerHTML = '<div class="nosheet">Lektion konnte nicht geladen werden.</div>'; });
  window.scrollTo(0, 0);
}

/* ================= Vorlesung nachbereiten ================= */
function viewNach(lid) {
  const l = lecById(lid); if (!l) { location.hash = '#/ueben'; return; }
  const c = l.course, bl = lecBlockLink(l);
  const foot = () => `<div class="nach-foot"><a class="btn ghost" href="${lecLink(l)}">Im Skript nachlesen</a><label class="sdone big"><input type="checkbox" class="chk" id="nachDone" ${S.lec[l.id] ? 'checked' : ''}> nachgearbeitet</label><a class="btn" href="${bl}">Zurück zum Lernpfad →</a></div>`;
  app.innerHTML = `<div class="nachpage c-${c}">
    <a class="back" href="${bl}">← Lernpfad</a>
    <div class="nach-h">${chip(c)}<span class="dim">Vorlesung ${esc(l.dayLong)}, ${esc(l.dateLabel)} · Woche ${l.week}</span></div>
    <h1>Vorlesung nachbereiten</h1>
    <div class="nach-topics">${l.topics}</div>
    <div class="content nach-content" id="nachC">${l.nach ? '<div class="loading">Lade …</div>' : ''}</div>
    ${foot()}</div>`;
  const bindDone = () => { const cb = $('#nachDone'); if (cb) cb.onchange = () => markLec(l.id, cb.checked); };
  bindDone();
  if (!l.nach) { $('#nachC').innerHTML = `<div class="nosheet">Für diese Vorlesung gibt es noch keine ausführliche Nachbereitung. Im Skript steht der Stoff mit Beweisen.</div>`; return; }
  loadNach(lid).then(bl => { const box = $('#nachC'); if (!box) return; box.innerHTML = bl.map(b => blockHTML(b, c)).join(''); bindXrefs(box); });
  window.scrollTo(0, 0);
}

/* ================= Tafelfotos hochladen ================= */
let PHOTOS = [];
const photoCount = (c, dIso) => PHOTOS.filter(p => p.course === c && p.day === dIso).length;
async function loadPhotos() {
  const sy = window.__sync; const A = sy && await sy.auth(); if (!A) return;
  const r = await fetch(`${sy.url}/rest/v1/photos?select=id,day,course,synced,created_at&order=day.desc&limit=1000`, {headers: {apikey: sy.key, Authorization: 'Bearer ' + A.access_token}});
  if (r.ok) PHOTOS = await r.json();
}
function exifDate(buf) {
  try {
    const v = new DataView(buf); if (v.getUint16(0) !== 0xFFD8) return null;
    let o = 2;
    while (o < v.byteLength - 4) {
      const m = v.getUint16(o), len = v.getUint16(o + 2);
      if (m === 0xFFE1 && v.getUint32(o + 4) === 0x45786966) {
        const t = o + 10, le = v.getUint16(t) === 0x4949;
        const u16 = x => v.getUint16(x, le), u32 = x => v.getUint32(x, le);
        const ifd = (start, want) => { const n = u16(start); for (let i = 0; i < n; i++) { const e = start + 2 + i * 12; if (u16(e) === want) return u32(e + 8); } return null; };
        const ifd0 = t + u32(t + 4); const exif = ifd(ifd0, 0x8769);
        const off = (exif != null ? ifd(t + exif, 0x9003) : null) ?? ifd(ifd0, 0x0132);
        if (off == null) return null;
        let str = ''; for (let i = 0; i < 19; i++) str += String.fromCharCode(v.getUint8(t + off + i));
        const m2 = str.match(/(\d{4}):(\d\d):(\d\d) (\d\d):(\d\d):(\d\d)/); if (!m2) return null;
        return new Date(+m2[1], m2[2] - 1, +m2[3], +m2[4], +m2[5], +m2[6]);
      }
      if ((m & 0xFF00) !== 0xFF00) break; o += 2 + len;
    }
  } catch (e) {}
  return null;
}
function guessCourse(dt) {
  const wd = WD[dt.getDay()], mins = dt.getHours() * 60 + dt.getMinutes();
  const s = P.timetable.find(x => x.day === wd && mins >= toMin(x.start) - 20 && mins <= toMin(x.end) + 30);
  if (s && s.course !== 'eip') return s.course;
  if (wd === 'Mo') return 'lag'; if (wd === 'Di') return 'ana'; if (wd === 'Fr') return mins < 12 * 60 ? 'ana' : 'lag';
  return s ? s.course : 'sonst';
}
async function shrink(file) {
  const bmp = await createImageBitmap(file, {imageOrientation: 'from-image'});
  const k = Math.min(1, 2200 / Math.max(bmp.width, bmp.height));
  const c = document.createElement('canvas'); c.width = Math.round(bmp.width * k); c.height = Math.round(bmp.height * k);
  c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height);
  return new Promise(res => c.toBlob(res, 'image/jpeg', 0.82));
}
let QUEUE = [];
async function viewUpload() {
  const sy = window.__sync; const A = sy && await sy.auth();
  if (!A) { app.innerHTML = `<div class="page-h"><div><h1>Tafelfotos</h1></div></div><div class="card"><p>Zum Hochladen bitte anmelden.</p><button class="btn" onclick="document.getElementById('menuBtn').click()">Anmelden</button></div>`; return; }
  await loadPhotos();
  const pending = {}; PHOTOS.filter(p => !p.synced).forEach(p => { const k = p.day + '|' + p.course; pending[k] = (pending[k] || 0) + 1; });
  const done = {}; PHOTOS.filter(p => p.synced).forEach(p => { const k = p.day + '|' + p.course; done[k] = (done[k] || 0) + 1; });
  const row = (k, n, st) => { const [d, c] = k.split('|'); const l = lecByDate(c, d); return `<div class="up-row c-${c}">${chip(c === 'sonst' ? 'all' : c)}<span>${fmtShort(parse(d))}</span><span class="dim">${n} Foto${n === 1 ? '' : 's'}</span><span class="st">${l ? `<a href="${lecLink(l)}">Skript ✓</a>` : st}</span></div>`; };
  app.innerHTML = `<div class="upload">
    <div class="page-h"><div><h1>Tafelfotos</h1></div></div>
    <label class="drop" id="drop"><input type="file" id="upIn" accept="image/*" multiple hidden><svg viewBox="0 0 24 24"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg><b>Fotos auswählen</b><span class="dim small">oder hierher ziehen</span></label>
    <div id="queue"></div>
    <h2 class="wk-sec">Hochgeladen, Skript folgt</h2>
    ${Object.keys(pending).length ? Object.entries(pending).map(([k, n]) => row(k, n, '<span class="dim">wartet</span>')).join('') : '<div class="empty">Nichts offen.</div>'}
    ${Object.keys(done).length ? `<h2 class="wk-sec">Archiv</h2>${Object.entries(done).slice(0, 20).map(([k, n]) => row(k, n, '<span class="dim">abgeholt</span>')).join('')}` : ''}
  </div>`;
  const add = async files => {
    for (const f of files) {
      if (!f.type.startsWith('image/') && !/\.(heic|heif)$/i.test(f.name)) continue;
      const head = await f.slice(0, 256 * 1024).arrayBuffer();
      const dt = exifDate(head) || new Date(f.lastModified);
      QUEUE.push({f, dt, course: guessCourse(dt), url: URL.createObjectURL(f), state: ''});
    }
    QUEUE.sort((a, b) => a.dt - b.dt); drawQ();
  };
  $('#upIn').onchange = e => add([...e.target.files]);
  const dz = $('#drop');
  dz.ondragover = e => { e.preventDefault(); dz.classList.add('over'); };
  dz.ondragleave = () => dz.classList.remove('over');
  dz.ondrop = e => { e.preventDefault(); dz.classList.remove('over'); add([...e.dataTransfer.files]); };
  drawQ();
}
function drawQ() {
  const q = $('#queue'); if (!q) return;
  if (!QUEUE.length) { q.innerHTML = ''; return; }
  const opts = c => [['ana', 'Ana'], ['lag', 'LAG'], ['eip', 'EiP'], ['sonst', 'Sonstiges']].map(([v, n]) => `<option value="${v}" ${v === c ? 'selected' : ''}>${n}</option>`).join('');
  q.innerHTML = `<div class="qgrid">${QUEUE.map((x, i) => `<div class="qi c-${x.course === 'sonst' ? 'all' : x.course} ${x.state}">
      <img src="${x.url}" alt="" loading="lazy"><div class="qm"><span>${fmtShort(x.dt)} ${hm(x.dt.getHours() * 60 + x.dt.getMinutes())}</span>
      <select data-i="${i}">${opts(x.course)}</select>${x.state ? `<span class="qs">${x.state === 'ok' ? '✓' : x.state === 'err' ? '✕ ' + esc(x.err || '') : '…'}</span>` : `<button class="qx" data-x="${i}">×</button>`}</div></div>`).join('')}</div>
    <div class="btn-row" style="margin:14px 0 6px"><button class="btn" id="upGo">${QUEUE.filter(x => x.state !== 'ok').length} Fotos hochladen</button><button class="btn ghost" id="upClr">Leeren</button><span class="dim small" id="upMsg"></span></div>`;
  $$('select[data-i]', q).forEach(s => s.onchange = () => { QUEUE[+s.dataset.i].course = s.value; drawQ(); });
  $$('[data-x]', q).forEach(b => b.onclick = () => { QUEUE.splice(+b.dataset.x, 1); drawQ(); });
  $('#upClr').onclick = () => { QUEUE = []; drawQ(); };
  $('#upGo').onclick = uploadAll;
}
async function uploadAll() {
  const sy = window.__sync; const A = await sy.auth(); if (!A) return toast('Bitte erneut anmelden');
  $('#upGo').disabled = true;
  let ok = 0;
  for (const x of QUEUE) {
    if (x.state === 'ok') continue;
    x.state = 'busy'; drawQ(); $('#upGo').disabled = true;
    try {
      const blob = await shrink(x.f);
      const d = x.dt, day = iso(d), stamp = `${iso(d).replace(/-/g, '')}_${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}`;
      const path = `${A.uid}/${day}_${x.course}/${stamp}_${Math.random().toString(36).slice(2, 6)}.jpg`;
      const h = {apikey: sy.key, Authorization: 'Bearer ' + A.access_token};
      let r = await fetch(`${sy.url}/storage/v1/object/tafel/${path}`, {method: 'POST', headers: {...h, 'Content-Type': 'image/jpeg', 'x-upsert': 'false'}, body: blob});
      if (!r.ok) throw new Error((await r.json().catch(() => ({}))).message || 'Upload ' + r.status);
      r = await fetch(`${sy.url}/rest/v1/photos`, {method: 'POST', headers: {...h, 'Content-Type': 'application/json', Prefer: 'return=minimal'}, body: JSON.stringify({path, taken_at: d.toISOString(), day, course: x.course, bytes: blob.size})});
      if (!r.ok) throw new Error('Eintrag ' + r.status);
      x.state = 'ok'; ok++;
    } catch (e) { x.state = 'err'; x.err = /createImageBitmap|decode|source/i.test(String(e)) ? 'Format nicht lesbar (HEIC?)' : e.message; }
    drawQ();
  }
  toast(`${ok} Foto${ok === 1 ? '' : 's'} hochgeladen`);
  if (QUEUE.every(x => x.state === 'ok')) { QUEUE = []; viewUpload(); }
}

/* ================= Suche ================= */
const ov = $('#searchOv'), si = $('#searchInput'), sr = $('#searchRes');
let sel = 0, hits = [];
function openSearch() { ov.hidden = false; si.value = ''; sr.innerHTML = '<div class="sr"><div class="s">Begriff oder Nummer, z. B. „2.17“ oder „Dimension“.</div></div>'; si.focus(); }
function closeSearch() { ov.hidden = true; }
$('#searchBtn').onclick = openSearch;
ov.onclick = e => { if (e.target === ov) closeSearch(); };
const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
si.oninput = () => {
  const q = norm(si.value.trim()); if (!q) { sr.innerHTML = ''; return; }
  const ws = q.split(/\s+/);
  hits = [];
  for (const [lid, bid, label, nr, title, text] of D.search) {
    const hay = norm(`${label} ${nr} ${title} ${text}`);
    if (!ws.every(w => hay.includes(w))) continue;
    let score = 0; if (nr && ws.includes(norm(nr))) score += 10; if (label && label !== 'Beweis') score += 3; if (ws.every(w => norm(title).includes(w))) score += 8; if (['Definition', 'Satz', 'Proposition', 'Lemma', 'Korollar'].includes(label)) score += 2;
    hits.push({lid, bid, label, nr, title, text, score});
  }
  hits.sort((a, b) => b.score - a.score); hits = hits.slice(0, 40); sel = 0;
  const mark = s => { let r = esc(s); ws.forEach(w => { if (w.length > 1) r = r.replace(new RegExp(w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'ig'), m => `<mark>${m}</mark>`); }); return r; };
  const snip = t => { const i = norm(t).indexOf(ws[0]); const a = Math.max(0, i - 60); return (a ? '…' : '') + t.slice(a, a + 180); };
  sr.innerHTML = hits.length ? hits.map((h, k) => { const l = lecById(h.lid); const s = secById(D.blockSec[h.bid]);
    return `<a class="sr ${k === 0 ? 'sel' : ''}" href="#/skript/${l.course}/${D.blockSec[h.bid]}/${h.bid}"><div class="h">${chip(l.course)}<b>${esc(h.label || 'Text')} ${esc(h.nr)}</b>${h.title ? `<span>${mark(h.title)}</span>` : ''}<span style="margin-left:auto">${s ? esc(secLabel(s)) : ''}</span></div><div class="s">${mark(snip(h.text))}</div></a>`; }).join('')
    : '<div class="sr"><div class="s">Keine Treffer.</div></div>';
  $$('.sr', sr).forEach(a => a.onclick = closeSearch);
};
si.onkeydown = e => {
  const items = $$('a.sr', sr);
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length; items.forEach((x, k) => x.classList.toggle('sel', k === sel)); items[sel] && items[sel].scrollIntoView({block: 'nearest'}); }
  if (e.key === 'Enter' && items[sel]) { location.hash = items[sel].getAttribute('href'); closeSearch(); }
};
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') { endDrag(); closeSearch(); $('#menuOv').hidden = true; hidePop(); selected = null; $$('.sel').forEach(x => x.classList.remove('sel')); }
  if (e.key === '/' && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); openSearch(); }
  if ((e.metaKey || e.ctrlKey) && e.key === 'k') { e.preventDefault(); openSearch(); }
});

/* ================= Menü ================= */
$('#menuBtn').onclick = () => { $('#menuOv').hidden = false; $('#builtInfo').textContent = `Inhalte zuletzt aktualisiert: ${D.built}`; window.__sync && window.__sync.paint(); };
$('#menuClose').onclick = () => $('#menuOv').hidden = true;
$('#menuOv').onclick = e => { if (e.target.id === 'menuOv') $('#menuOv').hidden = true; };
$('#expBtn').onclick = () => { const b = new Blob([JSON.stringify(S, null, 1)], {type: 'application/json'}); const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = `studium-fortschritt-${iso(today())}.json`; a.click(); };
$('#impFile').onchange = e => { const f = e.target.files[0]; if (!f) return; f.text().then(t => { try { const x = JSON.parse(t); ['done', 'lec', 'place', 'custom'].forEach(k => S[k] = {...S[k], ...(x[k] || {})}); save(); toast('Fortschritt importiert'); route(); } catch (er) { toast('Datei ungültig'); } }); };
function toast(t) { const el = $('#toast'); el.textContent = t; el.hidden = false; clearTimeout(el._t); el._t = setTimeout(() => el.hidden = true, 2000); }
document.addEventListener('click', e => { const nl = e.target.closest('.side-note .nl'); if (nl) nl.parentElement.classList.toggle('collapsed'); });
window.addEventListener('resize', () => { clearTimeout(window._rz); window._rz = setTimeout(() => { if (/^#\/(heute|woche)/.test(location.hash) || !location.hash) route(); }, 250); });

/* ================= Sync (Supabase) ================= */
(() => {
  const URL_ = 'https://dzmwhyzqtonyaznwehzv.supabase.co';
  const KEY_ = 'sb_publishable_CsBQ2x9r0vMq6o5Cxefo6Q_d5bB9MxO';
  const AK = 'studium.auth.v1';
  let A = null; try { A = JSON.parse(localStorage.getItem(AK) || 'null'); } catch (e) {}
  let timer = null, last = null, busy = false;
  const setA = a => { A = a; if (a) localStorage.setItem(AK, JSON.stringify(a)); else localStorage.removeItem(AK); paint(); };
  const hdr = (extra = {}) => ({apikey: KEY_, 'Content-Type': 'application/json', ...(A ? {Authorization: 'Bearer ' + A.access_token} : {}), ...extra});
  async function auth(path, body) {
    const r = await fetch(`${URL_}/auth/v1/${path}`, {method: 'POST', headers: {apikey: KEY_, 'Content-Type': 'application/json'}, body: JSON.stringify(body)});
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.msg || j.error_description || j.message || ('Fehler ' + r.status));
    return j;
  }
  const keep = j => ({access_token: j.access_token, refresh_token: j.refresh_token, expires_at: Date.now() + (j.expires_in || 3600) * 1000, email: (j.user || {}).email || (A || {}).email, uid: (j.user || {}).id || (A || {}).uid});
  async function fresh() {
    if (!A) return false;
    if (Date.now() < A.expires_at - 60000) return true;
    try { setA(keep(await auth('token?grant_type=refresh_token', {refresh_token: A.refresh_token}))); return true; }
    catch (e) { setA(null); return false; }
  }
  async function pull(force) {
    if (!(await fresh())) return;
    const r = await fetch(`${URL_}/rest/v1/progress?select=data,updated_at`, {headers: hdr()});
    if (!r.ok) return;
    const rows = await r.json(); last = Date.now(); paint();
    const empty = x => !x || ['done', 'lec', 'place', 'custom'].every(k => !x[k] || !Object.keys(x[k]).length);
    if (!rows.length) { if (!empty(S)) push(); return; }
    const remote = rows[0].data || {};
    const rAt = remote.savedAt || 0, base = S.lastSync || 0;
    const localChanged = (S.savedAt || 0) > base && !empty(S);
    const remoteChanged = rAt > base && !empty(remote);
    const take = () => { ['done', 'lec', 'place', 'custom'].forEach(k => S[k] = remote[k] || {}); S.savedAt = rAt; S.lastSync = rAt; lastSig = dataSig(); try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} if (!drag) route(); };
    if (empty(remote) && !empty(S)) { push(); return; }              // Server leer (z. B. nach Fehler): lokalen Stand retten
    if (remoteChanged && !localChanged) { if (rAt !== S.savedAt) take(); else S.lastSync = rAt; return; }
    if (localChanged && !remoteChanged) { push(); return; }
    if (localChanged && remoteChanged) {                              // beide geändert: zusammenführen
      ['done', 'lec'].forEach(k => S[k] = {...(remote[k] || {}), ...S[k]});
      ['place', 'custom'].forEach(k => S[k] = {...S[k], ...(remote[k] || {})});
      S.savedAt = Date.now(); lastSig = dataSig(); try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {}
      push(); if (!drag) route(); return;
    }
  }
  async function push() {
    if (busy || !(await fresh())) return;
    if (['done', 'lec', 'place', 'custom'].every(k => !Object.keys(S[k] || {}).length) && !(S.lastSync)) return;
    busy = true;
    try {
      const data = {done: S.done, lec: S.lec, place: S.place, custom: S.custom, savedAt: S.savedAt || Date.now()};
      const r = await fetch(`${URL_}/rest/v1/progress?on_conflict=user_id`, {method: 'POST', headers: hdr({Prefer: 'resolution=merge-duplicates,return=minimal'}), body: JSON.stringify({user_id: A.uid, data, updated_at: new Date().toISOString()})});
      if (r.ok) { last = Date.now(); S.lastSync = data.savedAt; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} paint(); }
    } finally { busy = false; }
  }
  function paint() {
    const st = $('#syncState'); if (!st) return;
    if (A) { st.innerHTML = `Angemeldet als <b>${esc(A.email || '')}</b>${last ? ` · synchronisiert ${new Date(last).toLocaleTimeString('de-DE', {hour: '2-digit', minute: '2-digit'})}` : ''}`; $('#loginForm').hidden = true; $('#logoutBtn').hidden = false; }
    else { st.textContent = 'Nicht angemeldet: Fortschritt nur auf diesem Gerät.'; $('#loginForm').hidden = false; $('#logoutBtn').hidden = true; }
    $('#syncDot').classList.toggle('on', !!A);
  }
  window.__sync = { schedule() { if (!A) return; clearTimeout(timer); timer = setTimeout(push, 1200); }, paint,
    async auth() { return (await fresh()) ? A : null; }, url: URL_, key: KEY_ };
  document.addEventListener('submit', async e => {
    if (e.target.id !== 'loginForm') return; e.preventDefault();
    const email = $('#lgMail').value.trim(), password = $('#lgPw').value, mode = e.submitter && e.submitter.dataset.mode;
    const msg = $('#lgMsg'); msg.textContent = '…';
    try {
      if (mode === 'signup') { const j = await auth('signup', {email, password}); if (j.access_token) { setA(keep(j)); await pull(); msg.textContent = ''; } else msg.textContent = 'Fast fertig: Bestätige die E-Mail, dann hier anmelden.'; }
      else { setA(keep(await auth('token?grant_type=password', {email, password}))); msg.textContent = ''; await pull(); toast('Angemeldet, Fortschritt wird synchronisiert'); }
    } catch (er) { msg.textContent = er.message; }
  });
  document.addEventListener('click', e => { if (e.target.id === 'logoutBtn') { setA(null); toast('Abgemeldet'); } });
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') pull(); });
  paint(); pull();
  setInterval(() => { if (document.visibilityState === 'visible') pull(); }, 60000);
})();

route();
loadPhotos().then(() => { if (PHOTOS.length && /^#\/(heute|woche)?/.test(location.hash || '#/heute')) route(); });
})();
