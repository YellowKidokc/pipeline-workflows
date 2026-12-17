import fs from "node:fs";
import path from "node:path";

const input = process.argv[2];
if (!input) throw new Error("Usage: node scripts/markdown-to-page.mjs <paper.md> [sidecar.json]");

const raw = fs.readFileSync(input, "utf8").replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n");
const sidecarPath = process.argv[3] || input.replace(/\.md$/i, ".json");
const { meta, body } = splitFrontMatter(raw);
const sidecar = fs.existsSync(sidecarPath) ? JSON.parse(fs.readFileSync(sidecarPath, "utf8")) : {};
const title = meta.title || firstHeading(body) || path.basename(input, path.extname(input));
const slug = meta.slug || slugify(title);
const story = markdownToStory(body);
const page = deepMerge({
  source: {
    markdown: path.resolve(input),
    sidecar: fs.existsSync(sidecarPath) ? path.resolve(sidecarPath) : null,
    generated_at: new Date().toISOString()
  },
  page: {
    id: meta.id || undefined,
    series: meta.series || undefined,
    title,
    subtitle: meta.subtitle || undefined,
    slug,
    state: meta.state || "DRAFT",
    authors: splitList(meta.authors || meta.author)
  },
  seo: {
    title: meta.seo_title || title,
    description: meta.description || undefined
  },
  story,
  template: meta.template || "mim-blue"
}, sidecar);

pruneUndefined(page);
const articleHtml = markdownToSafeHtml(body);
const outDir = path.join(process.cwd(), "out", slug);
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, "page.json"), JSON.stringify(page, null, 2) + "\n");
fs.writeFileSync(path.join(outDir, "article.html"), articleHtml + "\n");
console.log(JSON.stringify({ ok: true, slug, outDir, sidecarUsed: fs.existsSync(sidecarPath) }, null, 2));

function splitFrontMatter(text) {
  if (!text.startsWith("---\n")) return { meta: {}, body: text };
  const end = text.indexOf("\n---\n", 4);
  if (end < 0) return { meta: {}, body: text };
  const meta = {};
  for (const line of text.slice(4, end).split(/\r?\n/)) {
    const match = line.match(/^([A-Za-z0-9_-]+):\s*(.*)$/);
    if (match) meta[match[1]] = match[2].replace(/^['"]|['"]$/g, "");
  }
  return { meta, body: text.slice(end + 5) };
}

function firstHeading(text) {
  return text.match(/^#\s+(.+)$/m)?.[1]?.trim();
}

function splitList(value) {
  return value ? String(value).split(",").map(v => v.trim()).filter(Boolean) : [];
}

function slugify(value) {
  return String(value).toLowerCase().normalize("NFKD").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}

function escapeHtml(value) {
  return value.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function inline(text) {
  return escapeHtml(text).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>").replace(/\*(.+?)\*/g, "<em>$1</em>");
}

function markdownToSafeHtml(text) {
  const blocks = [];
  let paragraph = [];
  const flush = () => { if (paragraph.length) blocks.push(`<p>${inline(paragraph.join(" "))}</p>`); paragraph = []; };
  for (const line of text.split(/\r?\n/)) {
    const h = line.match(/^(#{1,6})\s+(.+)$/);
    if (h) { flush(); blocks.push(`<h${h[1].length}>${inline(h[2])}</h${h[1].length}>`); }
    else if (!line.trim()) flush();
    else paragraph.push(line.trim());
  }
  flush();
  return blocks.join("\n");
}

function markdownToStory(text) {
  const sections = [];
  let current = { h: "", paras: [] };
  let paragraph = [];
  const flushParagraph = () => {
    if (paragraph.length) current.paras.push(paragraph.join(" "));
    paragraph = [];
  };
  const flushSection = () => {
    flushParagraph();
    if (current.h || current.paras.length) sections.push(current);
  };
  for (const line of text.split(/\r?\n/)) {
    const heading = line.match(/^#{1,6}\s+(.+)$/);
    if (heading) {
      flushSection();
      current = { h: heading[1].trim(), paras: [] };
    } else if (!line.trim()) flushParagraph();
    else paragraph.push(line.trim());
  }
  flushSection();
  return { sections };
}

function deepMerge(base, extra) {
  if (!extra || typeof extra !== "object" || Array.isArray(extra)) return extra ?? base;
  const out = { ...base };
  for (const [key, value] of Object.entries(extra)) {
    out[key] = value && typeof value === "object" && !Array.isArray(value)
      ? deepMerge(base?.[key] || {}, value)
      : value;
  }
  return out;
}

function pruneUndefined(value) {
  if (!value || typeof value !== "object") return;
  for (const key of Object.keys(value)) {
    if (value[key] === undefined || value[key] === null || value[key] === "") delete value[key];
    else pruneUndefined(value[key]);
  }
}

