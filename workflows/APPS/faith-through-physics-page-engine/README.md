# Faith Through Physics Page Engine

One content pipeline, several visual templates.

The manuscript remains Markdown. A build step converts its explicit metadata and
verbatim body into JSON plus article HTML. A renderer then pours those artifacts
into the selected shell. Missing data stays missing; templates must hide empty
controls instead of inventing content.

## Included template families

- `templates/mim-blue/` — the blue MIM support-paper shell and its fill contract.
- `templates/blue-topbar/` — reusable blue navigation, styles, and page examples.
- `templates/canonical-shell/` — the 24-key canonical paper shell and Worker source.
- `examples/math-is-moral/` — the preserved Math Is Moral draft launcher.

These are preserved inputs, not yet one falsely unified template. The shared
contract will grow around what they genuinely have in common.

## Content flow

```text
paper.md + optional paper.json
          |
          v
scripts/markdown-to-page.mjs
          |
          +-- page.json       machine-readable content
          +-- article.html    verbatim manuscript body
          |
          v
scripts/render-page.mjs --template mim-blue|canonical
          |
          v
out/<slug>.html
```

Markdown front matter supplies facts that are truly present. A JSON sidecar may
add richer claims, proofs, audits, media, and navigation. The converter never
asks an AI to guess absent fields.

## Quick start

Requires Node.js 18 or newer. No npm install is needed for the first local tools.

```powershell
node scripts/markdown-to-page.mjs examples/content/example-support-paper.md
node scripts/render-page.mjs --template mim-blue --json out/example-support-paper/page.json
```

## Publication status

This is a local packaging repository. It has not been pushed to GitHub. Before
remote publication, rotate any previously exposed deployment credential and run
the secret scan. Runtime credentials belong in environment variables, never in
committed documentation or payloads.

## Governing rules

1. Preserve manuscript wording and source lineage.
2. JSON controls presentation; it does not replace the manuscript.
3. Do not patch a shared shell to conceal bad page data.
4. Empty data hides its UI; it is never fabricated to complete a layout.
5. Claims, proofs, objections, boundaries, and canon status remain distinct.
6. A template change must be regression-tested against every included family.

