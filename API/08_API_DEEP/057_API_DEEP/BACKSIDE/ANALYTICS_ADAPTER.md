# Saved API Deep → individual-paper analytics

`lib/analytics_packet.py` is a read-only adapter over one existing run. It emits a versioned JSON packet for the sibling Rust repo's `api_all/HTML_TEMPLATES/PAPER_ANALYTICS` assembler and optionally a standalone HTML report. It does not run models, change scores or replace `reports.py`.

```
python lib/analytics_packet.py PATH_TO_SAVED_RUN --out NEW_PREVIEW_DIRECTORY --template-dir PATH_TO_PAPER_ANALYTICS
```

`--out` must not already exist. Omit `--template-dir` to export only JSON. The template location is supplied explicitly so code does not contain a machine/drive-specific path. Importing the renderer executes that local assembler: use the reviewed local template directory.

Mappings:

| Page view | Existing inputs |
|---|---|
| Overview | atoms, sentence records, Love/Truth record, run receipt |
| Equation/laws | master_equation.json; existing Master Equation renderer |
| Axioms/arguments | atoms, axiom_nodes, lean4; existing ledger, axiom and Lean renderers |
| Fruits | fruits verdict and sentence record; existing Fruits renderer |
| Coherence | saved coherence assessment and dimensions; other coherence measures remain unavailable |
| Anomalies/tests | saved coherence tensions/contradictions, failed Fruits gates and recorded call errors; no new anomaly pass is claimed |

Existing detail documents are generated in memory through `reports.py` and embedded in sandboxed frames. The original run files and its REPORT.html are untouched. This preserves the established report views while the new shell supplies summary, provenance and review context.

Receipt output hashes are computed from actual saved JSON bytes. The original run's provider, model, prompt hashes, errors, reuse flags and completion time remain attached. Missing prompt history is labeled UNRECORDED, never invented. `template_version` names this adapter's packet mapping, not an assertion about the historical prompt template. Saved model scores are labeled AI-proposed, even when copied from a legacy field called score. Counts from existing arrays are labeled computed. Null outputs and parse errors remain missing/failed, and real zero stays zero.

Source identity is checked against the original path recorded in the run receipt, using the legacy runner's UTF-8 text hash convention. If unavailable or changed, an explicit blocking finding remains; the adapter never substitutes the numbered source copy as proof of original-byte identity. Current output hashes establish which saved objects were adapted, not whether historical cached calls were scientifically correct or the model's source spans were faithful.

The provisional paper identifier is source-hash-derived, not a fabricated permanent Forge UID. Replace it with the registered permanent ID when connecting the paper lifecycle. Forge review persistence/authentication, intermediate checkpoints during a running model chain, additional family adapters and public export integration remain separate work. No reviews are created automatically.

## Automatic completion and local retry

The station now calls `analytics_completion.finish_analytics` after saving its ordinary JSON, receipts and reports. Configure `analytics_template_dir` in `_system/config/paths.json` (or use `ONE_MENU_ANALYTICS_TEMPLATE_DIR`) to name the reviewed `PAPER_ANALYTICS` directory. The current local configuration uses a relative path to the sibling Rust checkout; examples ship a blank value, never a machine-specific path.

Each completed assembly goes into `analytics/<content-and-renderer-hash>/`. Identical reruns reuse the same files. Changed inputs or renderer produce a new directory; old versions remain. `ANALYTICS.html` opens the latest successful local report; `ANALYTICS.latest.json` records its version and paths. `ANALYTICS.status.json` records the latest attempt, including errors. A failed attempt retains earlier successful report versions and API outputs, prints a visible error and marks that paper's process unsuccessful; it does not stop other papers from processing. An assembly failure can be retried locally without paying for another model call:

```
python lib/analytics_completion.py PATH_TO_SAVED_RUN
```

The hook's automatic placement has been compiled and checked in source. Its execution, idempotence and configuration resolution were exercised on an isolated copy of a real saved run. A fresh paid station run has not been performed as part of this integration.

## Rust INBOX / OUTBOX handoff

Configure `analytics_handoff_dir` to the Rust checkout's `PAPER_ANALYTICS` folder. The normal completion hook queues the assembled packet in its INBOX and invokes its local BACKSIDE packager. A successful handoff produces `OUTBOX/<paper>/DONE-<package-hash>/`, containing standalone report HTML, packet JSON, source-result JSON, the original run receipt and a file-hash manifest. No raw call caches or credentials are swept in. The queued packet is preserved in INBOX/_processed; failures retain it in INBOX. The station prints the DONE package path. `--no-handoff` retries only run-local assembly.

The local configuration uses `../../../Rust_AI_API/PAPER_ANALYTICS` relative to API/_system. Runtime inbox/outbox material stays ignored by Git. The packager verifies source-result and receipt hashes again at handoff; a changed saved object fails visibly rather than being packaged under a stale receipt. DONE is an assembled review package, not a publication ruling.
