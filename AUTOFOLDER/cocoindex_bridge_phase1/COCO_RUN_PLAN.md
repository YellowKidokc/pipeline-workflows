# CocoIndex run plan — registry-backed pilot

Status: steps 1–6 implemented and acceptance-tested 2026-11-01 under David's
next-task instruction. The maintained bridge has run manually on the accepted
pilot. Automatic/live folder-hub connection (step 7) is not enabled. The runtime
evidence section below records the earlier readiness trial, before those fixes
were promoted; see README.md and owned acceptance.json for the maintained run.

## What is already here

The existing `main.py`, `schema.py` and `contradiction_radar.py` provide a
deterministic CocoIndex v1 graph projection over previously extracted Canonization
records. This is a usable starting point, not a new classifier or canon authority.
Its current inputs are the Canonization `papers` / `truth_predicates` tables and
`axiom-all-nodes.js`; they are not the new Stage 1 work/version registry.

Live read-only checks found:

- 424 paper records and 3,166 predicate records in
  `D:\GitHub\Canonizationv1\theophysics_pipeline.db`.
- 356 axiom nodes in the existing packet file.
- 14 physical pilot files in the Stage 1 registry, with 12 proposed works,
  one infrastructure entity and one index entity.
- Zero exact SHA-256 matches between those 14 files and the 424 old paper rows.
  They cannot currently be joined as identical sources.

## Runtime evidence

CocoIndex was absent from system Python and the FIS environment. An isolated
environment was created at:

`%LOCALAPPDATA%\David-OS\COCO_READINESS\.venv`

It runs Python 3.12 and CocoIndex **1.0.26**. No packages were added to the live
FIS service's environment for this investigation. No PostgreSQL, Neo4j, embeddings
or model API is required for the existing JSON graph projection. `neo4j` is listed
in the bridge's historical dependencies but is not imported by this JSON path.

The trial copied bridge source, SQLite inputs via the SQLite backup API, and the
axiom file into a new owned trial directory. The original inputs, bridge source,
and existing Coco state were not edited. No model calls were made.

Receipt and logs:

`C:\Users\David\AppData\Local\David-OS\COCO_READINESS\trial-20261101T092020\receipt.json`

Observed results:

| Check | Original bridge | Isolated prototype |
|---|---|---|
| Runs on CocoIndex 1.0.26 | Yes | Yes |
| Graph output | 6,307 nodes / 8,526 edges | Same scope |
| Duplicate node IDs | 48 excess predicate IDs | Zero |
| Edit to a paper title at the same DB path | Missed | Detected |
| Second unchanged output | Stable but stale after edit | Byte-stable after correctly incorporating edit |

The original loaders memoize only a path argument. A changed SQLite row or JS
file can therefore remain cached. A first prototype hashing the SQLite main file
also missed a committed WAL edit. The successful prototype uses a consistent
read transaction and a logical fingerprint of consumed rows. It also keys
predicate nodes by the source table's primary key rather than
`paper_id/predicate_num`, since predicate numbers repeat within some papers.
Both failed and successful experiments remain in the receipt.

The prototype is evidence for the implementation approach, not a deployed fix.

## Build sequence

1. **Input/sync contract.** Implement `SYNC_CONTRACT.md` below. Keep the registry
   authoritative for identity and human metadata. Coco owns only its derived
   targets. Source files, reviewed metadata and existing graph outputs remain
   outside Coco's cleanup authority.
2. **Snapshot adapter.** Read SQLite using `mode=ro` and a consistent transaction
   or SQLite backup snapshot, including committed WAL state. Read the axiom JSON
   as a tracked input. Fingerprint actual consumed content, not just paths,
   timestamps, or the SQLite main file. Exclude scan receipts/heartbeats from
   semantic fingerprints so unchanged scheduled checks do not churn the graph.
3. **Stable graph identities.** Namespaced keys for Work, Version, FileInstance,
   LegacyPaper, LegacyPredicate, AxiomCandidate and heuristic EntityMention.
   Preserve legacy source IDs as attributes. Use predicate primary keys. Validate
   unique IDs and edge endpoints before declaring targets.
4. **Registry projection.** Start only with the accepted Canonical Rebuild hub.
   Read its files/works/versions/series/Nabla metadata; preserve infrastructure
   and index types and unset/proposed/approved distinctions. Emit identity and
   lineage edges without inventing cross-database correspondences. Use separate
   content and metadata fingerprints: a human type ruling updates the view
   without re-extracting unchanged document text.
5. **Incremental processing.** Bind memoized functions to immutable snapshot or
   row-content fingerprints and explicit extractor/protocol versions. Use stable
   per-source component identities for future document/chunk transforms. Passing
   every row through one top-level JSON export is acceptable for this bounded
   pilot but is not a claim of efficient per-document full-corpus processing.
6. **Owned outputs.** New output/state under the Coco task's owned state home,
   with `nodes.json`, `edges.json`, `manifest.json`, validation report and a
   human-readable preview. Do not reuse the old bridge's hard-coded default
   Canonization output directory or its existing Coco state. Pin the tested v1
   dependency and remove unused runtime requirements only in the maintained task.
7. **FIS connection.** Add an explicit graph-refresh command after validation.
   It consumes a completed registry snapshot and returns a candidate graph
   receipt through the existing central relay. Display source count, graph
   freshness, validation and unlinked sources in the folder view. Start with
   manual catch-up; enable scheduled/live updates only after the pilot tests.
8. **Later work.** Embeddings, richer entity resolution, statistical-audit/χ
   feeds, graph databases, remote synchronization and Mana delivery are separate
   adapters. They are not prerequisites for a first working registry-to-graph run.

## Acceptance tests before connecting live

- An unchanged second run invokes no unchanged extraction/model work and leaves
  graph payload bytes stable. A scan-complete log alone must not invalidate it.
- A text edit, a metadata-only ruling and an axiom-input edit each update the
  relevant derived records; unrelated source processing stays memoized.
- A committed WAL-only database edit is observed.
- Source IDs survive reruns; duplicate predicate numbers cannot collide.
- Duplicate ID, dangling edge, corrupt extraction and partial input fail visibly.
- Missing sources are marked; source files and approved metadata are never
  removed or rewritten by target reconciliation.
- Existing infrastructure/index rulings survive. Nabla UNSET remains UNSET;
  legacy Chi coordinates are not substituted.
- The two datasets' current zero hash matches remain explicitly unlinked.
- Each graph node/edge carries source lineage and observed/proposed/ruled status.
- Only owned candidate outputs may be replaced or cleaned up. No source-tree
  writes, new AI calls, governance actions or external sync occur in this pilot.

## Documentation checked

- [CocoIndex installation](https://cocoindex.io/docs/getting_started/installation/)
- [Functions and memoization](https://cocoindex.io/docs/programming_guide/function/)
- [Target state](https://cocoindex.io/docs/programming_guide/target_state/)
- [Internal storage](https://cocoindex.io/docs/advanced_topics/internal_storage/)

The current local skill and official documentation use the v1 `App` / `fn` /
target-state API. Do not replace this with old v0 flow-builder examples.
