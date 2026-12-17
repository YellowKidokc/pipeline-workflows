/* ═══════════════════════════════════════════════════════════════
   series-nav.js — drop into ANY article page of a series.
   Needs the series wrapper loaded first:
     <script src="mda-series.js"></script>
     <script src="series-nav.js"></script>
   Gives the page: a sidebar with "← Series Home", every part grouped
   with the current one highlighted, and Previous / Next at the bottom.
   Optional: <div id="seriesNav"></div> to place the sidebar yourself;
   <body data-part="MDA-02"> to mark the current part by code.
   ═══════════════════════════════════════════════════════════════ */
(function () {
  const S = window.SERIES;
  if (!S) { console.warn('series-nav: load the series wrapper first'); return; }
  const c = S.series.colors || {};
  const esc = s => String(s ?? '').replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));
  const rgb = h => { h = (h || '#d4af37').replace('#', ''); return [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16)).join(','); };

  const css = `
  :root{--sn-a:${c.main || '#d4af37'};--sn-a-rgb:${rgb(c.main)};--sn-a2:${c.second || c.main || '#d4af37'}}
  #sn-side{position:fixed;top:0;left:0;bottom:0;width:250px;overflow-y:auto;background:#0b0b0b;border-right:1px solid #222;
    padding:1.2rem 1rem 2rem;z-index:40;font-family:'Inter',system-ui,sans-serif;scrollbar-width:thin;scrollbar-color:var(--sn-a) transparent}
  body.sn-on{padding-left:250px}
  #sn-side .sn-home{display:block;font:.62rem 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:#8a8a8a;
    text-decoration:none;margin-bottom:.8rem}
  #sn-side .sn-home:hover{color:var(--sn-a)}
  #sn-side .sn-title{font-family:'Crimson Text',Georgia,serif;font-style:italic;font-size:1.15rem;color:var(--sn-a);
    padding-bottom:.8rem;margin-bottom:.4rem;border-bottom:1px solid #222}
  #sn-side .sn-g{font:600 .56rem 'Oswald','Inter',sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--sn-a2);margin:1.1rem 0 .4rem}
  #sn-side a.sn-l{display:flex;gap:.45rem;padding:.32rem .45rem;border-radius:3px;font-size:.78rem;color:#b5b3ae;text-decoration:none;line-height:1.35;border-left:2px solid transparent}
  #sn-side a.sn-l span{font:.58rem 'JetBrains Mono',monospace;color:#5f5f5f;min-width:3.2rem;padding-top:.12rem}
  #sn-side a.sn-l:hover{background:rgba(255,255,255,.04);color:#fff}
  #sn-side a.sn-l.cur{background:rgba(var(--sn-a-rgb),.12);color:var(--sn-a);border-left-color:var(--sn-a)}
  #sn-toggle{display:none;position:fixed;top:.7rem;left:.7rem;z-index:41;background:#111;border:1px solid #333;color:#ddd;border-radius:5px;padding:.35rem .6rem;font:.7rem 'JetBrains Mono',monospace}
  #sn-pn{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;max-width:900px;margin:3rem auto 2rem;padding:0 1.5rem;font-family:'Inter',system-ui,sans-serif}
  #sn-pn a{display:block;background:#111;border:1px solid #222;border-radius:7px;padding:.9rem 1rem;text-decoration:none;color:#e5e3df}
  #sn-pn a:hover{border-color:var(--sn-a)}
  #sn-pn small{display:block;font:.58rem 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--sn-a);margin-bottom:.25rem}
  #sn-pn .nx{text-align:right;grid-column:2}
  @media(max-width:900px){body.sn-on{padding-left:0}#sn-side{transform:translateX(-100%);transition:transform .2s}#sn-side.open{transform:none}#sn-toggle{display:block}}`;
  const st = document.createElement('style'); st.id = 'series-nav-css'; st.textContent = css; document.head.appendChild(st);

  // flatten parts in reading order; find the current one
  const flat = []; S.groups.forEach(g => g.parts.forEach(p => flat.push(Object.assign({ group: g.name }, p))));
  const here = location.pathname.replace(/\/index\.html$/, '/');
  const code = document.body.dataset.part;
  const cur = flat.findIndex(p => (code && p.code === code) || (p.href && here.endsWith(p.href.replace(/^\.?\//, '').replace(/^.*?\/(?=[^/]+$)/, ''))) || here === p.href);

  // sidebar
  const side = document.createElement('nav'); side.id = 'sn-side'; side.setAttribute('aria-label', S.series.title + ' parts');
  let h = `<a class="sn-home" href="${esc(S.series.home)}">← ${esc(S.series.code)} Series Home</a><div class="sn-title">${esc(S.series.title)}</div>`;
  let k = 0;
  S.groups.forEach(g => {
    h += `<div class="sn-g">${esc(g.name)}</div>`;
    g.parts.forEach(p => { h += `<a class="sn-l${k === cur ? ' cur' : ''}" href="${esc(p.href)}"><span>${esc(p.code)}</span>${esc(p.title)}</a>`; k++; });
  });
  side.innerHTML = h;
  const slot = document.getElementById('seriesNav');
  if (slot) { slot.replaceWith(side); side.style.position = 'static'; side.style.width = 'auto'; }
  else { document.body.prepend(side); document.body.classList.add('sn-on'); }
  const tg = document.createElement('button'); tg.id = 'sn-toggle'; tg.textContent = '☰ ' + S.series.code;
  tg.onclick = () => side.classList.toggle('open'); document.body.appendChild(tg);
  const curEl = side.querySelector('.cur'); if (curEl) curEl.scrollIntoView({ block: 'center' });

  // previous / next
  if (cur > -1) {
    const pv = flat[cur - 1], nx = flat[cur + 1];
    const pn = document.createElement('div'); pn.id = 'sn-pn';
    pn.innerHTML = (pv ? `<a href="${esc(pv.href)}"><small>← Previous</small>${esc(pv.title)}</a>` : '<span></span>') +
                   (nx ? `<a class="nx" href="${esc(nx.href)}"><small>Next →</small>${esc(nx.title)}</a>` : '');
    (document.querySelector('main,article') || document.body).appendChild(pn);
  }
})();
