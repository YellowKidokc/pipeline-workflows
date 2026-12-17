import fs from "node:fs";
import path from "node:path";

const roots = ["README.md", "docs", "scripts", "schemas", "templates", "examples", "provenance", "package.json"];
const patterns = [
  /sk-[A-Za-z0-9_-]{20,}/g,
  /(?:X-FTP-Key|FTP_API_KEY)\s*[:=]\s*["']?(?!replace|process\.env|env\.)[A-Za-z0-9_-]{20,}/gi,
  /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/g
];
const findings = [];
for (const root of roots) walk(root);
if (findings.length) {
  console.error(JSON.stringify({ ok: false, findings }, null, 2));
  process.exit(1);
}
console.log(JSON.stringify({ ok: true, scanned: roots }, null, 2));

function walk(target) {
  if (!fs.existsSync(target)) return;
  const stat = fs.statSync(target);
  if (stat.isDirectory()) for (const name of fs.readdirSync(target)) walk(path.join(target, name));
  else if (stat.size < 5_000_000) {
    const text = fs.readFileSync(target, "utf8");
    for (const pattern of patterns) if (pattern.test(text)) findings.push({ file: target, pattern: pattern.source });
  }
}

