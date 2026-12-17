import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { spawn } from "node:child_process";

const root = path.dirname(new URL(import.meta.url).pathname.replace(/^\/(.:)/, "$1"));
const host = "127.0.0.1";
const port = Number(process.env.FTP_PAGE_ENGINE_PORT || 8971);

const server = http.createServer(async (req, res) => {
  try {
    if (req.method === "GET" && req.url === "/") return sendFile(res, path.join(root, "web", "index.html"), "text/html; charset=utf-8");
    if (req.method === "GET" && req.url === "/api/health") return json(res, 200, { ok: true, name: "Faith Through Physics Page Engine", port });
    if (req.method === "POST" && req.url === "/api/build") {
      const body = await readJson(req);
      const markdown = String(body.markdown || "").trim();
      const sidecar = String(body.sidecar || "").trim();
      const template = String(body.template || "mim-blue");
      if (!fs.existsSync(markdown) || !fs.statSync(markdown).isFile()) return json(res, 400, { ok: false, error: "Markdown file not found" });
      if (sidecar && (!fs.existsSync(sidecar) || !fs.statSync(sidecar).isFile())) return json(res, 400, { ok: false, error: "JSON sidecar not found" });
      if (!["blue-topbar", "mim-blue", "canonical"].includes(template)) return json(res, 400, { ok: false, error: "Unknown template" });

      const ingestArgs = ["scripts/markdown-to-page.mjs", markdown];
      if (sidecar) ingestArgs.push(sidecar);
      const ingest = await runNode(ingestArgs);
      if (ingest.code !== 0) return json(res, 422, { ok: false, stage: "ingest", ...ingest });
      const receipt = JSON.parse(ingest.stdout);
      const pageJson = path.join(receipt.outDir, "page.json");
      const output = path.join(receipt.outDir, "index.html");
      const render = await runNode(["scripts/render-page.mjs", "--template", template, "--json", pageJson, "--out", output]);
      if (render.code !== 0) return json(res, 422, { ok: false, stage: "render", ...render });
      return json(res, 200, { ok: true, template, slug: receipt.slug, output, preview: `/preview/${encodeURIComponent(receipt.slug)}` });
    }
    if (req.method === "GET" && req.url.startsWith("/preview/")) {
      const slug = decodeURIComponent(req.url.slice("/preview/".length));
      if (!/^[a-z0-9-]+$/.test(slug)) return json(res, 400, { ok: false, error: "Invalid slug" });
      return sendFile(res, path.join(root, "out", slug, "index.html"), "text/html; charset=utf-8");
    }
    json(res, 404, { ok: false, error: "Not found" });
  } catch (error) {
    json(res, 500, { ok: false, error: error.message });
  }
});

server.listen(port, host, () => console.log(`Faith Through Physics Page Engine: http://${host}:${port}/`));

function runNode(args) {
  return new Promise(resolve => {
    const child = spawn(process.execPath, args, { cwd: root, windowsHide: true });
    let stdout = "";
    let stderr = "";
    child.stdout.on("data", chunk => stdout += chunk);
    child.stderr.on("data", chunk => stderr += chunk);
    child.on("close", code => resolve({ code, stdout: stdout.trim(), stderr: stderr.trim() }));
  });
}

function sendFile(res, file, type) {
  if (!fs.existsSync(file)) return json(res, 404, { ok: false, error: "File not found" });
  res.writeHead(200, { "Content-Type": type, "Cache-Control": "no-store" });
  fs.createReadStream(file).pipe(res);
}

function json(res, status, value) {
  res.writeHead(status, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
  res.end(JSON.stringify(value, null, 2));
}

function readJson(req) {
  return new Promise((resolve, reject) => {
    let body = "";
    req.on("data", chunk => {
      body += chunk;
      if (body.length > 1_000_000) req.destroy(new Error("Request too large"));
    });
    req.on("end", () => { try { resolve(JSON.parse(body || "{}")); } catch { reject(new Error("Invalid JSON request")); } });
    req.on("error", reject);
  });
}

