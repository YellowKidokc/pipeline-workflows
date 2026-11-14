---
template: lowe-lean4-receipt-v2
claim_id: "MIM-SIGN-T8.1"
paper_id: "BOOK_06A"
title: "Sign Invariance"
author: "David Lowe | POF 2828"
collaborators: ["Fable (Claude)", "GPT (audit)", "Jim (Gemini)"]
date: "2026-11-01"
source_sha256: ""            # hash BOOK_06A_THE_SIGN_THEOREM.md, paste here
lean_file: "D:/GitHub/Faith-Thru-Physics-Lean-4-/SignInvariance.lean"   # TARGET — not yet built
status: "OPEN"               # correct: no Lean receipt exists yet
sorries_count: null
axioms_used: []
bridge_layer: "formalMathematicalTruth"
negative_controls: ["self_flip_impossible", "weary_saint_overlap_dissolved"]
dependencies: ["A8.1_binary_sign", "A8.2_sign_typing", "A9.1_openness", "BC8_consent"]
tags: [lean4, receipt, theophysics, sign-theorem, EXAMPLE]
---

# Sign Invariance — Lean Receipt  *(WORKED EXAMPLE)*

> This card is filled from BOOK_06A. Note the honest state: **status OPEN**,
> because the Lean file is a *target*, not a build. This is what a correct card
> looks like for a theorem that is hand-proved but not yet machine-checked —
> everything stated, nothing claimed that a runner hasn't confirmed.

## Receipt at a glance

| Field | Value |
|---|---|
| Claim ID | `MIM-SIGN-T8.1` |
| Source paper | `BOOK_06A` (The Sign Theorem) |
| Result status | **OPEN** — hand-derived, Lean target named, not yet built |
| Receipt class | SPECIFICATION_ONLY |
| Bridge layer | formalMathematicalTruth (σ↔orientation is a separate bridge atom) |
| Purchase point | **A8.2** — internal resources are sign-typed |

---

## The Lean file  *(target spec — to be built & verified before status moves)*

```lean
/-! Sign Invariance — spec. STATUS OPEN until lake build confirms. -/
import Mathlib

namespace Theophysics.ClaimVerification

def claimId        : String := "MIM-SIGN-T8.1"
def sourcePaper    : String := "BOOK_06A: The Sign Theorem"
def sha256Checksum : String := "SHA256-HASH-HERE"

/-! §1 PREMISES
  A8.1  σ̂ has exactly two eigenvalues ±1            KIND: axiom
  A8.2  every internal resource is a σ̂-eigenstate    KIND: axiom  ← PURCHASE POINT
        with the system's current sign
  A9.1  non-self operators are possible (openness)   KIND: axiom -/
structure PremiseConfig where
  A8_1_binary        : Prop
  A8_2_sign_typed    : Prop   -- load-bearing: remove and T8.1 is unprovable
  A9_1_open          : Prop

/-! §2 DOMAIN  — two-point sign, self-operators as sign-preserving maps -/
inductive Sign where | plus | minus
  deriving DecidableEq, Repr

-- A self-generated operator is modeled as a map that, by A8.2, fixes the sign
-- sector it is built from. Full Hilbert-space version deferred to the build.
def SelfOp (σ : Sign) := { f : Sign → Sign // f σ = σ }

/-! §3 THEOREM (T8.1 / C8.1): no self-operator changes the sign -/
theorem self_op_preserves_sign (σ : Sign) (U : SelfOp σ) :
    U.val σ = σ := U.property

/-! §4 NEGATIVE CONTROL: grace is NOT a self-operator.
  If an operator flips the sign, it cannot satisfy the SelfOp fixpoint —
  i.e. it is external. This is the theorem and the operator certifying
  each other: the only thing that saves is provably not internal. -/
example : ¬ ∃ (U : SelfOp Sign.minus), U.val Sign.minus = Sign.plus := by
  rintro ⟨U, hflip⟩
  have hfix : U.val Sign.minus = Sign.minus := U.property
  rw [hflip] at hfix
  exact absurd hfix (by decide)

/-! §5 BRIDGE FIREWALL -/
inductive BridgeStatus where
  | formalMathematicalTruth
  | physicalMeasurementModel
  | theologicalBridgeAnalogy
  deriving Repr, DecidableEq

def currentStatus : BridgeStatus := BridgeStatus.formalMathematicalTruth

end Theophysics.ClaimVerification
```

---

## §6  Premise ledger

| ID | Premise | Kind | Load-bearing? | Bought elsewhere? |
|---|---|---|---|---|
| A8.1 | σ has exactly two values ±1 | axiom | | — |
| A8.2 | internal resources carry the system's sign | axiom | **← purchase point** | Gödel II, two-body capture, July triad, externality thm |
| A9.1 | non-self operators exist (openness) | axiom | | Law 5 openness keeper |
| BC8 | grace applies only on consent | axiom (Feb 14) | | the build rule |

## §7  Audit

- **What held:** core algebra T8.1 and its proof; sign/magnitude split; the self-op-is-not-grace control.
- **What broke (in the source, now fixed):** the Ĝ matrix (transposed — annihilated |−1⟩); A8.2 was implicit.
- **What was overstated:** "not theology, logic" → conditional theorem on disclosed axioms; no Lean receipt yet.
- **Defensible version:** Given a relational binary orientation, no agent flips its own sign — effort moves magnitude, never orientation — so observed sign-change evidences a non-self operator the math cannot name.

## §8  Companion JSON  *(status stays OPEN — nothing has built)*

```json
{
  "claim_id": "MIM-SIGN-T8.1",
  "paper_id": "BOOK_06A",
  "lean_file": "D:/GitHub/Faith-Thru-Physics-Lean-4-/SignInvariance.lean",
  "status": "OPEN",
  "receipt_class": "SPECIFICATION_ONLY",
  "dependencies": ["A8.1_binary_sign","A8.2_sign_typing","A9.1_openness","BC8_consent"],
  "axioms_used": [],
  "incomplete_count": null,
  "negative_controls": ["self_op_preserves_sign (positive)","no external-free flip"],
  "bridge_layer": "formalMathematicalTruth",
  "compiler_exit_code": null
}
```
