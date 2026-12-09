// Renders the mind maps and flowcharts in content.json to high-resolution PNGs in img/.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const C = JSON.parse(fs.readFileSync(path.join(__dirname, 'content.json'), 'utf8'));
const OUT = path.join(__dirname, 'img');

function md(s) {
  if (s == null) return '';
  return String(s)
    .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
    .replace(/\*(.+?)\*/g, '<i>$1</i>')
    .replace(/\^(.+?)\^/g, '<sup>$1</sup>')
    .replace(/~(.+?)~/g, '<sub>$1</sub>');
}

const PALETTE = ['#0b6e7f', '#3949ab', '#b23a48', '#c77700', '#2e7d32', '#6a1b9a', '#00838f', '#6d4c41'];
const TINT = ['#e6f3f5', '#eceefa', '#f8eaec', '#fdf1e0', '#e8f3e9', '#f1e7f6', '#e0f4f5', '#f1ebe8'];

const BASE_CSS = `
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter',sans-serif;color:#1d2b33;background:#fff}
sup,sub{font-size:70%;line-height:0}
`;

// ---------------- MIND MAP ----------------
function mindmapHTML(mm) {
  const br = mm.branches;
  const nl = Math.ceil(br.length / 2);
  const card = (b, i) => `
    <div class="card" data-i="${i}" style="--c:${PALETTE[i % 8]};--t:${TINT[i % 8]}">
      <div class="hd">${md(b.title)}</div>
      <ul>${b.items.map(x => `<li>${md(x)}</li>`).join('')}</ul>
    </div>`;
  const left = br.slice(0, nl).map((b, i) => card(b, i)).join('');
  const right = br.slice(nl).map((b, i) => card(b, i + nl)).join('');
  const top = mm.top ? `<div class="card topc" data-i="top" style="--c:#37474f;--t:#eef1f3">
      <div class="hd">${md(mm.top.title)}</div>
      <ul>${mm.top.items.map(x => `<li>${md(x)}</li>`).join('')}</ul></div>` : '';
  return `<!doctype html><html><head><meta charset="utf-8"><style>${BASE_CSS}
  #wrap{position:relative;width:1320px;padding:22px 20px 22px;background:linear-gradient(180deg,#fbfdfe,#f3f7f9)}
  #grid{position:relative;display:grid;grid-template-columns:1fr 330px 1fr;gap:0 54px;z-index:2}
  .col{display:flex;flex-direction:column;justify-content:space-around;gap:18px}
  .mid{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px}
  .card{background:var(--t);border:2px solid var(--c);border-radius:14px;overflow:hidden;box-shadow:0 2px 6px rgba(0,0,0,.08)}
  .hd{background:var(--c);color:#fff;font-weight:800;font-size:17.5px;padding:7px 14px;letter-spacing:.2px}
  ul{list-style:none;padding:8px 14px 10px 14px}
  li{position:relative;padding-left:15px;font-size:14.6px;line-height:1.36;margin:3px 0}
  li:before{content:'';position:absolute;left:1px;top:7px;width:7px;height:7px;border-radius:50%;background:var(--c)}
  b{color:#10242c}
  .topc{width:330px}
  .bub{width:270px;height:270px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#178a9b,#0a4f5c);
       color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;
       box-shadow:0 0 0 8px #d6ecef,0 6px 16px rgba(0,0,0,.25);padding:20px}
  .bub .t{font-size:27px;font-weight:900;line-height:1.15}
  .bub .s{margin-top:10px;font-size:15px;font-weight:600;background:rgba(255,255,255,.18);padding:4px 12px;border-radius:12px}
  svg{position:absolute;left:0;top:0;z-index:1}
  </style></head><body><div id="wrap"><svg id="lines"></svg>
  <div id="grid"><div class="col">${left}</div>
  <div class="mid">${top}<div class="bub" id="bub"><div class="t">${md(mm.center)}</div><div class="s">${md(mm.sub)}</div></div></div>
  <div class="col">${right}</div></div></div>
  <script>(()=>{
  const W=document.getElementById('wrap'), S=document.getElementById('lines');
  const wr=W.getBoundingClientRect(); S.setAttribute('width',wr.width); S.setAttribute('height',wr.height);
  const b=document.getElementById('bub').getBoundingClientRect();
  const cx=b.left+b.width/2-wr.left, cy=b.top+b.height/2-wr.top, R=b.width/2;
  let h='';
  document.querySelectorAll('.card').forEach(c=>{
    const r=c.getBoundingClientRect(); const col=getComputedStyle(c).getPropertyValue('--c');
    let x2,y2,x1,y1,d;
    if(c.classList.contains('topc')){x2=r.left+r.width/2-wr.left;y2=r.bottom-wr.top;x1=cx;y1=cy-R;
      d='M'+x1+','+y1+' L'+x2+','+y2;}
    else{const left=r.left+r.width/2-wr.left<cx; x2=left?r.right-wr.left:r.left-wr.left; y2=r.top+Math.min(r.height/2,60)-wr.top;
      let a=Math.atan2(y2-cy,Math.abs(x2-cx)); a=Math.max(-0.62,Math.min(0.62,a)); const sg=left?-1:1; x1=cx+sg*R*Math.cos(a); y1=cy+R*Math.sin(a);
      const gx=x2+(left?27:-27); d='M'+x1+','+y1+' C'+gx+','+y1+' '+gx+','+y2+' '+x2+','+y2;}
    h+='<path d="'+d+'" fill="none" stroke="'+col+'" stroke-width="5" stroke-linecap="round" opacity=".85"/>';
    h+='<circle cx="'+x2+'" cy="'+y2+'" r="6" fill="'+col+'"/>';
  });
  S.innerHTML=h;
  })();</script></body></html>`;
}

// ---------------- FLOWCHART ----------------
function flowHTML(fc) {
  const data = JSON.stringify(fc.items);
  return `<!doctype html><html><head><meta charset="utf-8"><style>${BASE_CSS}
  #wrap{position:relative;width:${fc.width}px;padding:16px 16px 18px;background:#fff}
  .ttl{font-size:19px;font-weight:800;color:#0b4f5c;text-align:center;margin:0 0 14px;padding-bottom:8px;border-bottom:3px solid #0b6e7f}
  .flow{display:flex;flex-direction:column;align-items:center;gap:30px;width:100%;position:relative;z-index:2}
  .split{display:flex;gap:22px;width:100%;align-items:flex-start;justify-content:center}
  .split>.col{flex:1;display:flex;flex-direction:column;align-items:center;gap:26px;min-width:0}
  .qrow{display:flex;width:100%;align-items:center;gap:56px}
  .qrow>.n{flex:1.25}.qrow>.ans{flex:1}
  .n{position:relative;border-radius:10px;padding:8px 14px;text-align:center;max-width:640px;width:100%;
     border:2px solid #0b6e7f;background:#eef7f8;box-shadow:0 1px 3px rgba(0,0,0,.08)}
  .split .n{max-width:none}
  .n .t{font-size:15.5px;font-weight:750;line-height:1.3}
  .n .d{font-size:13.6px;line-height:1.36;margin-top:3px;color:#24343c}
  .k-start{background:#0b5e6b;border-color:#0b5e6b;color:#fff;border-radius:24px}.k-start .d{color:#e3f3f5}
  .k-key{background:#fff4d9;border-color:#d49a00}
  .k-ans{background:#eaf4fb;border-color:#2b6cb0}
  .k-end{background:#1f7a4d;border-color:#1f7a4d;color:#fff;border-radius:24px}.k-end .d{color:#e2f5ea}
  .k-warn{background:#fdecec;border-color:#c0392b}
  .k-q{background:#fff8e1;border-color:#e0a800;border-width:2.5px;border-radius:4px;
       clip-path:none}
  .k-q .t:before{content:'?';display:inline-block;width:21px;height:21px;border-radius:50%;background:#e0a800;color:#fff;
       font-size:14px;line-height:21px;margin-right:7px;font-weight:900;vertical-align:1px}
  .pill{background:#37474f;color:#fff;font-size:13px;font-weight:700;padding:3px 13px;border-radius:12px;white-space:nowrap}
  svg{position:absolute;left:0;top:0;z-index:1;overflow:visible}
  .lab{font:700 12.5px Inter,sans-serif;fill:#37474f}
  </style></head><body><div id="wrap"><svg id="lines"></svg>
  <div class="ttl">${md(fc.title)}</div><div class="flow" id="root"></div></div>
  <script>(()=>{
  function md(s){if(s==null)return'';return String(s).replace(/\\*\\*(.+?)\\*\\*/g,'<b>$1</b>').replace(/\\*(.+?)\\*/g,'<i>$1</i>')
     .replace(/\\^(.+?)\\^/g,'<sup>$1</sup>').replace(/~(.+?)~/g,'<sub>$1</sub>');}
  const items=${data}; const links=[];
  function node(t,d,k){const e=document.createElement('div');e.className='n k-'+(k||'step');
     e.innerHTML='<div class="t">'+md(t)+'</div>'+(d?'<div class="d">'+md(d)+'</div>':'');return e;}
  function connect(from,to){ if(!from.length) return; const merge=from.length>1, fan=to.length>1;
     for(const f of from) for(const t of to) links.push({f:f.el,t,lab:f.lab,merge,fan}); }
  function build(list,parent){ let first=null,last=[];
    for(const it of list){ const r=buildItem(it,parent); if(first===null) first=r.first; connect(last,r.first); last=r.last; }
    return {first:first||[],last}; }
  function buildItem(it,parent){
    if(it.type==='node'){const e=node(it.t,it.d,it.k);parent.appendChild(e);
      return {first:[e], last: it.k==='end'&&false ? [] : [{el:e}]};}
    if(it.type==='q'){const row=document.createElement('div');row.className='qrow';parent.appendChild(row);
      const q=node(it.q,null,'q'); const a=node(it.yes,it.ydet,it.yk||'end'); a.classList.add('ans');
      row.appendChild(q);row.appendChild(a); links.push({f:q,t:a,lab:it.ylab,side:true});
      return {first:[q], last:[{el:q,lab:it.nlab}]};}
    if(it.type==='split'){const row=document.createElement('div');row.className='split';parent.appendChild(row);
      let first=[],last=[];
      it.cols.forEach((col,i)=>{const c=document.createElement('div');c.className='col';row.appendChild(c);
        let seq=col; let r;
        if(it.labels&&it.labels[i]){const p=document.createElement('div');p.className='pill';p.innerHTML=md(it.labels[i]);c.appendChild(p);
          const r2=build(col,c); first.push(p); links.push({f:p,t:r2.first[0],pill:true}); r=r2;}
        else{ r=build(col,c); first.push(...r.first);}
        const lastNode=r.last; // terminal cols: if last node kind end/warn and not last item overall we still allow merge
        last.push(...lastNode);
      });
      return {first,last};}
  }
  const root=document.getElementById('root'); const res=build(items,root);
  // remove merge links into nothing; draw
  const W=document.getElementById('wrap'),S=document.getElementById('lines'),wr=W.getBoundingClientRect();
  S.setAttribute('width',wr.width);S.setAttribute('height',wr.height);
  let h='<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#37474f"/></marker></defs>';
  const R=e=>{const r=e.getBoundingClientRect();return {l:r.left-wr.left,r:r.right-wr.left,t:r.top-wr.top,b:r.bottom-wr.top,cx:r.left-wr.left+r.width/2,cy:r.top-wr.top+r.height/2};};
  for(const L of links){ const a=R(L.f), b=R(L.t);
    if(L.side){ h+='<path d="M'+a.r+','+a.cy+' L'+(b.l-2)+','+b.cy+'" stroke="#37474f" stroke-width="2.4" fill="none" marker-end="url(#ah)"/>';
      h+='<text class="lab" x="'+((a.r+b.l)/2)+'" y="'+(a.cy-7)+'" text-anchor="middle">'+(L.lab||'')+'</text>'; continue; }
    const x1=a.cx,y1=a.b,x2=b.cx,y2=b.t-2; let d;
    if(Math.abs(x1-x2)<2) d='M'+x1+','+y1+' L'+x2+','+y2;
    else { let ym = L.merge ? y2-Math.min(14,(y2-y1)/2) : (L.fan? y1+Math.min(14,(y2-y1)/2) : (L.lab? y2-Math.min(12,(y2-y1)/3) : (y1+y2)/2));
      d='M'+x1+','+y1+' L'+x1+','+ym+' L'+x2+','+ym+' L'+x2+','+y2; }
    h+='<path d="'+d+'" stroke="#37474f" stroke-width="2.4" fill="none" stroke-linejoin="round" marker-end="url(#ah)"/>';
    if(L.lab){ h+='<rect x="'+(x1+5)+'" y="'+(y1+3)+'" width="'+(L.lab.length*8+8)+'" height="16" rx="4" fill="#fff"/>';
      h+='<text class="lab" x="'+(x1+9)+'" y="'+(y1+15)+'">'+L.lab+'</text>'; }
  }
  S.innerHTML=h;
  })();</script></body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 2.5, viewport: { width: 1400, height: 1000 } });
  page.on('pageerror', e => console.log('PAGEERR', e.message));
  const jobs = [];
  for (const L of C.lessons) {
    jobs.push([L.mindmap.id, mindmapHTML(L.mindmap)]);
    for (const f of L.flowcharts) jobs.push([f.id, flowHTML(f)]);
  }
  jobs.push([C.overview.mindmap.id, mindmapHTML(C.overview.mindmap)]);
  jobs.push([C.overview.flow.id, flowHTML(C.overview.flow)]);
  const only = process.argv[2];
  const sizes = {};
  for (const [id, html] of jobs) {
    if (only && !id.startsWith(only)) continue;
    await page.setContent(html, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    const el = await page.$('#wrap');
    const bb = await el.boundingBox();
    await el.screenshot({ path: path.join(OUT, id + '.png') });
    sizes[id] = [Math.round(bb.width), Math.round(bb.height)];
    console.log(id, sizes[id].join('x'));
  }
  if (!only) fs.writeFileSync(path.join(OUT, 'sizes.json'), JSON.stringify(sizes));
  await browser.close();
})();
