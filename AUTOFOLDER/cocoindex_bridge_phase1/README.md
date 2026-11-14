# Coco registry bridge ? maintained pilot

CocoIndex **1.0.26**, Python 3.11+. Deterministic, no model calls. The bridge
reads Canonization extraction records plus the accepted Canonical Rebuild
registry and emits a lineage-preserving candidate graph.

## Implemented (plan steps 1?6)

- Read-only SQLite snapshots include committed WAL changes. Memoization uses
  consumed rows, never a path alone or the SQLite main-file hash.
- Predicate IDs use `truth_predicates.id`; repeated local predicate numbers do
  not collapse rows. Graph IDs are namespaced by source system/hub/type.
- The accepted pilot projects Work, Version, FileInstance, SourceText, index and
  infrastructure records, retaining human rulings and Nabla UNSET values.
- Per-file text extraction is memoized by path and byte hash. Metadata changes
  do not rerun unchanged extraction. Inputs are checked against recorded hashes.
- Exact byte matches alone produce cross-source links; currently the 14 pilot
  sources remain unlinked to the older paper dataset.
- Unique IDs, edge endpoints and lineage/status are validated before declaring
  targets. Failed extraction, stale inventory or corrupt inputs hold outputs.
- All target/state writes stay in a marked owned home. Source files and reviewed
  metadata are read-only. No canon/Established admission or synchronization call.

## Run

Install this package in a dedicated environment, then:

```powershell
python main.py
```

The tested environment is:
`%LOCALAPPDATA%/David-OS/COCO_READINESS/.venv/Scripts/python.exe`.

Default owned home: `%LOCALAPPDATA%/David-OS/COCO_REGISTRY`.
Outputs: `output/nodes.json`, `edges.json`, `manifest.json`, `validation.json`,
`PREVIEW.md`. Internal state is under `state/`, and `extractions.jsonl` records
actual extraction executions. Existing non-owned folders are refused. The
historical Canonization output directory and old Coco state are not reused.

Environment overrides: `COCO_HOME`, `REGISTRY_DB`, `PILOT_ROOT`,
`THEOPHYSICS_DB`, `AXIOM_NODES_JS`, `DAVID_OS_ROOT`. `PILOT_ROOT` exists for
controlled acceptance fixtures/explicit configuration; no drive scan or broader
hub discovery is performed. The legacy bridge `OUTPUT_DIR` setting is not used
by the main graph exporter.

The default legacy sources remain the existing `theophysics_pipeline.db` and
axiom packet JS. `neo4j` is not required by this local JSON path.

## Acceptance

```powershell
python -m pytest tests/test_acceptance.py -q
```

Five acceptance tests cover unchanged reuse, WAL-only edits, metadata and source
edits, axiom edits, scan-log churn, ID collisions, partial/corrupt inputs, missing
sources, human type rulings, preserved targets on failure and owned-output guards.
The maintained live pilot produced 6,362 nodes and 8,567 edges, with zero duplicate
IDs/dangling edges. An unchanged rerun kept output bytes stable and remained at
13 total text extractions. Source bytes were verified unchanged. The receipt is
in the owned home as `acceptance.json`.

`contradiction_radar.py` is optional and restricted to owned output. Its results
are heuristic review candidates based on mention/modality, never logical proof.

## Boundaries

[COCO_RUN_PLAN.md](COCO_RUN_PLAN.md) and [SYNC_CONTRACT.md](SYNC_CONTRACT.md)
retain the design contract and earlier trial history. Steps 1?6 are implemented;
step 7 (automatic/live FIS connection) and later adapters are not enabled.
The bounded exporter currently projects the aggregate graph; it does not claim
full-corpus per-record scaling or embeddings. Target reconciliation owns only
these generated candidates, never original files or human metadata.
