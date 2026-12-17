# APPS — portable app ports

Each folder here is a self-contained app that runs on any Windows machine with
**Node.js 20+** (and nothing else, except where noted). Dependencies are never
committed — the first `RUN.bat` does `npm ci` for you.

| App | What it is | How to start |
|---|---|---|
| `FIS-GUI` | Kimi FIS Dashboard — the File Intelligence Hub (includes the Click-Down Atlas at `/atlas/` and the App Intake at `/apps/`) | `FIS-GUI\RUN.bat` → http://127.0.0.1:3000 |
| `AXIOM-REACT` | **The Iron Chain** — the axiom navigator (flagship) | `AXIOM-REACT\RUN.bat` → http://127.0.0.1:5001 |
| `Coherence-Factor` | Moral Coherence Project (physics of cultural decoherence) | `Coherence-Factor\RUN.bat` → http://127.0.0.1:5000 |
| `Kimi-Agent-Cloudflare-Modular-Template` | Cloudflare-style template app (Vite/React) | `npm ci` then `npx vite` → http://127.0.0.1:5173 |
| `Kimi-Agent-Deployment-v1_2` | Static build ("Theophysics Engine v2") | serve with any static server, e.g. `python -m http.server 5174` |
| `faith-through-physics-page-engine` | **Page Assembler** — Markdown + JSON sidecar → finished HTML in three page families (blue top-bar / black-gold MIM / canonical research). Zero dependencies, `node server.mjs` → http://127.0.0.1:8971 | `RUN.bat` inside the folder |

## House rule (the .APP rhythm)

Test an app in its home first. When it works, copy the source here (minus
`node_modules`), add a `RUN.bat` + a row in this table, and archive the
original to `ZZZ DONE` on the share. This folder is the live, portable copy;
the share is the archive.

## Notes

- Ports are fixed per app so they can all run at once: FIS 3000 · Coherence 5000 · Iron Chain 5001 · Template 5173.
- `FIS-GUI` expects the FIS API on `localhost:10000` for live data; without it the pages use their designed fallbacks.
- The **Consilient house** (the evidence atlas + ISO registry) lives next door at `..\CONSILIENT\` — pure HTML, no build, open `index.html`.
