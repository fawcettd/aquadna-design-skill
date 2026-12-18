/* Reel player: mounts the mock screens, then runs a timeline.
   Each .scene has data-dur (seconds). Each [data-at] element inside it
   gets the class "on" when the scene time reaches data-at (ms). */
{
const U = window.UI;
const $ = id => document.getElementById(id);
const put = (id, html) => { const e = $(id); if (e) e.innerHTML = html; };

/* a part of a screen, cut out and scaled */
const crop = (html, x, y, w, h, s, over = '') => `<div class="frame" style="width:${w * s}px;height:${h * s}px">
  <div class="sc" style="transform:scale(${s}) translate(${-x}px,${-y}px)">${html}${over}</div></div>`;
/* a component at native width, scaled */
const box = (html, w, h, s, frame = false) => `<div${frame ? ' class="frame"' : ''} style="position:relative;width:${w * s}px;height:${h * s}px${frame ? '' : ';overflow:visible'}">
  <div class="sc" style="width:${w}px;height:${h}px;transform:scale(${s})">${html}</div></div>`;
const mark = (n, x, y, w, h, t) => `<div class="mk zm" data-at="${t}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"><span class="badge">${n}</span></div>`;
const ring = (n, x, y, w, h, t) => `<div class="rgl zm" data-at="${t}" style="inset:auto;left:${x}px;top:${y}px;width:${w}px;height:${h}px"><span class="badge">${n}</span></div>`;

/* ---------- mounts ---------- */
put('m-title', U.wire({ A: 1400, B: 1700, C: 2000, D: 2300, E: 2600, D2: 2900, F: 3200, G: 3500 }));
put('m-old1', U.oldAlert() +
  mark(1, 84, 96, 1080, 32, 1500) + mark(2, 84, 184, 1342, 64, 3800) + mark(3, 92, 262, 656, 430, 6100) +
  mark(4, 756, 560, 656, 316, 8400) + mark(5, 84, 130, 332, 44, 10700) + mark(5, 994, 192, 142, 46, 10700));
put('m-old2', U.oldAsset() +
  mark(6, 984, 244, 432, 304, 1200) + mark(6, 536, 564, 432, 304, 1200) + mark(6, 984, 564, 432, 304, 1200) +
  mark(7, 84, 130, 560, 44, 3400) + mark(8, 920, 190, 520, 44, 5600));
put('m-wire', U.wire({ A: 800, B: 1800, C: 3000, D: 4200, E: 5400, D2: 6600, F: 7800, G: 9000 }));

put('m-ab-old', crop(U.oldAlert(), 64, 0, 1376, 180, 1.2));
put('m-ab-new', box(`<div class="ui" style="position:relative">${U.nA()}${U.nB()}
  ${ring('B1', 6, 46, 430, 80, 5600)}${ring('B2', 452, 46, 500, 80, 5600)}${ring('B3', 1100, 46, 286, 80, 7200)}</div>`, 1392, 132, 1.2, true));

put('m-c-old', crop(U.oldAsset(), 64, 0, 1376, 880, .465,
  ring('', 536, 564, 432, 304, 1800) + ring('', 984, 564, 432, 304, 1800) + ring('', 920, 190, 120, 40, 1800)));
put('m-c-new', box(U.nC({ c1: 2400, c2: 3600, c3: 4800, c4: 6000, c5: 6000 }), 296, 560, 1.2));

put('m-d-old', crop(U.oldAlert(), 64, 128, 1376, 124, 1.25));
put('m-d-new', box(`<div class="ui" style="display:flex;flex-direction:column;gap:8px">
  <div data-at="2600" class="up">${U.nD()}</div><div data-at="4800" class="up">${U.nE()}</div><div data-at="7000" class="up">${U.nD2()}</div></div>`, 712, 168, 1.6));

put('m-f-old', crop(U.oldAlert(), 88, 256, 664, 360, .96));
put('m-f-new', box(U.nF({ f1: 2000, f2: 3800, f3: 5600, f4: 7400, f5: 9200 }), 712, 560, 1.1));

put('m-n-old', crop(U.oldAlert(), 752, 556, 664, 300, 1));
put('m-n-new', box(U.notes({ n1: 1800, n2: 3000, n3: 4400, n4: 6400, n5: 8600 }), 800, 620, 1.1));

put('m-g-old1', crop(U.oldAlert(), 88, 186, 480, 62, 1.3));
put('m-g-old2', crop(U.oldAlert(), 900, 190, 520, 50, 1.2));
put('m-g-new', box(U.nG({ g1: 2000, g2: 3400, g3: 4800, g4: 6200, g5: 7600 }), 320, 600, 1.15));

const chart = `<svg viewBox="0 0 300 110" width="100%" height="170" aria-hidden="true" style="display:block"><rect x="150" y="0" width="70" height="110" fill="var(--state-breach-bg)"/><path d="M0 90 L40 80 L80 84 L120 60 L150 30 L180 20 L220 40 L260 70 L300 76" fill="none" stroke="var(--dataviz-series-1)" stroke-width="2"/><path d="M0 50 H300" stroke="var(--chart-threshold)" stroke-dasharray="6 3"/></svg>`;
const sk = n => Array.from({ length: n }, () => `<div class="card cb"><div class="sk" style="width:40%;margin-bottom:8px"></div><div class="sk" style="width:85%"></div></div>`).join('');
put('m-states', [
  U.stateCard('F', 'Sensors tab, opened from an alert', ['A filter chip for the alert window, with clear (×)', 'Time range: 24 h · 7 d · 30 d · Alert window · Custom', 'The alert window is shaded on the chart'],
    `<span class="pill p-in" style="align-self:flex-start;padding:6px 12px;font-size:17px">Alert 418027 window ×</span>${chart}`),
  U.stateCard('F', 'Notes tab: asset notes', ['Notes about the asset, for any alert', 'Add an asset note', 'For alert notes: Alert → Alert Notes'], sk(3)),
  U.stateCard('F', 'Overflows tab', ['Overflow investigations for this asset', 'A report opens Overview, History and Overflow Assessment', 'Replaces the alert band and subtabs'],
    `${['OVF-2026-0142 · In review', 'OVF-2026-0117 · Closed'].map(r => `<div class="stat mono" style="font-size:17px">${r}</div>`).join('')}`),
  U.stateCard('E·G', 'No active alert', ['E hides. The tabs open on Dashboard', 'The Alert tab has no badge, an empty state and a link to alert history', 'G shows “No active work”, or collapses to its icon'],
    `<div class="stat" style="text-align:center;padding:16px"><b style="font-family:var(--font-sans);font-size:19px">No active alerts on this asset</b><div class="lnk" style="margin-top:6px;font-size:18px">View alert history</div></div>`)
].map((c, i) => `<div data-at="${600 + i * 1200}" class="up" style="height:100%">${c}</div>`).join(''));

put('m-full1', U.newScreen('', 'Summary'));
put('m-full2', U.newScreen('', 'Alert Notes'));

/* ---------- timeline ---------- */
const stage = $('stage'), scenes = [...document.querySelectorAll('.scene')];
const items = scenes.map(s => [...s.querySelectorAll('[data-at]')].map(e => [e, +e.dataset.at]));
const durs = scenes.map(s => +s.dataset.dur * 1000);
const starts = durs.map((d, i) => durs.slice(0, i).reduce((a, b) => a + b, 0));
const total = durs.reduce((a, b) => a + b, 0);
const rec = location.hash === '#record';
if (rec) document.documentElement.classList.add('rec');

let t = 0, playing = false, prevNow = 0, cur = -1;
const idx = tt => { let i = 0; while (i < scenes.length - 1 && tt >= starts[i + 1]) i++; return i; };
const fmt = ms => { const s = Math.floor(ms / 1000); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };

function render() {
  const c = idx(t);
  scenes.forEach((s, i) => {
    s.classList.toggle('act', i === c);
    const lt = i < c ? Infinity : i > c ? -1 : t - starts[i];
    for (const [e, a] of items[i]) e.classList.toggle('on', lt >= a);
  });
  if (c !== cur) { cur = c; $('chap').textContent = `${c + 1}/${scenes.length} · ${scenes[c].dataset.title}`; }
  $('scrub').value = Math.round(t / total * 1000);
  $('time').textContent = `${fmt(t)} / ${fmt(total)}`;
}
function seek(tt) {
  t = Math.max(0, Math.min(total, tt));
  stage.classList.add('snap'); render(); void stage.offsetWidth;
  requestAnimationFrame(() => requestAnimationFrame(() => stage.classList.remove('snap')));
}
function setPlay(p) {
  if (p && t >= total) seek(0);
  playing = p; prevNow = performance.now();
  $('play').innerHTML = `<span class="ms">${p ? 'pause' : 'play_arrow'}</span>`;
  $('play').setAttribute('aria-label', p ? 'Pause' : 'Play');
  if (p) requestAnimationFrame(tick);
}
function tick(now) {
  if (!playing) return;
  t += now - prevNow; prevNow = now;
  if (t >= total) { t = total; render(); setPlay(false); window.reelDone = true; return; }
  render(); requestAnimationFrame(tick);
}
const jump = d => { const c = idx(t); seek(d < 0 ? starts[t - starts[c] > 1500 ? c : Math.max(0, c - 1)] : starts[Math.min(scenes.length - 1, c + 1)]); };

/* ---------- controls ---------- */
$('play').addEventListener('click', () => setPlay(!playing));
$('prev').addEventListener('click', () => jump(-1));
$('next').addEventListener('click', () => jump(1));
$('scrub').addEventListener('input', e => seek(e.target.value / 1000 * total));
stage.addEventListener('click', () => setPlay(!playing));
addEventListener('keydown', e => {
  if (e.target.id === 'scrub' || e.target.tagName === 'BUTTON' && e.key === ' ') return;
  if (e.key === ' ') { e.preventDefault(); setPlay(!playing); }
  else if (e.key === 'ArrowRight') jump(1);
  else if (e.key === 'ArrowLeft') jump(-1);
});
$('ticks').innerHTML = starts.slice(1).map(s => `<i style="left:${s / total * 100}%"></i>`).join('');

function fit() {
  const v = $('viewport'), s = Math.min(v.clientWidth / 1920, v.clientHeight / 1080);
  stage.style.transform = `translate(${(v.clientWidth - 1920 * s) / 2}px,${(v.clientHeight - 1080 * s) / 2}px) scale(${s})`;
}
const ro = new ResizeObserver(fit); ro.observe($('viewport'));

seek(0);
if (rec) document.fonts.ready.then(() => setTimeout(() => setPlay(true), 800));
window.reel = { seek, setPlay, total, starts };
}
