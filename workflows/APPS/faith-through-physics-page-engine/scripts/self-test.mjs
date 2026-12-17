import { spawnSync } from "node:child_process";
import fs from "node:fs";

const sample = "examples/content/example-support-paper.md";
for (const command of [
  ["scripts/markdown-to-page.mjs", sample],
  ["scripts/render-page.mjs", "--template", "mim-blue", "--json", "out/example-support-paper/page.json"],
  ["scripts/secret-scan.mjs"]
]) {
  const result = spawnSync(process.execPath, command, { stdio: "inherit" });
  if (result.status !== 0) process.exit(result.status || 1);
}
const output = "out/example-support-paper/index.html";
if (!fs.existsSync(output) || fs.statSync(output).size < 100_000) throw new Error("Rendered output is missing or unexpectedly small");
const html = fs.readFileSync(output, "utf8");
if (!html.includes("This example verifies packaging and rendering")) throw new Error("Markdown story content did not reach the blue template payload");
console.log(JSON.stringify({ ok: true, output, bytes: fs.statSync(output).size }, null, 2));

