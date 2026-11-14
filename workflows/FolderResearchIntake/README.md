# Folder Research Intake

General preservation-first workflow for turning any folder into a complete Local Deep Research collection and, optionally, a saved report.

## Start

Double-click `RUN_FOLDER_RESEARCH.bat`.

The wizard asks for the source folder and job name, then displays every planned action before it runs. It recursively inventories documents, hashes them, stages one copy of each byte-unique file, preserves same-name files whose contents differ, and writes provenance receipts. It can then upload the complete snapshot to Local Deep Research, start Ollama embedding, ask Local Deep Research to run a detailed report with its configured LLM, and save the returned Markdown and API payload under `OUTBOX`.

## Safety boundaries

- Original files are never moved, renamed, overwritten, or deleted.
- Exact deduplication is SHA-256 byte equality only.
- Every duplicate occurrence remains in `manifest.jsonl` and `manifest.csv` with its original path.
- Same filename plus different hash always preserves both files.
- Zero-byte files are reported but never automatically deleted.
- Empty folders are only removed after the wizard lists them and the operator types the exact confirmation phrase. Each deletion attempt receives a receipt.
- `DONE` or a completed report means generated, not approved, canonical, or published.

## Storage

- Upload-ready snapshots and receipts: `E:\faiththruphysics-vectors\staging`
- Generated research reports: this workflow's `OUTBOX`
- Local Deep Research still maintains its own active FAISS index. CocoIndex replacement is a separate integration.

## Files

- `BACKSIDE/stage_corpus.py` - recursive inventory, exact deduplication, collision and missing-file reports
- `BACKSIDE/upload_staged_to_ldr.py` - batch upload and Ollama indexing
- `BACKSIDE/run_report.py` - model-independent Local Deep Research report launch, monitoring, and OUTBOX export
- `BACKSIDE/guided_workflow.py` - interactive orchestration
