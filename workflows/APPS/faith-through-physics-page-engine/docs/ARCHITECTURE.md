# Architecture

## What remains uniform

- content identity and provenance;
- page, SEO, navigation, media, claims, boundaries, sources, and audit objects;
- missing-data behavior;
- validation and rendering commands;
- output packaging and regression checks.

## What may vary by template family

- visual hierarchy and colors;
- which optional panels appear;
- series-specific mind maps and navigation;
- article, support-paper, video-page, and landing-page composition;
- additional fields that do not weaken the shared contract.

Uniform code does not mean identical pages. A common core owns parsing,
validation, hiding rules, provenance, and navigation. Template adapters own the
few genuine differences.

## Source hierarchy

1. Markdown is the human-readable manuscript.
2. A JSON sidecar contains structured material Markdown cannot safely express.
3. Generated `page.json` is the normalized build input.
4. Generated HTML is disposable output and must not become the only source.

## Planned adapters

- `mim-blue`: `mimPaperData` contract for MIM support papers.
- `canonical`: `shell-data` 24-key contract for full research papers.
- `landing`: series landing pages.
- `video`: video-first pages that link into the associated paper.

