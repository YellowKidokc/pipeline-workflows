# MIM SERIES — JSON FILL CONTRACT v0.1

**For:** the API stations / AI crew filling `mimPaperData` for the 21 Math Is Moral papers.
**Target:** one `<script id="mimPaperData" type="application/json">` block per paper page. The shell (`mim/index.html`) renders ONLY from this object. If the JSON is right, the page is right. Never edit the shell to patch bad data.

---

## THE ONE RULE

> **The hiding rule.** The renderer tolerates missing keys — empty sections collapse, dead slots hide. Fill what exists. **Never invent data to complete the grid.** A missing proof is not a gap in the JSON; it is an absent key.

## THE SECOND RULE

> **Story text is verbatim.** The `story.sections[].paras[]` arrays carry the manuscript's own words. Do not summarize, do not improve, do not merge paragraphs. The only allowed markup: `**bold**` and `*italic*`. Smart quotes and em-dashes pass through fine.

---

## KEY TABLE

| key | type | required | notes |
|---|---|---|---|
| `shell_contract` | string | yes | `"mim-series-shell v0.1 · family D blue · 24-key kit + MIM extensions"` — identical on every page |
| `page` | object | yes | `id` ("MIM.00"), `slug`, `series` ("MIM"), `series_id` ("S0042"), `position` (0–20, number), `kicker`, `title`, `subtitle`, `state` (DRAFT/REVIEW/CANON), `version` (free text, e.g. "ROUGH DRAFT · Nov 2, 2026"), `authors` |
| `seo` | object | yes | `title` format: `<Paper Title> — MIM.NN | David Lowe`; `description` one honest sentence |
| `breadcrumbs` | string[] | yes | `["Math Is Moral", "Paper NN · <short role>"]` |
| `statuses` | object[] | yes | six chips, fixed labels: `EXEC`, `EVD`, `A-L4`, `CANON`, `PUB`, `OPEN`. Each: `{label, value, state, note}`. `state` ∈ `none` `warn` `gold` `ok` `bad`. `note` shows on hover only — keep it one line, honest. CANON value is a human ruling (David rules): `draft`/`ruled`/`rejected`. OPEN value = count of open burdens. |
| `mindmap` | object | yes | **Identical on all 21 pages** (the whole series, not this paper). `title`, `subtitle`, `center:{label:"THE GROUND", sub:"outside the system · MIM.18"}`, `papers[]` — 21 entries, each `{n, slug, title, href, needs[], q_out}`. `needs` = the paper's own "Needs:" line as an array of paper numbers (strings, e.g. `["13","16","17"]`). `q_out` = the question this paper hands to the next. |
| `video` | object\|null | yes (nullable) | `null` hides the slot. Present-but-empty: `{present:false, slot_label:"MOTION INTRO", slot_title, slot_caption, src:null}` renders the labeled placeholder. Live: `{present:true, src:"<url or relative path>", slot_label, slot_title}` |
| `audio` | object\|null | yes (nullable) | `null` until David records. Reserved shape: `{src, label}` |
| `story` | object | yes | `sections[]`, each `{h, paras[]}`. `h` = section heading from the manuscript. First paragraph of section 0 gets the drop cap automatically — so section 0 must start with the true opening line. |
| `card` | object | yes | The ledger card: `claim` (the paper's claim in 1–3 sentences), `scripture`, `witnesses`, `boundary` (what this paper does NOT prove — mandatory, never omit), `question_in` ("None — this is the door." for MIM.00), `question_out`. |
| `record` | object | yes | Machine-readable: `role`, `state`, `anchors[]` (four slots: Scripture/Theology/Formal/Life, each `{slot, value, grade}`), `dependencies[]` (MIM.NN list), `hands_to[]` |
| `notes` | object[] | optional | Crew passes. Each `{id, label, counts, body}`. `label` e.g. "FABLE AUDIT · NOV 7 2026". `body` plain text, `\n` for paragraph breaks. Verdict vocabulary only: **HELD / LOCAL / OPEN / REJECTED** at the start of each finding. |
| `navigation` | object | yes | `series_home:{label:"MATH IS MORAL", sub:"THE TWENTY-ONE PAPERS", href:"index.html"}`, `prev` (`null` on MIM.00), `next` (`null` on MIM.20). Prev/next: `{id, title, href}` |
| `stats` | object | yes | `{papers_in_series:21, paper_words:<int>, series_id:"S0042"}` |
| `settings` | object | yes | `{justify:true}` |

## GRADE VOCABULARY (anchors)

- **WIT** — witness/illustration (cyan chip). Stories, scripture, quotes. They illustrate; they do not establish.
- **PART** — partial derivation (orange chip). Some structure shown, gap remains.
- **GAP** — declared gap (rose chip). Named, owned, on the ledger.

Never let a WIT read like a PART. Never let a PART read like a proof. The chip colors are a promise.

## STATUS SEMANTICS (colors are fixed meanings)

- `ok` (green) = passed/run · `gold` = ruled/draft-canon · `warn` (orange) = partial/open · `none` (dim) = not run/internal · `bad` (red) = failed — a failed item stays on the rail, labeled; it is never deleted.

## HONESTY RAILS

1. Every claim in `card.claim` must trace to the paper's own text.
2. `card.boundary` is mandatory and must name what the paper does **not** prove.
3. Quotes in `card.scripture` / `card.witnesses` are verbatim with references.
4. `notes[].body` preserves the reviewing AI's own verdicts, including ones that cut against the paper.
5. If a field would be guessed, omit the key instead.

## VALIDATION CHECKLIST (station must self-check before merge)

- [ ] JSON parses (no trailing commas, apostrophes in strings fine inside double quotes — watch `Mephistopheles' Problem`)
- [ ] `page.position` is a number; `statuses` has exactly 6 entries in the fixed order
- [ ] `mindmap.papers` has 21 entries; every `needs` entry resolves to a real paper number
- [ ] Story paragraph count matches the manuscript
- [ ] `card.boundary` present and non-empty
- [ ] No invented content to fill optional keys

## MERGE FLOW (his pipeline)

`call1_topbar_terms_verification.json` + `call2_claims_proofs_mtl.json` + `call3_adversarial_audit.json` → `merged_page_data.json` → this payload → drop into the shell between `FTP_ZONE:PAGE_DATA:BEGIN/END`. The sandbox pours; it does not promise live API runs.
