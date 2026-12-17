# Faith Through Physics Page Engine Launcher

For the visual application, run `OPEN_PAGE_ENGINE_APP.bat`. It opens a local
HTML control panel with paths, template selection, build, and preview.

For the command-line fallback, run `RUN_PAGE_ENGINE.bat` and answer three questions:

1. Which Markdown paper should be rendered?
2. Is there an optional JSON sidecar containing richer structured data?
3. Which page family should be produced?

## Page choices

- **Blue top-bar paper** — the true blue navigation shell with the Markdown article.
- **Black/gold structured MIM paper** — the God-as-root MIM story shell.
- **Full canonical research paper** — the larger 24-key research-paper shell.

The Markdown manuscript is never edited. Generated JSON, article HTML, and the
finished page are written beneath:

`D:\GitHub\faith-through-physics-page-engine\out\<paper-slug>\`

Simple prose can be built from Markdown alone. Claims, proof links, audits,
media, navigation, and other rich controls should be supplied by the optional
JSON sidecar. Missing fields remain hidden rather than being invented.
