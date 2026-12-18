/* Mock product UI for the reel. All data is invented for the example.
   Each function returns markup at native pixel size (screen = 1440 x 900). */
{
const A = {
  id: '02507-NP1', name: '1 HIGH STREET, KESWICK', type: 'Pumping Station – Standard',
  dam: 'Area 1 – Cumbria', drain: 'Keswick', risk: 'Priority 1', why: 'Pollution risk', grid: 'SD4127088350'
};
const AL = { id: '327190', type: 'Level Above Expected', at: '23/09/2026 18:47', el: '85 d 22 h', sla: '28/09/2026 18:47' };
const ic = (n, s) => `<span class="ms"${s ? ` style="font-size:${s}px"` : ''}>${n}</span>`;
const at = (t, cls = 'up') => t == null ? '' : ` data-at="${t}" class="${cls}"`;
const atc = (t, base, cls = 'up') => t == null ? ` class="${base}"` : ` data-at="${t}" class="${base} ${cls}"`;

/* ---------- invented map ---------- */
const map = (w, h) => `<svg viewBox="0 0 400 240" width="${w}" height="${h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" style="display:block;background:var(--ui-green-100)">
  <path d="M0 180 C80 150 120 200 200 160 S330 120 400 140" fill="none" stroke="var(--ui-blue-300)" stroke-width="10"/>
  <path d="M60 0 C90 60 70 120 140 170" fill="none" stroke="var(--ui-blue-300)" stroke-width="5"/>
  <path d="M0 60 L400 230" stroke="var(--ui-orange-200)" stroke-width="9"/>
  <path d="M250 0 L320 240" stroke="var(--ui-neutral-800)" stroke-width="3"/>
  <path d="M120 40 L190 120 L205 150" fill="none" stroke="var(--brand-blue-p1)" stroke-width="3"/>
  <path d="M205 150 L280 100 L340 40" fill="none" stroke="var(--brand-blue-p1)" stroke-width="3"/>
  <circle cx="205" cy="152" r="17" fill="none" stroke="var(--state-breach)" stroke-width="3"/>
  <path d="M205 140 L215 160 L195 160 Z" fill="var(--state-breach)"/>
  <circle cx="300" cy="60" r="6" fill="var(--ui-neutral-1100)"/><circle cx="90" cy="70" r="6" fill="var(--state-warning)"/>
</svg>`;

/* ---------- OLD screens ---------- */
const oldNav = () => `<div class="old-nav"><div class="lg"></div>${['dashboard','public','water_pump','notifications','timer','water_drop','rainy','sensors','explore','grid_on','help'].map(n => ic(n)).join('')}</div>`;
const oldHead = (tab) => `
  <div style="position:absolute;left:88px;top:14px" class="card row"><span style="padding:8px 14px" class="row">${ic('notifications',18)} ${ic('chevron_right',18)} ${A.name} ${tab === 'Alert' ? 'Alert' : 'Asset'}</span></div>
  <div style="position:absolute;left:88px;top:60px;font-size:26px;font-weight:600" class="row"><span style="color:var(--state-breach)">${ic('warning',30)}</span>${A.id} - ${A.name} <span style="color:var(--action-primary-text)">${ic('help',22)}</span></div>
  <div style="position:absolute;left:88px;top:102px;font-size:13px" class="row"><span style="gap:18px" class="row">
    <span><b>Asset Type:</b> <span class="muted">${A.type}</span></span><span><b>DAM Area:</b> <span class="muted">${A.dam}</span></span>
    <span><b>Drainage Area:</b> <span class="muted">${A.drain}</span></span><span><b>Site Risk:</b> <span class="muted">${A.risk}</span></span>
    <span><b>Location:</b> <span class="lnk">${A.grid}</span></span><span><b>Site Location:</b> <span class="lnk">what3words address</span></span></span></div>
  <div class="tabs" style="position:absolute;left:88px;top:134px;width:1328px">${['Alert','Dashboard','Sensor Data','Asset','Site Response','Alert Readiness'].map(t => `<span class="${t === tab ? 'on' : ''}">${t}</span>`).join('')}</div>`;

const oldAlert = () => `<div class="ui" style="position:relative;width:1440px;height:900px;background:var(--surface-page);overflow:hidden">
  ${oldNav()}${oldHead('Alert')}
  <div style="position:absolute;left:96px;top:196px" class="hstep">${['Pending','Triage','Action','Review','Closed'].map((s, i) => `<div class="${i ? '' : 'cur'}">${s}<i></i></div>`).join('')}</div>
  <div style="position:absolute;right:24px;top:198px" class="row">${ic('notifications')}<span class="btn">View Sensor Data</span><span class="btn">Assign</span><span class="btn">Snooze</span><span class="btn">Close</span><span class="btn pri">Triage</span></div>
  <div class="card" style="position:absolute;left:88px;top:256px;width:1328px;height:624px;border-radius:8px;overflow:hidden">
    <div style="position:absolute;left:0;top:0;width:664px;bottom:0;border-right:1px solid var(--border-subtle);padding:16px">
      <div class="tabs"><span class="on">Summary</span><span>History</span></div>
      <div style="border-left:3px solid var(--state-breach);padding:14px 16px;margin:12px 0" class="row"><span style="color:var(--state-breach)">${ic('error')}</span><div><b style="font-size:14px">${AL.type}</b><div>Alert ID: ${AL.id}</div></div></div>
      <dl class="kv" style="margin:0 0 18px">${[['Alert triggered',AL.at],['Time elapsed',AL.el],['SLA',AL.sla],['Risk','Low'],['Response','Proactive Investigation'],['Status','Pending']].map(([k,v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl>
      <div style="border-top:1px solid var(--border-subtle);padding-top:14px"><b>Permit</b> <span class="lnk">EPR-KD4410</span>
        <div style="display:grid;grid-template-columns:1fr 1fr 1.4fr;gap:4px;margin-top:8px;font-size:12px"><span class="lnk">02507-CO1</span><span>Storm</span><span>High Level Above Anomaly</span><b>02507-NP1</b><b>Storm</b><b>Max Run Time Exceeded</b></div></div>
    </div>
    <div style="position:absolute;left:664px;top:0;right:0;height:280px">${map(664, 280)}</div>
    <div style="position:absolute;left:684px;right:20px;top:300px">
      <div class="tabs"><span class="on">Comments</span><span>Events</span><span>Status Changes</span><span>Assignments</span></div>
      <div style="margin:18px 12px" class="row">Add Comment ${ic('add',18)}</div>
      <div style="text-align:center;margin-top:30px">${ic('chat_bubble',36)}<div style="font-size:16px;margin-top:8px">No comments</div><div class="muted">Comments regarding this alert will appear here</div></div>
    </div>
  </div>
</div>`;

const oldAsset = () => `<div class="ui" style="position:relative;width:1440px;height:900px;background:var(--surface-page);overflow:hidden">
  ${oldNav()}${oldHead('Asset')}
  <div style="position:absolute;right:24px;top:196px;gap:6px" class="row">${ic('notifications')}${['Permit Group','Asset Comments','See Alerts','See Events','Custom Reports'].map(b => `<span class="btn">${b}</span>`).join('')}<span class="btn pri">Edit Asset</span></div>
  ${[
    ['Asset', 0, 0, `<div class="row" style="border-left:3px solid var(--state-compliant);padding:6px 10px">${ic('check',18)} Updated: 28 minutes ago</div><div style="margin:16px auto;width:150px;height:200px;border:4px solid var(--text-primary);border-top:0;position:relative"><div style="position:absolute;inset:30px 6px 6px;background:var(--brand-blue-p1)"></div><b class="mono" style="position:absolute;left:30px;top:90px;background:var(--surface-inverse);color:var(--text-inverse);padding:2px 6px">212.6cm</b></div>`],
    ['Well Levels', 1, 0, `<svg viewBox="0 0 400 200" width="100%" height="230" aria-hidden="true"><path d="M10 180 L60 150 L90 90 L120 120 L150 60 L200 62 L260 66 L330 60 L390 62" fill="none" stroke="var(--dataviz-series-1)" stroke-width="2"/><path d="M10 140 H390" stroke="var(--dataviz-series-3)" stroke-dasharray="6 3"/><path d="M10 160 H390" stroke="var(--dataviz-series-5)" stroke-dasharray="6 3"/>${Array.from({length: 40}, (_, i) => `<rect x="${12 + i * 9.4}" y="${190 - ((i * 37) % 60)}" width="5" height="${(i * 37) % 60}" fill="var(--brand-blue-p1)"/>`).join('')}</svg>`],
    ['Alert Activity', 2, 0, `<div class="tabs" style="margin-bottom:8px"><span class="on">Alerts</span><span>Events</span><span>Comments</span></div><div class="stat muted" style="margin-bottom:8px">${ic('search',16)} Search…</div>${[['Max Run Time Exceeded','18/12 09:12','High','Pending'],['Pump Unavailable','15/08 16:33','Medium','Closed'],['All Pumps Unavailable','13/08 02:19','High','Closed']].map(r => `<div style="display:grid;grid-template-columns:1.6fr 1fr .7fr .7fr;gap:6px;font-size:12px;padding:5px 0;border-bottom:1px solid var(--border-subtle)">${r.map(c => `<span>${c}</span>`).join('')}</div>`).join('')}`],
    ['Alert Status', 0, 1, `<div style="border-left:3px solid var(--state-breach);padding:6px 12px;margin-bottom:12px"><b>${AL.type}</b><div>Alert ID: ${AL.id}</div></div><dl class="kv">${[['Alert triggered',AL.at],['Time elapsed',AL.el],['SLA',AL.sla],['Risk','High'],['Status','Pending']].map(([k,v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl>`],
    ['Site Information', 1, 1, `<dl class="kv" style="grid-template-columns:1fr 1fr">${[['Site Risk','Priority 1'],['Site Risk Reason','Pollution Risk'],['Contract','EDM_STS'],['Sensor ID','880545'],['Level fault tag','KD.NP3.LX_FLT'],['STS level tag','KD.NP3.LX_PV_IN']].map(([k,v]) => `<dt>${k}</dt><dd style="text-align:left">${v}</dd>`).join('')}</dl>`],
    ['Related Assets <span class="muted mono" style="font-weight:400;font-size:12px">11 assets</span>', 2, 1, `${[['02507-CO1 High Street CSO','High'],['40221-NP2 Kelder Rd','Loss of comms'],['40198-NP1 Mill Row PS','Medium'],['40230 Kelderby WwTW','No alert']].map(([n,s]) => `<div style="padding:7px 0;border-bottom:1px solid var(--border-subtle)" class="row"><span class="lnk" style="flex:1">${n}</span><span class="muted">${s}</span></div>`).join('')}`]
  ].map(([t, c, r, body]) => `<div class="card" style="position:absolute;left:${88 + c * 448}px;top:${244 + r * 320}px;width:432px;height:304px;overflow:hidden"><div class="ch">${t}</div><div class="cb">${body}</div></div>`).join('')}
</div>`;

/* ---------- NEW regions ---------- */
const nA = () => `<div class="row" style="height:40px;padding:0 20px;background:var(--surface-raised);border-bottom:1px solid var(--border-subtle)">
  <span class="lnk">Home</span><span class="muted">/</span><span class="lnk">Alert List</span><span class="muted">/</span><span>${A.id}</span>
  <span style="margin-left:auto" class="row muted">${ic('help',18)} Help</span></div>`;

const nB = (t = {}) => `<div style="display:grid;grid-template-columns:1.25fr 1.5fr auto;gap:16px;align-items:center;height:92px;padding:0 20px;background:var(--surface-raised);border-bottom:1px solid var(--border-subtle)">
  <div class="row" style="gap:12px"${t.b1 != null ? ` data-at="${t.b1}"` : ''}><span style="width:44px;height:44px;border:1px solid var(--border-strong);border-radius:var(--radius);display:grid;place-items:center">${ic('water_pump',26)}</span>
    <div><div class="mono muted" style="font-size:12px">${A.id} · ${A.type}</div><div style="font-size:21px;font-weight:600">${A.name}</div></div></div>
  <div class="row" style="gap:10px"${t.b2 != null ? ` data-at="${t.b2}"` : ''}>
    <div class="stat"><small>Site risk</small><span class="pill p-br">${A.risk} · ${A.why}</span></div>
    <div class="stat"><small>Sensor health</small><span class="pill p-wa">${ic('warning',14)} 1 sensor issue</span></div>
    <div class="stat"><small>Active alerts</small><span class="pill p-br">1 active</span></div></div>
  <div${t.b3 != null ? ` data-at="${t.b3}" class="row zm"` : ' class="row"'}><span class="btn">${ic('view_sidebar',18)} Workflow</span><span class="btn">${ic('settings',18)} Asset settings</span></div>
</div>`;

const nC = (t = {}) => `<div class="ui" style="display:flex;flex-direction:column;gap:10px">
  <div${atc(t.c1,'card')}><div class="ch">${ic('info',18)} About this site</div><div class="cb" style="display:flex;flex-direction:column;gap:6px">
    <div style="background:var(--state-warning-bg);padding:6px 8px;border-radius:var(--radius)">Level sensor drifts after heavy rain. Check rainfall before triage.</div>
    <div style="background:var(--surface-sunken);padding:6px 8px;border-radius:var(--radius)">Pump 2 often trips on start-up in winter.</div></div></div>
  <div${atc(t.c2,'card')}><div class="ch">${ic('map',18)} Location <span class="muted" style="margin-left:auto">${ic('open_in_full',16)}</span></div>${map(294, 110)}</div>
  <div${atc(t.c3,'card')}><div class="ch">${ic('badge',18)} Identification</div><div class="cb"><dl class="kv" style="font-size:12px">${[['Asset ID',A.id],['Type','Pumping station'],['DAM area',A.dam],['Drainage',A.drain],['Installed','03/2009'],['Activated','06/2009']].map(([k,v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl></div></div>
  <div${atc(t.c4,'card')}><div class="ch">${ic('description',18)} Permit <span class="mono muted" style="font-weight:400">EPR-KD4410</span><span style="margin-left:auto">${ic('expand_more',18)}</span></div></div>
  <div${atc(t.c5,'card')}><div class="ch">${ic('hub',18)} Related assets <span class="pill p-un">11</span><span style="margin-left:auto">${ic('expand_more',18)}</span></div></div>
</div>`;

const nD = () => `<div class="tabs" style="background:var(--surface-raised);padding:0 8px;border:1px solid var(--border-subtle);border-radius:var(--radius)">
  <span class="on">Alert <span class="pill" style="background:var(--state-breach);color:var(--text-on-action)">1</span></span><span>Overflows</span><span>Dashboard</span><span>Sensors</span><span>Notes</span><span>Site Response</span></div>`;

const nE = () => `<div class="card row" style="padding:10px 14px;gap:12px;border-left:3px solid var(--state-breach)">
  <span style="color:var(--state-breach)">${ic('error',22)}</span>
  <div style="flex:1"><div class="row"><span class="mono muted">${AL.id}</span><b style="font-size:15px">${AL.type}</b><span class="pill p-br">High</span></div>
  <div class="muted">Immediate response · pump ran past its maximum run time</div></div>
  <span class="btn">${ic('swap_horiz',18)} 1 of 1 active</span></div>`;

const nD2 = (on = 'Summary') => `<div class="tabs" style="background:var(--action-primary-bg);padding:0 8px;border-radius:var(--radius)">${['Summary','Alert Notes','Timeline'].map(s => `<span class="${s === on ? 'on' : ''}">${s}</span>`).join('')}</div>`;

const nF = (t = {}) => `<div class="ui" style="display:flex;flex-direction:column;gap:10px">
  <div${atc(t.f1,'card')}><div class="ch"><span class="badge sm">F1</span> Summary</div><div class="cb" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px">
    <div class="stat"><small>Open for</small><b>2 h 48 min</b></div>
    <div class="stat"><small>SLA · 4 h target</small><b style="color:var(--state-warning-text)">1 h 12 min left</b></div>
    <div class="stat"><small>Triggered</small><b>18/12 09:12</b></div></div></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
    <div${atc(t.f2,'card')}><div class="ch"><span class="badge sm">F2</span> Is it genuine?</div><div class="cb">
      <div class="row" style="justify-content:space-between"><span><b class="mono" style="font-size:18px">62%</b> genuine</span><span class="muted">13 of 21 · last 6 months</span></div>
      <div class="bar" style="margin:6px 0 8px"><i style="width:62%"></i></div>
      ${[['Max run time',8,11],['High level',4,7],['Pump fail',1,3]].map(([k,a,b]) => `<div class="row" style="font-size:12px"><span style="width:90px">${k}</span><div class="bar" style="flex:1"><i style="width:${a / b * 100}%"></i></div><span class="mono">${a}/${b}</span></div>`).join('')}
      <div class="row" style="margin-top:6px;font-size:12px">${ic('build',14)} 1 open sensor incident · <span class="lnk">ServiceNow</span></div></div></div>
    <div${atc(t.f3,'card')}><div class="ch"><span class="badge sm">F3</span> Why this matters</div><div class="cb">
      <div class="row" style="margin-bottom:8px"><span class="pill p-br">${A.risk}</span><span class="pill p-br">${A.why}</span></div>
      <ul style="margin:0;padding-left:18px;display:flex;flex-direction:column;gap:4px"><li>Discharges to <b>Kelder Beck</b>, a bathing-water catchment</li><li><b>Two pumps</b>, no standby generator</li><li><b>3 spills</b> in the last 30 days</li></ul></div></div>
  </div>
  <div${atc(t.f4,'card')}><div class="ch"><span class="badge sm">F4</span> Network context
    <span class="row muted" style="margin-left:auto;font-weight:400;font-size:12px"><i class="dot" style="background:var(--state-breach)"></i>Alerting <i class="dot" style="background:var(--state-unknown)"></i>No comms <i class="dot" style="background:var(--state-compliant)"></i>No alert</span></div>
    <div class="cb" style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
      ${[['Upstream · 1 alerting',[['40198-NP1 Mill Row PS','breach','1.2 km'],['40205 Kelder Bridge CSO','compliant','2.4 km']]],['Downstream · 0 alerting',[['40221-NP2 Kelder Rd','unknown','0.8 km'],['40230 Kelderby WwTW','compliant','3.1 km']]]].map(([h, rows]) => `<div><p class="sec">${h}</p>${rows.map(([n,s,d]) => `<div class="row" style="font-size:12px;padding:2px 0"><i class="dot" style="background:var(--state-${s})"></i><span style="flex:1">${n}</span><span class="mono muted">${d}</span></div>`).join('')}</div>`).join('')}</div></div>
  <div${atc(t.f5,'card')}><div class="ch"><span class="badge sm">F5</span> Permit <span class="mono muted" style="font-weight:400">EPR-KD4410</span></div><div class="cb" style="display:flex;gap:8px">
    <span class="stat row" style="padding:4px 8px"><i class="dot" style="background:var(--state-breach)"></i><b style="font-size:12px">02507-NP1 · this site</b></span>
    <span class="stat row" style="padding:4px 8px"><i class="dot" style="background:var(--state-warning)"></i><span style="font-size:12px">02507-CO1 · High level anomaly</span></span></div></div>
</div>`;

const nG = (t = {}) => `<div class="ui card" style="display:flex;flex-direction:column;height:100%">
  <div class="ch">${ic('view_sidebar',18)} Alert workflow</div>
  <div class="cb" style="display:flex;flex-direction:column;gap:14px;flex:1">
    <div${at(t.g1)}><p class="sec">Current alert</p><div class="row"><span class="mono">${AL.id}</span><b>${AL.type}</b></div></div>
    <div${at(t.g2)}><p class="sec">Assigned to</p><div class="row">${ic('group',18)} Network control team <span class="lnk" style="margin-left:auto">Change</span></div></div>
    <div${at(t.g3)}><p class="sec">Stage</p><div class="vstep">${['Pending','Triage','Action','Review','Closed'].map((s, i) => `<div class="${i ? '' : 'cur'}"><i></i>${s}${i ? '' : ' <span class="pill p-in">current</span>'}</div>`).join('')}</div></div>
    <div${at(t.g4)}><p class="sec">Recent activity</p>
      ${[['09:40','Comment','Rain gauge shows 14 mm/h.'],['09:14','Assigned','Network control team'],['09:12','Raised','By system rule']].map(([h,k,v]) => `<div style="font-size:12px;padding:3px 0;display:grid;grid-template-columns:42px 70px 1fr;gap:4px"><span class="mono muted">${h}</span><b>${k}</b><span>${v}</span></div>`).join('')}
      <div class="row" style="margin-top:6px;font-size:12px"><span class="lnk">Full record in Timeline</span><span style="margin-left:auto" class="lnk">${ic('add_comment',16)} Add comment</span></div></div>
    <div style="margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:8px"${at(t.g5)}><span class="btn pri" style="grid-column:1/3">Start triage</span><span class="btn">${ic('snooze',18)} Snooze</span><span class="btn dng">Close alert</span></div>
  </div></div>`;

const notes = (t = {}, live = false) => `<div class="ui card" style="height:100%;display:flex;flex-direction:column">
  <div class="cb row" style="border-bottom:1px solid var(--border-subtle);gap:8px"${at(t.n1)}>
    <span class="stat row muted" style="flex:1;padding:5px 8px">${ic('search',16)} Search notes and events</span>
    ${['All','Comments','Status changes','Assignments'].map((c, i) => `<span class="pill ${i ? 'p-un' : 'p-in'}" style="padding:4px 10px">${c}</span>`).join('')}</div>
  <div class="cb" style="flex:1;overflow:hidden"><div class="tl">
    ${live ? '' : `<div${atc(t.n2,'stg','lt')}><span>Closed</span></div>
    <div${atc(t.n2,'ev s','lt')}><i></i><div class="meta"><b>Closed</b> · Not genuine: storm inflow · 10:31</div></div>
    <div${atc(t.n3,'stg','lt')}><span>Triage</span></div>
    <div${atc(t.n3,'ev c','lt')}><i></i><div class="meta"><b>Triage note</b> · Network analyst · 10:12 <span class="pill p-un">Triage</span></div><div class="body">Run time follows rainfall. Pump 2 current is normal. No blockage found.</div></div>
    <div${atc(t.n3,'ev s','lt')}><i></i><div class="meta"><b>Stage changed</b> Pending → Triage · 10:05</div></div>
`}    <div${atc(t.n4,'stg','lt')}><span>Pending</span></div>
    <div${atc(t.n4,'ev c','lt')}><i></i><div class="meta"><b>Comment</b> · Control room analyst · 09:40 <span class="pill p-un">Pending</span></div><div class="body">Rain gauge shows 14 mm/h. Inflow is high but the pumps run normally.</div></div>
    <div${atc(t.n5,'ev a','lt')}><i></i><div class="meta"><b>Assigned</b> to Network control team · 09:14</div></div>
    <div${atc(t.n5,'ev a','lt')}><i></i><div class="meta"><b>Alert raised</b> 09:12 · System rule</div></div>
  </div></div></div>`;

/* ---------- full new screen ---------- */
const BOX = { A: [48, 0, 1392, 40], B: [48, 40, 1392, 92], C: [64, 148, 296, 736], D: [376, 148, 712, 40], E: [376, 196, 712, 64], D2: [376, 268, 712, 40], F: [376, 316, 712, 568], G: [1104, 148, 320, 736] };
const newScreen = (hl = '', sub = 'Summary') => {
  const H = hl.split(',').filter(Boolean);
  const body = { A: nA(), B: nB(), C: nC(), D: nD(), E: nE(), D2: nD2(sub), F: sub === 'Alert Notes' ? notes({}, true) : nF(), G: nG() };
  return `<div class="ui" style="position:relative;width:1440px;height:900px;background:var(--surface-page);overflow:hidden">
    <div style="position:absolute;left:0;top:0;bottom:0;width:48px;background:var(--surface-nav)"></div>
    ${H.length ? '<div class="dim"></div>' : ''}
    ${Object.entries(BOX).map(([k, [x, y, w, h]]) => `<div class="rg" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;${H.includes(k) ? 'z-index:5' : ''};${k === 'F' || k === 'C' ? 'overflow:hidden' : ''}">${body[k]}${H.includes(k) ? `<div class="rgl"><span class="badge">${k}</span></div>` : ''}</div>`).join('')}
  </div>`;
};

/* ---------- layout map (the outline) ---------- */
const wire = (t) => {
  const R = [
    ['A', 'Top bar', 'Where am I?', 0, 0, 1440, 64],
    ['B', 'Asset header', 'What is this asset, and does it need attention?', 0, 76, 1440, 120],
    ['C', 'Left sidebar · Asset context', 'What do I need to know about this asset?', 0, 212, 320, 688],
    ['D', 'Primary tabs · Asset views', 'Asset view or alert view?', 336, 212, 768, 64],
    ['E', 'Alert context band', 'Which alert am I working on?', 336, 292, 768, 92],
    ['D2', 'Secondary tabs · Selected alert', 'Summary · Alert Notes · Timeline', 336, 400, 768, 64],
    ['F', 'Alert content', 'What do I need to see?', 336, 480, 768, 420],
    ['G', 'Right sidebar · Alert workflow', 'What do I action?', 1120, 212, 320, 688]
  ];
  return `<div style="position:relative;width:1440px;height:900px">${R.map(([k, n, q, x, y, w, h]) => `<div data-at="${t[k]}" class="zm" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;border:2px dashed var(--border-strong);border-radius:6px;background:${k === 'D2' ? 'var(--action-primary-bg)' : 'var(--surface-raised)'};padding:14px 18px">
    <div style="display:flex;align-items:center;gap:12px;font-size:22px;font-weight:600;${h < 100 ? 'flex-wrap:wrap' : ''}"><span class="badge" style="min-width:40px;height:40px;font-size:18px">${k}</span>${n}${h < 100 ? `<span style="font-size:19px;font-weight:400;color:var(--text-secondary);margin-left:8px">${q}</span>` : ''}</div>
    ${h < 100 ? '' : `<div style="font-size:19px;color:var(--text-secondary);margin-top:8px">${q}</div>`}</div>`).join('')}</div>`;
};

/* small state cards (scene "other states") */
const stateCard = (k, title, lines, extra = '') => `<div class="ui card" style="height:100%;display:flex;flex-direction:column">
  <div class="ch" style="font-size:21px;padding:16px 18px"><span class="badge sm" style="height:30px;min-width:30px;border-radius:15px;font-size:14px">${k}</span>${title}</div>
  <div class="cb" style="font-size:19px;padding:16px 18px;gap:12px;display:flex;flex-direction:column;gap:8px;flex:1">${lines.map(l => `<div class="row" style="align-items:flex-start"><span class="muted">•</span><span>${l}</span></div>`).join('')}${extra}</div></div>`;

window.UI = { oldAlert, oldAsset, nA, nB, nC, nD, nE, nD2, nF, nG, notes, newScreen, wire, stateCard, map, ic };
}
