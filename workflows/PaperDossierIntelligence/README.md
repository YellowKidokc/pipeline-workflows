# Paper Dossier Intelligence

One self-contained HTML control surface for the Math Is Moral paper folders.

`PAPER_DOSSIER_INTELLIGENCE.html` is the authoritative workflow state. Its
`<script type="application/yaml" id="paper-dossier-yaml">` block contains the
machine-readable record. JSON syntax is used inside that block because JSON is
valid YAML 1.2 and can be parsed with Python's standard library.

The scanner is read-only with respect to corpus files. It detects and proposes
channels; it never renames, moves, deletes, canonizes, or overwrites a source.

## Commands

- `1_BUILD_DOSSIER_HTML.bat` — scan the MIM corpus and rebuild the HTML.
- `2_CHECK_ALL_INBOXES.bat` — rebuild and open directly to the inbox view.
- `3_OPEN_DOSSIER_HTML.bat` — open the current dashboard.
- `4_DEEP_CLASSIFY_ONE_FILE.bat` — manually classify one dropped file with DeepSeek and record the proposal in the HTML YAML.
- `5_PREVIEW_VERIFIED_IMPORT.bat` — preview high-confidence channel copies.
- `6_APPLY_VERIFIED_IMPORT.bat` — copy, hash-verify, retain sources, and record receipts in the HTML YAML.
- `INSTALL_DAILY_READOUT_TASK.bat [HH:mm]` — install a daily no-API refresh.

The Deep classifier is intentionally manual. Its output is recorded as a
proposal in the embedded YAML and is never applied as a move or canon decision.

