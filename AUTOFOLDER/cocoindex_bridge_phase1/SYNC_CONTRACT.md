# Registry → Coco → FIS synchronization contract

Status: implemented local snapshot/projection contract for the bounded pilot;
external transports remain planned. This document
does not authorize canon admission or remote synchronization.

## Ownership

| Data | Authority | Coco role |
|---|---|---|
| Source file bytes and locations | Original filesystem and source lineage | Read only; verify hashes |
| Work/version/file IDs, series and reviewed record types | Stage 1 registry | Project, never reassign |
| Preferred version, standing, canon_status, published, verified | Registry plus governed human rulings | Preserve independently; null stays null |
| Nabla filing/vector/confidence/signature/provenance | Registry Nabla row and supplied classification | Project as its recorded status; no inferred approval |
| Existing paper/predicate extraction | Canonization source DB | Import with source-system and row identity |
| Axiom packets | Existing packet source | Preserve recorded status; do not treat its filename/global variable as an admission ruling |
| Entity mentions, similarity and contradiction signals | Derived candidate analysis | Label heuristic/proposed |
| Graph payload and processing cache | New Coco task | Own and regenerate inside task-owned output/state |

The existing governed sync direction remains Obsidian/Canonization → governed
JSON → application/cache → authenticated service → PostgreSQL. That separate
contract requires stable IDs, base/content hashes and idempotent keys. Candidate
writes cannot create admission events. This local graph pilot does not call it.

## Snapshot envelope

Each run receives a versioned envelope with `run_id`, `hub_id`, source-system
IDs, source paths, schema/tool versions, consistent-snapshot identifier,
content fingerprint, metadata fingerprint, coverage and extraction limitations.

SQLite snapshots must include committed WAL changes. Use a read transaction or
the SQLite backup API; never infer database content from path, mtime or main-file
SHA-256 alone. Use deterministic row ordering and exclude volatile heartbeat/log
fields from graph-relevant fingerprints. Never edit or checkpoint a source
database merely to make its main-file hash change.

## Identity and joins

- Keep permanent `W...` IDs and registry Version IDs; namespace graph IDs with
  the source system/hub so independent registries cannot collide.
- A file instance remains distinct from its byte content, version and work.
- Legacy predicates use the DB's `truth_predicates.id`, retaining paper_id and
  predicate_num as attributes. Repeated local predicate numbers are valid input,
  not permission to collapse rows.
- Exact SHA-256 equality is evidence of the same source bytes. It does not
  transfer canon standing, authorial authority or preferred-version rulings.
- Title similarity and entity co-mentions can propose a relationship; they do
  not merge works or establish logical contradiction.
- At readiness time, none of the 14 pilot files matched the 424 legacy paper
  hashes. Preserve both source families without invented lineage edges.

## Target reconciliation and retention

Coco may reconcile only its own candidate graph/cache targets. It may not target
the original folder, registry human-owned tables, governed canon records or
legacy outputs with unknown ownership. Keep run receipts and input manifests
outside any auto-cleaned target collection.

A registry `present=0` is projected as a missing source instance, not an assertion
of deletion or a request to delete that source's history. Superseded versions
and rulings remain addressable. Removing a derived view entry must not erase the
underlying source/version lineage or its audit receipt.

## FIS/relay interface

The first command is a manual catch-up over one completed hub snapshot. It
returns run/snapshot IDs, source scope, output paths and hashes, node/edge counts,
validation findings, unlinked sources, processing/reuse counts and status:
`pass`, `review`, `fail`, or `hold`.

The HTML displays the same recorded state. It must distinguish old graph data
from a newer registry check. An unresolved join or heuristic contradiction goes
to review; it never updates canon_status. No recursive model tool call, file
mutation or command execution is inferred from graph content.

Mana remains a local receipt outbox until its actual destination, schema and
acknowledgment protocol are supplied. No transport success is claimed from merely
writing an outbox file.
