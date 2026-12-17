import fs from "node:fs";
import path from "node:path";

const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, all) => {
  if (v.startsWith("--")) a.push([v.slice(2), all[i + 1]]);
  return a;
}, []));
if (!args.json) throw new Error("Usage: node scripts/render-page.mjs --template blue-topbar|mim-blue|canonical --json out/<slug>/page.json");

const payload = JSON.parse(fs.readFileSync(args.json, "utf8"));
const templateName = args.template || payload.template || "mim-blue";
const articlePath = path.join(path.dirname(args.json), "article.html");
const articleHtml = fs.existsSync(articlePath) ? fs.readFileSync(articlePath, "utf8") : "";
let html;

if (templateName === "blue-topbar") {
  html = fs.readFileSync("templates/blue-topbar/template.html", "utf8");
  const title = payload.page?.title || "Untitled";
  const subtitle = payload.page?.subtitle || payload.seo?.description || "";
  const series = payload.page?.series || "Faith Through Physics";
  const hero = `<div class="hero"><span class="hero-tag">${escapeHtml(series)}</span><h1>${escapeHtml(title)}</h1>${subtitle ? `<p class="lead">${escapeHtml(subtitle)}</p>` : ""}</div>`;
  const article = `${hero}<article class="paper-article">${articleHtml}</article><script id="ftp-page-data" type="application/json">${escapeScriptJson(payload)}</script>`;
  html = html
    .replace(/<span class="series-label">[\s\S]*?<\/span>/i, `<span class="series-label">${escapeHtml(series)}</span>`)
    .replace(/<span class="series-badge">[\s\S]*?<\/span>/i, `<span class="series-badge">${escapeHtml(series)}</span>`)
    .replace(/<!-- ═+ -->\s*<!-- PAGE CONTENT GOES HERE[\s\S]*?(?=<!-- ── BOTTOM NAV ── -->)/, article)
    .replace("</style>", `.paper-article{max-width:780px;margin:0 auto 5rem;font-family:'Crimson Text',Georgia,serif;font-size:1.18rem;line-height:1.9;color:var(--text)}\n.paper-article h1{display:none}.paper-article h2,.paper-article h3{font-family:'Oswald',sans-serif;color:white;line-height:1.25;margin:2.8rem 0 1rem}.paper-article h2{font-size:1.75rem;border-bottom:1px solid var(--border);padding-bottom:.55rem}.paper-article p{margin:0 0 1.25rem}.paper-article strong{color:var(--accent-l)}.paper-article em{color:var(--text-d)}\n</style>`);
} else if (templateName === "canonical") {
  html = fs.readFileSync("templates/canonical-shell/ftp-shell-template.html", "utf8")
    .replace("%%SHELL_DATA_JSON%%", escapeScriptJson(payload))
    .replace("%%READER_LAYER_COLLEGE%%", articleHtml)
    .replace("%%READER_LAYER_HIGHSCHOOL%%", "")
    .replace("%%READER_LAYER_PHD%%", "")
    .replace("%%FTP_SEO%%", "");
} else if (templateName === "mim-blue") {
  html = fs.readFileSync("templates/mim-blue/god-as-root.html", "utf8");
  const json = escapeScriptJson(payload);
  const scriptPattern = /(<script[^>]+id=["']mimPaperData["'][^>]*>)[\s\S]*?(<\/script>)/i;
  if (scriptPattern.test(html)) html = html.replace(scriptPattern, `$1\n${json}\n$2`);
  else {
    const start = "<!-- FTP_ZONE:PAGE_DATA START role=canonical_payload -->";
    const end = "<!-- FTP_ZONE:PAGE_DATA END -->";
    if (!html.includes(start) || !html.includes(end)) throw new Error("MIM template has no recognized JSON insertion point");
    html = html.replace(new RegExp(`${escapeRegex(start)}[\\s\\S]*?${escapeRegex(end)}`), `${start}\n<script id="mimPaperData" type="application/json">\n${json}\n</script>\n${end}`);
  }
} else throw new Error(`Unknown template: ${templateName}`);

const title = payload.page?.title || "Untitled";
html = html.replace(/<title>[\s\S]*?<\/title>/i, `<title>${escapeHtml(title)}</title>`);
const out = args.out || path.join(path.dirname(args.json), "index.html");
fs.writeFileSync(out, html);
console.log(JSON.stringify({ ok: true, template: templateName, out, bytes: Buffer.byteLength(html) }, null, 2));

function escapeScriptJson(value) { return JSON.stringify(value, null, 2).replace(/<\//g, "<\\/"); }
function escapeHtml(value) { return String(value).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
function escapeRegex(value) { return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }

