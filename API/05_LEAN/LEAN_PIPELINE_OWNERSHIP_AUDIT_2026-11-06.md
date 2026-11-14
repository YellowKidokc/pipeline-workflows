# Lean Pipeline Ownership Audit

**Owner:** Codex, under David Lowe's authority  
**Date:** November 6, 2026  
**Scope:** Lean source → actual toolchain verification → declaration and axiom inspection → claim linkage → LEAN_NNN assignment → 30-day archive export  
**Current verdict:** The lifecycle is recoverable, but automatic promotion is not yet safe.

## Governing pipeline

```text
source preserved and hashed
  → negative controls
  → exact source compiled by pinned Lean toolchain
  → declarations inspected with #check / #print / #print axioms
  → sorry and unexpected assumptions classified
  → explicit claim mapping reviewed
  → LEAN_NNN reserved atomically
  → immutable promotion package written
  → 30-day dispute window
  → approved COPY to H: archive with hash verification
```

No source is moved, rewritten, or deleted during verification.

## Toolchain actually observed

- Lean: `4.30.0`
- Lean executable: `C:\Users\David\.elan\bin\lean.exe`
- Lake: `5.0.0-src+d024af0`
- Canonical execution project: `D:\.lean4_canonical_backup`
- The toolchain exists but is not on the ordinary process `PATH`.

## Negative controls

Negative controls ran before positive files:

| Control | Expected | Observed |
|---|---|---|
| False theorem proved with `True.intro` | Lean rejection | Rejected, exit 1 |
| `#print axioms` unknown declaration | Lean rejection | Rejected, exit 1 |

Both controls passed by failing for the expected reason.

## Five-file audit

Source: `D:\GitHub\Faith-through-physics-atoms\_BEST_ATOMS\lean`

| File | Exact-source compile | Incomplete proof | Axiom inspection | Promotion status |
|---|---|---|---|---|
| `A1Existence.lean` | PASS | None detected | Both theorems: no axioms | Eligible for claim-link review |
| `AxiomBundle.lean` | PASS | None detected | Main theorem: no axioms | Eligible for claim-link review |
| `Level5Coherence.lean` | Lean exit 0 with warnings | Three `sorry` declarations | All three depend on `sorryAx` plus standard axioms | **NOT ELIGIBLE** |
| `TotalizedNegationKernel.lean` | PASS | None detected | Six theorem/control declarations: no axioms | Eligible for claim-link review |
| `TruthSubstrateKernel.lean` | PASS | None detected | Eleven theorem/control declarations: no axioms | Eligible for claim-link review |

“Eligible for claim-link review” is not a LEAN_NNN assignment. It means the formal gate passed and the source may proceed to explicit claim mapping.

### Scope boundaries

- `A1Existence.lean` declares `Domain` and `inhabited_domain` as axioms, but the two inspected theorems do not depend on them.
- `AxiomBundle.lean` is conditional on an explicit bundle parameter; compilation does not establish its real-world premises.
- `TotalizedNegationKernel.lean` proves a conditional persistence limit and includes countermodels. It does not establish that any real domain satisfies its premises.
- `TruthSubstrateKernel.lean` proves a narrow semantic model. It does not prove a historical or theological identification.
- `Level5Coherence.lean` is a formal target specification, not a completed proof.

## Existing Canonization bridge audit

File: `D:\GitHub\Canonizationv1\SCRIPTS\lean_prover_bridge.py`

It must not serve as the independent proof gate in its current form.

Blocking findings:

1. It generates replacement theorems instead of verifying submitted Lean content as written.
2. The generated proofs are essentially `exact h` and do not establish the paper's substantive claim.
3. It writes foundational axioms into the target project.
4. It hard-codes Lean version `4.30.0` rather than recording command output.
5. It moves inbox sources into `PROCESSED_ORIGINALS`, violating source preservation.
6. It can report “PROVEN” when all generated trivial theorems compile.
7. It contains duplicate `run_lean_verification` definitions.
8. `List` is used without being imported.
9. It does not reliably record fully qualified `#check`, `#print`, and `#print axioms` outputs.

Decision: preserve the bridge as historical input, but remove its authority. Generated formalizations must be labeled `GENERATED_FORMALIZATION_EXPERIMENT`, never `PROVEN_SOURCE`.

## Required specification amendments

1. Station 055 is intake/orchestration; governed execution uses `D:\.lean4_canonical_backup`.
2. Lake-project build status and exact target-file inspection are separate gates.
3. A second receipt counts only if it independently inspects the same source hash.
4. Replace broad `PROVEN` with separate compile, declaration-inspection, completeness, assumptions, and promotion-eligibility statuses.
5. Claim mapping requires an explicit ID or David-approved mapping manifest; fuzzy theorem-name matching cannot authorize linkage.
6. LEAN_NNN assignment requires a lock and append-only registry.
7. Promotion copies source bytes and writes a verification overlay; it does not overwrite the original claim.
8. The full proof remains preserved and hash-addressable.
9. The 30-day clock begins at promotion and pauses on dispute until David records a resolution.
10. Export uses `H:\Desktop 2\LEAN 4\LEAN_NNN\`, consistent with the three-location rule.
11. Archive copies are hash-checked and receive an export receipt.
12. Negative controls precede every positive run.

## Atom format compatibility

### Requested locations

- `_BEST_ATOMS\claims`: found; 245 JSON files.
- `_CANONICAL`: subsequently located at
  `C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\_CANONICAL`;
  251 files, primarily human-readable Markdown candidate/review records. It is
  not a single strict machine schema.
- `CANONICAL_MERGED`: checked at the shared plan's stated path,
  `C:\Users\David\Documents\faiththruphysics.com\CANONICAL_MERGED`, but that
  path was not present. Final comparison awaits its current location or restoration.
- Distributed `01_canonical` folders: found and audited as the likely intended canonical set; 238 JSON-LD files.

A final three-way comparison requires the missing 196-node `CANONICAL_MERGED`
location to be supplied or restored.

### Findings

All 245 `_BEST_ATOMS\claims` files parse and share one top-level shape: `claim-evidence-record/1.0`. They contain claim/evidence review state plus a `beacon` with canonical atom path and SHA-256.

All 238 inspected canonical JSON-LD files parse, but they have 17 top-level shapes. They share a common semantic core—`nodeID`, `claimID`, statements, class, verification status, provenance, falsification, and edges—with domain-specific extension fields.

### Verdict

**Semantically compatible, but not structurally interchangeable. Reconciliation is required.**

The claim-evidence record is an overlay derived from a canonical JSON-LD atom. The join is available through beacon node/claim IDs, paths, and hashes. The simplified claim JSON in the draft would discard important fields.

Required design:

1. preserve canonical JSON-LD unchanged;
2. preserve claim-evidence records unchanged;
3. add a versioned `lean-verification-link/1.0` overlay keyed by node ID, claim ID, source hashes, and Lean ID;
4. verify beacon hashes before promotion;
5. provide CocoIndex a normalized read model instead of rewriting sources;
6. retain unmapped theorems with `claim_mapping_status: PENDING_REVIEW`.

## Promotion package

Each `LEAN_NNN` should contain:

- `proof.lean` — byte-identical source;
- `claim-link.json` — versioned overlay, not replacement claim;
- `receipt.json` — toolchain, commands, hashes, declarations, assumptions, outputs, and statuses;
- `LEAN_NNN.md` — precise meaning, assumptions, limitations, plain language, and separately labeled interpretations;
- optional `DISPUTE.md`;
- `EXPORT_RECEIPT.json` after archive copy.

## Ownership status

- Toolchain located and exercised.
- Negative controls passed.
- Five sources compiled exactly as written.
- Declaration axiom audit completed.
- Four sources passed the formal completeness gate.
- One source is correctly held as incomplete.
- Legacy bridge rejected as promotion authority pending replacement.
- Atom reconciliation requirement identified.
- Automatic LEAN_NNN assignment remains disabled until explicit claim mapping and the corrected promotion contract exist.
- 30-day export remains disabled until a promoted entry exists.

