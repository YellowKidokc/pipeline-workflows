// ═══════════════════════════════════════════════════════════════════════════
// ftp-render — FaithThruPhysics canonical shell renderer v1.0.0
//
// One shell, one JSON payload, every page consistent — now as an API.
// The canonical template lives in KV (__template__). Pages live in KV
// (page:<slug>). The Worker pours payload + article HTML into the template
// server-side, so delivered pages are complete static HTML (SEO-safe,
// no client fetch needed).
//
// ROUTES
//   GET  /                     service info
//   GET  /api/template         template status (public metadata)
//   POST /api/template         replace canonical template   [auth] {html}
//   POST /render               render once, return HTML     [auth] {payload, articleHtml?}
//                              ?report=1 -> {html, report} JSON instead
//   GET  /api/pages            list stored page slugs
//   POST /api/pages/:slug      store page                   [auth] {payload, articleHtml?}
//   GET  /api/pages/:slug      stored record (payload + report)
//   GET  /p/:slug              rendered page (public)
//
// AUTH: header X-FTP-Key must equal the FTP_API_KEY secret. Reads are public,
// writes are not. CORS is open so any AI sandbox can call it.
// ═══════════════════════════════════════════════════════════════════════════

const TEMPLATE_KEY = "__template__";
const TEMPLATE_META_KEY = "__template_meta__";
const PAGE_PREFIX = "page:";
const VERSION = "1.0.0";

const LAYER_META = {
  highschool: { label: "High School / Easy Translation", role: "easy_translation",     slot: "article.layer.highschool" },
  college:    { label: "College / Standard Article",     role: "standard_article",     slot: "article.layer.college" },
  phd:        { label: "PhD / Technical Translation",    role: "academic_translation", slot: "article.layer.phd" },
};

const SITE_ORIGIN = "https://faiththruphysics.com";

/* ── helpers ─────────────────────────────────────────────────────────────── */

function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"]/g, c =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}
function safeJson(obj) { return JSON.stringify(obj, null, 2).replace(/</g, "\\u003c"); }
function abs(url) {
  if (!url) return undefined;
  if (/^https?:\/\//i.test(url)) return url;
  return SITE_ORIGIN + (url.startsWith("/") ? url : "/" + url);
}
function cors(res) {
  const h = new Headers(res.headers);
  h.set("Access-Control-Allow-Origin", "*");
  h.set("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  h.set("Access-Control-Allow-Headers", "Content-Type, X-FTP-Key");
  return new Response(res.body, { status: res.status, headers: h });
}
function json(obj, status) {
  return cors(new Response(JSON.stringify(obj, null, 2), {
    status: status || 200,
    headers: { "Content-Type": "application/json; charset=utf-8" },
  }));
}
function htmlRes(html, status) {
  return cors(new Response(html, {
    status: status || 200,
    headers: { "Content-Type": "text/html; charset=utf-8" },
  }));
}
function requireKey(request, env) {
  if (!env.FTP_API_KEY) {
    return json({ ok: false, error: "FTP_API_KEY secret is not set on this Worker. Set it, then retry." }, 500);
  }
  const key = request.headers.get("X-FTP-Key") || "";
  if (key !== env.FTP_API_KEY) {
    return json({ ok: false, error: "Missing or wrong X-FTP-Key header." }, 401);
  }
  return null;
}

/* ── SEO block (mirrors the canonical FTP_SEO structure) ─────────────────── */

function seoBlock(p) {
  const seo = p.seo || {};
  const pg = p.page || {};
  const title = seo.title || ((pg.title || "Untitled") + " | David Lowe");
  const desc = seo.description || pg.subtitle || "";
  const ogDesc = seo.ogDescription || desc;
  const url = seo.canonicalUrl || "";
  const kw = Array.isArray(seo.keywords) ? seo.keywords.join(", ") : (seo.keywords || "");
  const dp = seo.datePublished || pg.date || "";
  const dm = seo.dateModified || dp;
  const schemaType = seo.schemaType || "Article";
  const author = pg.author || "David Lowe";
  const crumbs = (p.breadcrumbs || []).map((b, i) => {
    const item = { "@type": "ListItem", position: i + 1, name: b.label };
    const u = abs(b.url);
    if (u) item.item = u;
    return item;
  });
  const articleSchema = {
    "@context": "https://schema.org", "@type": schemaType,
    headline: pg.title || title.replace(/ \| David Lowe$/, ""),
    description: desc,
    author: { "@type": "Person", name: author },
    datePublished: dp, dateModified: dm,
    mainEntityOfPage: url,
  };
  const crumbSchema = { "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: crumbs };
  return [
    "<title>" + esc(title) + "</title>",
    '<meta name="description" content="' + esc(desc) + '"/>',
    kw ? '<meta name="keywords" content="' + esc(kw) + '"/>' : "",
    url ? '<link rel="canonical" href="' + esc(url) + '"/>' : "",
    '<meta property="og:type" content="article"/>',
    '<meta property="og:title" content="' + esc(title) + '"/>',
    '<meta property="og:description" content="' + esc(ogDesc) + '"/>',
    url ? '<meta property="og:url" content="' + esc(url) + '"/>' : "",
    dp ? '<meta property="article:published_time" content="' + esc(dp) + '"/>' : "",
    dm ? '<meta property="article:modified_time" content="' + esc(dm) + '"/>' : "",
    '<meta name="twitter:card" content="summary"/>',
    '<meta name="twitter:title" content="' + esc(title) + '"/>',
    '<meta name="twitter:description" content="' + esc(ogDesc) + '"/>',
    '<script type="application/ld+json" data-schema="article" data-shell-zone="seo" data-shell-role="article_schema" data-json-source="seo" data-rail-code="16O">\n'
      + safeJson(articleSchema) + "\n</script>",
    '<script type="application/ld+json" data-schema="breadcrumbs" data-shell-zone="seo" data-shell-role="breadcrumb_schema" data-json-source="breadcrumbs" data-rail-code="16O">\n'
      + safeJson(crumbSchema) + "\n</script>",
  ].filter(Boolean).join("\n");
}

/* ── reader layers ───────────────────────────────────────────────────────── */

function layerSection(name, payload, articleHtml, report) {
  const meta = LAYER_META[name];
  const rl = (payload.reader_layers && payload.reader_layers[name]) || {};
  const status = (rl.status || "pending").toLowerCase();
  const label = rl.label || meta.label;
  let html = rl.html || "";
  if (name === "college" && articleHtml) html = articleHtml;
  const hasContent = html && html !== "INLINE_CONTENT_SLOT";
  const ready = status === "ready" && hasContent;
  let body;
  if (ready) {
    body = html;
  } else {
    if (status === "ready" && !hasContent) {
      report.warnings.push("reader_layers." + name + " is marked ready but has no HTML — rendered as pending.");
    }
    body = '<p>This reading layer has not yet been generated for this page. The full payload reserves this slot; when <code>reader_layers.'
      + name + ".html</code> ships, it renders here with no template edits.</p>";
  }
  return '<!-- READER LAYER: ' + label + " — status from reader_layers." + name + " -->\n"
    + '    <section class="ftp-reader-layer" data-reader-layer="' + name + '"\n'
    + '             data-shell-zone="reader_layer" data-shell-role="' + meta.role + '"\n'
    + '             data-json-source="reader_layers.' + name + '" data-output-slot="' + meta.slot + '"\n'
    + '             data-rail-code="9R" data-shell-status="' + (ready ? "ready" : status) + '">\n'
    + '      <div class="ftp-reader-layer-label">' + esc(label) + (ready ? "" : " — Pending") + "</div>\n"
    + body + "\n    </section>";
}

/* ── validation report (the pour receipt) ────────────────────────────────── */

function validate(payload, articleHtml) {
  const report = { ok: true, errors: [], warnings: [], checks: {} };
  const pg = payload.page || {};
  if (!pg.title) report.errors.push("payload.page.title is missing");
  if (!payload.seo || !payload.seo.canonicalUrl) report.warnings.push("seo.canonicalUrl is missing");
  const claims = payload.claims || [];
  const claimIds = new Set(claims.map(c => c.id));
  const html = articleHtml || ((payload.reader_layers || {}).college || {}).html || "";
  const anchored = new Set();
  const re = /data-claim="([^"]+)"/g;
  let m;
  while ((m = re.exec(html))) anchored.add(m[1]);
  const orphanAnchors = [...anchored].filter(id => !claimIds.has(id));
  if (orphanAnchors.length) report.errors.push("anchors with no matching claim: " + orphanAnchors.join(", "));
  const unanchored = claims.filter(c => !anchored.has(c.id)).map(c => c.id);
  report.checks.claims = { total: claims.length, anchored: anchored.size, unanchored };
  const proofRefs = [];
  (payload.proofs || []).forEach(pr => (pr.claimIds || []).forEach(id => proofRefs.push(pr.id + "->" + id)));
  const badProofRefs = proofRefs.filter(s => !claimIds.has(s.split("->")[1]));
  if (badProofRefs.length) report.errors.push("proofs reference unknown claims: " + badProofRefs.join(", "));
  const badMtl = [];
  (payload.mtl || []).forEach(u => (u.claimIds || []).forEach(id => { if (!claimIds.has(id)) badMtl.push(u.id + "->" + id); }));
  if (badMtl.length) report.errors.push("mtl units reference unknown claims: " + badMtl.join(", "));
  report.checks.proofs = (payload.proofs || []).length;
  report.checks.mtl = (payload.mtl || []).length;
  report.checks.terms = (payload.terms || []).length;
  report.ok = report.errors.length === 0;
  return report;
}

/* ── the pour ────────────────────────────────────────────────────────────── */

function renderPage(tpl, payload, articleHtml) {
  const report = validate(payload, articleHtml);
  if (!tpl.includes("%%SHELL_DATA_JSON%%")) report.errors.push("template missing %%SHELL_DATA_JSON%% token");
  for (const t of ["%%FTP_SEO%%", "%%READER_LAYER_HIGHSCHOOL%%", "%%READER_LAYER_COLLEGE%%", "%%READER_LAYER_PHD%%"]) {
    if (!tpl.includes(t)) report.errors.push("template missing " + t + " token");
  }
  if (!report.ok) return { html: null, report };
  let html = tpl
    .replace(/(<!-- FTP_SEO:START[^\n]*-->)[\s\S]*?(<!-- FTP_SEO:END -->)/, "$1\n" + seoBlock(payload) + "\n$2")
    .replace(/(<script id="shell-data"[^>]*?type="application\/json"[^>]*>)[\s\S]*?(<\/script>)/,
             (mm, open, close) => open + "\n" + safeJson(payload) + "\n" + close)
    .replace("%%READER_LAYER_HIGHSCHOOL%%", layerSection("highschool", payload, null, report))
    .replace("%%READER_LAYER_COLLEGE%%", layerSection("college", payload, articleHtml, report))
    .replace("%%READER_LAYER_PHD%%", layerSection("phd", payload, null, report));
  report.bytes = html.length;
  return { html, report };
}

/* ── router ──────────────────────────────────────────────────────────────── */

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, "") || "/";
    const method = request.method;
    if (method === "OPTIONS") return cors(new Response(null, { status: 204 }));

    try {
      if (path === "/" || path === "/health") {
        const meta = await env.FTP_PAGES.get(TEMPLATE_META_KEY, "json");
        return json({
          ok: true, service: "ftp-render", version: VERSION,
          template: meta || { present: false },
          endpoints: [
            "POST /render {payload, articleHtml?} (?report=1 for JSON)",
            "POST /api/template {html}",
            "GET  /api/template",
            "POST /api/pages/:slug {payload, articleHtml?}",
            "GET  /api/pages  |  GET /api/pages/:slug",
            "GET  /p/:slug  (rendered page, public)",
          ],
          auth: "writes need header X-FTP-Key",
        });
      }

      if (path === "/api/template" && method === "GET") {
        const meta = await env.FTP_PAGES.get(TEMPLATE_META_KEY, "json");
        return json(meta ? { ok: true, ...meta } : { ok: false, error: "no template stored yet" }, meta ? 200 : 404);
      }

      if (path === "/api/template" && method === "POST") {
        const auth = requireKey(request, env); if (auth) return auth;
        const body = await request.json().catch(() => null);
        const html = body && body.html;
        if (!html || typeof html !== "string") return json({ ok: false, error: "body must be {html: string}" }, 400);
        const need = ["%%FTP_SEO%%", "%%SHELL_DATA_JSON%%", "%%READER_LAYER_HIGHSCHOOL%%", "%%READER_LAYER_COLLEGE%%", "%%READER_LAYER_PHD%%", "FTP_CONTENT_SLOT:START", "FTP_CONTENT_SLOT:END"];
        const missing = need.filter(t => !html.includes(t));
        if (missing.length) return json({ ok: false, error: "template rejected; missing tokens: " + missing.join(", ") }, 422);
        await env.FTP_PAGES.put(TEMPLATE_KEY, html);
        const meta = { present: true, bytes: html.length, updatedAt: new Date().toISOString(), version: body.templateVersion || "unknown" };
        await env.FTP_PAGES.put(TEMPLATE_META_KEY, JSON.stringify(meta));
        return json({ ok: true, ...meta });
      }

      if (path === "/render" && method === "POST") {
        const auth = requireKey(request, env); if (auth) return auth;
        const tpl = await env.FTP_PAGES.get(TEMPLATE_KEY, "text");
        if (!tpl) return json({ ok: false, error: "no template stored; POST /api/template first" }, 503);
        const body = await request.json().catch(() => null);
        if (!body || !body.payload) return json({ ok: false, error: "body must be {payload: {...}, articleHtml?: string}" }, 400);
        const { html, report } = renderPage(tpl, body.payload, body.articleHtml || "");
        if (!html) return json({ ok: false, report }, 422);
        if (url.searchParams.get("report") === "1") return json({ ok: true, report, html });
        return htmlRes(html);
      }

      if (path === "/api/pages" && method === "GET") {
        const list = await env.FTP_PAGES.list({ prefix: PAGE_PREFIX });
        return json({ ok: true, pages: list.keys.map(k => k.name.slice(PAGE_PREFIX.length)) });
      }

      const mPage = path.match(/^\/api\/pages\/([A-Za-z0-9._-]+)$/);
      if (mPage && method === "POST") {
        const auth = requireKey(request, env); if (auth) return auth;
        const slug = mPage[1];
        const tpl = await env.FTP_PAGES.get(TEMPLATE_KEY, "text");
        if (!tpl) return json({ ok: false, error: "no template stored; POST /api/template first" }, 503);
        const body = await request.json().catch(() => null);
        if (!body || !body.payload) return json({ ok: false, error: "body must be {payload: {...}, articleHtml?: string}" }, 400);
        if (JSON.stringify(body).length > 8 * 1024 * 1024) return json({ ok: false, error: "page too large (>8MB)" }, 413);
        const { html, report } = renderPage(tpl, body.payload, body.articleHtml || "");
        if (!html) return json({ ok: false, slug, report }, 422);
        const record = { slug, payload: body.payload, articleHtml: body.articleHtml || "", report, updatedAt: new Date().toISOString() };
        await env.FTP_PAGES.put(PAGE_PREFIX + slug, JSON.stringify(record));
        return json({ ok: true, slug, url: "/p/" + slug + "/", bytes: html.length, report });
      }

      if (mPage && method === "GET") {
        const rec = await env.FTP_PAGES.get(PAGE_PREFIX + mPage[1], "json");
        if (!rec) return json({ ok: false, error: "page not found: " + mPage[1] }, 404);
        return json({ ok: true, slug: rec.slug, updatedAt: rec.updatedAt, report: rec.report, payload: rec.payload, articleHtml: rec.articleHtml });
      }

      const mView = path.match(/^\/p\/([A-Za-z0-9._-]+)$/);
      if (mView && method === "GET") {
        const tpl = await env.FTP_PAGES.get(TEMPLATE_KEY, "text");
        if (!tpl) return json({ ok: false, error: "no template stored; POST /api/template first" }, 503);
        const rec = await env.FTP_PAGES.get(PAGE_PREFIX + mView[1], "json");
        if (!rec) return json({ ok: false, error: "page not found: " + mView[1] }, 404);
        const { html, report } = renderPage(tpl, rec.payload, rec.articleHtml);
        if (!html) return json({ ok: false, report }, 422);
        return htmlRes(html);
      }

      return json({ ok: false, error: "not found", path }, 404);
    } catch (e) {
      return json({ ok: false, error: "internal: " + (e && e.message ? e.message : String(e)) }, 500);
    }
  },
};
