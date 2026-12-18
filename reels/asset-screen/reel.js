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
/* a prototype screenshot (shots/*.webp at 2x), native size nw x nh, scaled */
const shot = (src, nw, nh, s, over = '') => `<div style="position:relative;width:${nw * s}px;height:${nh * s}px">
  <div class="frame" style="position:absolute;inset:0"><img src="shots/${src}.webp" alt="" style="width:${nw * s}px;display:block"></div>${over}</div>`;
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
put('m-ab-new', shot('v4-header', 960, 128, 1.833,
  ring('A', 7, 4, 656, 66, 3800) + ring('B1', 15, 84, 862, 81, 5400) + ring('B2', 15, 172, 1400, 59, 5400) + ring('B3', 1466, 84, 264, 77, 7600)));

put('m-c-old', crop(U.oldAsset(), 64, 0, 1376, 880, .465,
  ring('', 536, 564, 432, 304, 1800) + ring('', 984, 564, 432, 304, 1800) + ring('', 920, 190, 120, 40, 1800)));
put('m-c-new', shot('v4-sidebar', 340, 872, .9,
  ring('', 4, 50, 299, 196, 2400) + ring('', 4, 248, 299, 310, 3600) + ring('', 4, 560, 299, 223, 4800)));

put('m-d-old', crop(U.oldAlert(), 64, 128, 1376, 124, 1.25));
put('m-d-new', shot('v4-tabs', 620, 292, 1.7,
  ring('D', 5, 5, 1044, 73, 3000) + ring('D2', 5, 83, 1044, 70, 5000) + ring('E', 14, 160, 1035, 333, 7200)));

put('m-f-old', crop(U.oldAlert(), 88, 256, 664, 360, .96));
put('m-n-old', crop(U.oldAlert(), 752, 556, 664, 300, 1));
put('m-n-new', box(U.notes({ n1: 1800, n2: 3000, n3: 4400, n4: 6400, n5: 8600 }), 800, 620, 1.1));

put('m-g-old1', crop(U.oldAlert(), 88, 186, 480, 62, 1.3));
put('m-g-old2', crop(U.oldAlert(), 900, 190, 520, 50, 1.2));
put('m-g-new', shot('v4-companion', 400, 860, .95,
  ring('', 6, 95, 369, 163, 2000) + ring('', 6, 277, 369, 53, 3400) + ring('', 6, 353, 369, 139, 4800) + ring('', 6, 513, 369, 106, 6200) + ring('', 6, 640, 369, 61, 7600) + ring('', 6, 743, 369, 66, 9000)));

put('m-states', [
  U.stateCard('D', 'Overflows tab', ['Overflow investigations for this asset', 'A report opens its own views', 'Not designed in the prototype yet']),
  U.stateCard('E·G', 'No active alert', ['E hides. The tabs open on Dashboard', 'The Alert tab shows an empty state and a link to alert history', 'G shows “No active work”, or hides'])
].map((c, i) => `<div data-at="${3000 + i * 1400}" class="up" style="min-height:0">${c}</div>`).join(''));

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
