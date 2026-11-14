---
template: lowe-lean4-receipt-v2
claim_id: ""
paper_id: ""
title: ""
author: "David Lowe | POF 2828"
collaborators: []
date: ""
source_sha256: ""
lean_file: ""
# --- STATUS IS RUNNER-WRITTEN. Author leaves these as-is. ---
# The verify script overwrites the three fields below from real build output.
# Never hand-edit them to VERIFIED. A file that certifies itself is the exact
# failure this whole framework exists to prevent.
status: "OPEN"            # OPEN -> COMPILES -> BUILT_CLEAN  (set by verify.ps1 only)
incomplete_count: null    # written by runner (grep of the incomplete-proof keyword)
axioms_used: []           # written by runner (#print axioms)
bridge_layer: ""          # formalMathematicalTruth | physicalMeasurementModel | theologicalBridgeAnalogy
negative_controls: []
dependencies: []
tags: [lean4, receipt, theophysics]
---

# {{title}} — Lean Receipt

> **How to use this card.** Fill §0–§5 and the body. Leave every STATUS field
> at its default — the verify script writes them from the real build. State the
> premises first (§1). State the narrow claim (§3). Prove the claim is not a
> tautology (§4). Do not write VERIFIED anywhere by hand: `lake build` says it
> from outside, or it isn't true.
>
> **Token rule:** this card never writes the incomplete-proof keyword (the bare
> word the runner greps for) anywhere — not in a comment, not in prose. The
> runner scans the whole file for that token; naming it here would flag a clean
> proof as unfinished. Refer to it as "the incomplete-proof keyword", never the
> bare word.

## Receipt at a glance

| Field | Value |
|---|---|
| Claim ID | `{{claim_id}}` |
| Source paper | `{{paper_id}}` |
| Result status | **OPEN until the runner says otherwise** |
| Receipt class | NOT_ATTEMPTED / SPECIFICATION_ONLY / COMPILES / BUILT_CLEAN |
| Bridge layer | (formal / physical / theological) |
| Purchase point | (which premise carries the load) |

---

## The Lean file

```lean
/-!
================================================================================
# THEOPHYSICS FORMAL VERIFICATION TEMPLATE (LEAN 4)
Schema: lowe-lean4-receipt-v2
================================================================================
RULE: This file never certifies itself. `status`, incomplete-proof count, and
axioms are written by the verify runner AFTER `lake build`. The author states
premises, types, the claim, and the ablation — nothing about pass/fail. This
file also never contains the bare incomplete-proof keyword anywhere, because the
runner greps the whole file for that word.
================================================================================
-/

import Mathlib            -- house standard. Narrow to a named module if build time hurts.

namespace Theophysics.ClaimVerification

/-! ## §0  METADATA (machine-parsed; mirrors the YAML above) -/
def claimId        : String := "CLAIM-ID-HERE"     -- e.g. "MIM-19-INV-01"
def sourcePaper    : String := "PAPER-NAME-HERE"
def sha256Checksum : String := "SHA256-HASH-HERE"
-- NOTE: no `status` def here on purpose. Status lives in the runner's JSON,
-- not in the proof file. A proof that announces its own verdict is not a receipt.

/-! ## §1  EXPLICIT PREMISES (state before proving; flag the purchase point)
Every premise gets a KIND: axiom / definition / empirical input / bridge.
Mark the ONE that carries the load — the premise whose removal kills the theorem. -/
structure PremiseConfig where
  P1 : Prop        -- KIND:            —
  P2 : Prop        -- KIND:            —
  P3 : Prop        -- KIND:  <load-bearing?>  — the purchase point

/-! ## §2  DOMAIN DEFINITIONS & CARRIERS  (objects before relations) -/
variable {State : Type}
variable (Error : State → Prop)
variable (Reference : State → Prop)

def DisjointStates : Prop :=
  ∀ s : State, Error s → Reference s → False

/-! ## §3  THE PRIMARY THEOREM  (narrow claim; proof must be complete —
no incomplete-proof keyword, no `admit`) -/
theorem reference_cannot_be_error
    (h_disjoint : DisjointStates Error Reference)
    (s : State) (h_ref : Reference s) :
    ¬ Error s := by
  intro h_err
  exact h_disjoint s h_err h_ref

/-! ## §4  PROBLEM DEPTH & NEGATIVE CONTROLS  (prove it is not a tautology)
A real ablation does five things: (1) pick a concrete carrier, (2) define the
predicates explicitly on it, (3) show the other premises still hold, (4) remove
the load-bearing premise, (5) prove the MAIN conclusion now fails. That shows
the premise does real work — not "if a both-state exists, a both-state exists."
Carrier = Unit, Error = Reference = (fun _ => True). -/

-- (2) explicit predicates on the concrete carrier
abbrev AblErr  : Unit → Prop := fun _ => True
abbrev AblRef  : Unit → Prop := fun _ => True

-- (3) the retained premise (a reference state exists) genuinely holds here
example : AblRef () := trivial

-- (4)+(5) with disjointness REMOVED, the main conclusion ¬ Error s fails:
-- Reference () holds, yet Error () also holds, so ¬ Error () is false.
example : ¬ (∀ s : Unit, AblRef s → ¬ AblErr s) := by
  intro hmain
  exact (hmain () trivial) trivial

-- And disjointness itself is false on this carrier, which is WHY the main
-- theorem can no longer fire — the premise is load-bearing, not decorative.
example : ¬ DisjointStates (State := Unit) AblErr AblRef := by
  intro h
  exact h () trivial trivial
-- (Replace Unit and the two predicates with the paper's real degenerate carrier.)

/-! ## §5  BRIDGE FIREWALL  (where math stops and interpretation begins) -/
inductive BridgeStatus where
  | formalMathematicalTruth
  | physicalMeasurementModel
  | theologicalBridgeAnalogy
deriving Repr, DecidableEq

def currentStatus : BridgeStatus := BridgeStatus.formalMathematicalTruth

end Theophysics.ClaimVerification

/-!
================================================================================
# RECEIPTS CHECKLIST — run by verify.ps1, NOT asserted by hand
- [ ] `lake build` exits 0
- [ ] whole-file grep for the incomplete-proof keyword returns empty
      (grep the bare word on NON-comment lines; see runner note below)
- [ ] `#print axioms reference_cannot_be_error`  (no silent axioms)
Runner writes status / incomplete-proof count / axioms back into the YAML above.
================================================================================
-/
```

---

## §6  Premise ledger (prose mirror of the Lean §1, for the reader)

| ID | Premise | Kind | Load-bearing? | Bought elsewhere? |
|---|---|---|---|---|
| P1 | | axiom/def/empirical/bridge | | |
| P2 | | | | |
| P3 | | | **← purchase point** | |

## §7  Audit (three columns + the defensible line)

- **What held:**
- **What broke:**
- **What was overstated:**
- **Defensible version (one sentence):**

## §8  Companion JSON (written by the runner — shown here for shape only)

```json
{
  "claim_id": "",
  "paper_id": "",
  "source_sha256": "",
  "lean_file": "",
  "status": "OPEN",
  "receipt_class": "NOT_ATTEMPTED",
  "dependencies": [],
  "axioms_used": [],
  "incomplete_count": null,
  "negative_controls": [],
  "bridge_layer": "",
  "compiler_exit_code": null,
  "runner_verdict": "not run"
}
```

> The runner fills `status`, `receipt_class`, `axioms_used`, `incomplete_count`,
> and `compiler_exit_code` from the real build. If the runner hasn't run, the
> honest value of every one of them is the OPEN/null default. That is the whole
> discipline: **the file describes the claim; only the build describes the proof.**
>
> **Honest-verdict rule (runner).** Until the runner actually audits axioms,
> hashes the source, collects dependencies, and checks the ablation, its only
> truthful success line is **"file compiled; deeper audit not performed"** —
> never "VERIFIED". A green `lake build` plus an empty keyword-grep earns
> `receipt_class: COMPILES`, nothing stronger. `BUILT_CLEAN` requires the axiom
> print to come back with no unexpected axioms AND the ablation examples to
> compile. Six checks the runner must perform before any clean verdict: real
> `#print axioms`, real source-hash (not the declared string), dependency
> collection, ablation assessment, premise-completeness, and a non-zero exit
> code when any check fails. A hash identifies bytes; it is not an unforgeable
> receipt — signing/protected storage is a later, separate guarantee.
