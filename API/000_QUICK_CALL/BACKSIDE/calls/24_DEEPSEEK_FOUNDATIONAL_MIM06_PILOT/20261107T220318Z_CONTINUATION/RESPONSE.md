## 11. Recommended staged-call architecture (completed)

**Design principle:** each stage has one job, one input contract, one output contract, and an explicit `INSUFFICIENT EVIDENCE` exit. No stage may silently consume another stage's *conclusions* as if they were *evidence*. Final synthesis is a **reconciliation** stage, not a summarization stage — it is forbidden to introduce a claim that no upstream stage produced.

| Stage | Job | Minimum inputs | Minimum outputs | Failure exit |
|---|---|---|---|---|
| **S0 — Packet integrity** | Verify what is actually present before analysis. | Paper front-matter; SHA256; list of supplied artifacts (Lean receipts, source files, ME record, axiom chain). | `present[]`, `missing[]`, `sha_match: bool`, `packet_verdict`. | `MISSING_SOURCE` list; proceed only if paper body present. |
| **S1 — Own-terms read** | Read the paper on its own terms; no framework activation. | Paper body only. | Claim ledger (C1…Cn) with type tags; own-terms summary; author's stated boundary. | Halt if body absent. |
| **S2 — Formal audit** | Audit formal receipts *against supplied source*. | S0 `present[]`; Lean source files; `#print axioms` output; build log; negative controls. | Per-theorem: statement, assumptions, axiom print, `sorry`-free status, claim-mapping, `AUDITED`/`UNAUDITED`/`MISSING_SOURCE`. | If source absent → `MISSING_SOURCE`, do **not** infer theorem content from receipt names. |
| **S3 — Framework activation** | Assign ME coordinates and axiom neighborhood. | S1 claim ledger; **governing ME compact record + hash**; axiom chain. | Coordinate vector with `supporting`/`materially_developed`/`FRAMEWORK_NOT_ACTIVATED`; axiom dependency table; `UNREGISTERED_PREMISE_CANDIDATE` flags. | If ME record absent → vector marked `PROVISIONAL`, `REQUEST SOURCE`. |
| **S4 — Correspondence grading** | Grade each bridge strictly. | S1 + S2 + S3. | Correspondence table with grades (`STRUCTURAL_IDENTITY` … `METAPHORICAL`), each with "why not higher." | Never upgrade a grade without a witness. |
| **S5 — Rivals & kill conditions** | Adversarial pass. | S1–S4. | Rival list, kill conditions K1…Kn, no-overreach audit, narrowest fixes. | — |
| **S6 — Synthesis / reconciliation** | Merge S1–S5 into verdicts. | All upstream outputs, **read-only**. | Claim verdicts; plain-language verdict; open questions; continuity notes. | Must emit `INSUFFICIENT EVIDENCE` where upstream did. |

**How synthesis prevents drift (the load-bearing rule):**
1. **Provenance binding.** Every sentence in S6 must cite an upstream claim ID (C#, X#, K#). An uncited sentence is a defect, not a finding.
2. **No grade inflation.** S6 may only *lower* a grade from S4, never raise one. Raising requires a new witness, which means a new S2/S4 pass — not a synthesis edit.
3. **Missing-source propagation.** Any `MISSING_SOURCE` in S0/S2 must appear verbatim in S6. Synthesis cannot "work around" a gap by softening language.
4. **Boundary inheritance.** The author's own stated boundary (C11) is copied into S6 as a hard ceiling; no verdict may exceed it.
5. **Append-only corrections.** If S6 contradicts S1–S5, the correction is recorded beside the original, not overwriting it (Covenant §4).
6. **Deterministic ordering.** S6 consumes stages in fixed order S1→S5; a later stage cannot retroactively validate an earlier one's evidence claim.

**Why this pilot used one call and still worked:** the paper was short, self-bounded, and activated a small coordinate set — so S1–S5 fit in one context. The architecture above is what the *next* run should use when (a) the Lean source is large, (b) the ME record must be retrieved, or (c) the paper's claim count exceeds what one context can hold without drift. The pilot's own gaps (S2 `MISSING_SOURCE`, S3 `PROVISIONAL`) are exactly the stages that need their own calls.

---

## 12. Continuity notes

```json
[
  {
    "note_id": "CN-01",
    "claim": "The Lean receipt for MATH_MORAL_OPERATIONS.lean was supplied without the Lean source file; theorem statements, assumptions, and #print axioms output are unaudited. Receipt names alone do not establish proof content.",
    "evidence_reference": "Section 8; S0 present[]/missing[]; receipt run MIM.06.ACTS::2026.api.11.LEAN.0001 (api-56dbee4b)",
    "confidence": "high",
    "falsifier": "Supplying the Lean source at SHA a548f39a… with #print axioms output and a sorry-free build log would close the gap.",
    "status": "MODEL_NOTE_NOT_CANON"
  },
  {
    "note_id": "CN-02",
    "claim": "The Master Equation compact record and hash were not in the packet; the coordinate vector in Section 5 is a content-based reading against the Axiom Chain, not a validated ME assignment.",
    "evidence_reference": "Section 5 caveat; Section 6 axiom table",
    "confidence": "high",
    "falsifier": "Retrieving the governing ME record for MIM.06 and re-running S3 would either confirm or revise the vector.",
    "status": "MODEL_NOTE_NOT_CANON"
  },
  {
    "note_id": "CN-03",
    "claim": "C10 ('choice supplies morally relevant information not in the bare transition') is not a registered axiom; it is closest to A11.1 but stronger. It should be registered or explicitly labeled a paper-local premise (UP-C10).",
    "evidence_reference": "Section 6, UNREGISTERED_PREMISE_CANDIDATE; Section 10 C10 verdict",
    "confidence": "medium-high",
    "falsifier": "Locating a registered axiom that entails the information claim about choice would remove the flag.",
    "status": "MODEL_NOTE_NOT_CANON"
  },
  {
    "note_id": "CN-04",
    "claim": "A6.3 (Irreversibility) is registered under A5.1 (stance-propagated), but MIM.06 uses irreversibility as a plain algebraic fact about free monoids, not observer-collapse. This is a registration/content mismatch, not an error in the paper.",
    "evidence_reference": "Section 6, registration/content mismatch note",
    "confidence": "medium",
    "falsifier": "Showing the paper's monoid claim depends on A5.1's stance would convert the mismatch into a genuine dependency.",
    "status": "MODEL_NOTE_NOT_CANON"
  },
  {
    "note_id": "CN-05",
    "claim": "Three soft overreaches were found and given one-clause fixes: 'stated as math' → 'stated as a projection'; 'the same structure' (James) → 'a structure that illuminates the same seam'; 'describes a network of possible acts' → 'can be read as'. None are structural breaks.",
    "evidence_reference": "Section 9 no-overreach audit; Section 10 verdicts",
    "confidence": "high",
    "falsifier": "Author ruling that the original phrasings are intended and defensible would retire the fixes.",
    "status": "MODEL_NOTE_NOT_CANON"
  }
]
```

---

## 13. Compact JSON

```json
{
  "paper_id": "MIM.06.ACTS",
  "pilot_status": "bounded_non_canonical_pilot_complete_with_open_gaps",
  "activated_coordinates": {
    "A1.2": "supporting",
    "A1.3": "supporting",
    "D1.1/D1.2": "supporting",
    "A6.3": "materially_developed",
    "A11.1": "supporting_implicit",
    "A8.1/A8.2": "FRAMEWORK_NOT_ACTIVATED",
    "A11.2": "FRAMEWORK_NOT_ACTIVATED",
    "BC2": "FRAMEWORK_NOT_ACTIVATED",
    "D9.1": "FRAMEWORK_NOT_ACTIVATED",
    "T3.1/T3.2": "FRAMEWORK_NOT_ACTIVATED",
    "BC6": "FRAMEWORK_NOT_ACTIVATED",
    "A5.1": "FRAMEWORK_NOT_ACTIVATED",
    "vector_status": "PROVISIONAL_MISSING_ME_RECORD"
  },
  "axiom_dependencies": {
    "load_bearing": ["A1.2"],
    "supporting": ["A1.3", "D1.1", "D1.2", "A11.1"],
    "materially_developed": ["A6.3"],
    "background_only": ["A2.1"],
    "unregistered_premise_candidates": ["UP-C10"],
    "registration_content_mismatch": ["A6.3 under A5.1"]
  },
  "correspondences": [
    {"id": "X1", "map": "ledger projection pi: exchanges -> balances", "grade": "HOMOMORPHISM_CANDIDATE", "witness_status": "UNAUDITED_LEAN_SOURCE_MISSING"},
    {"id": "X2", "map": "balances ~ group; append-only history ~ free monoid", "grade": "STRUCTURAL_ISOMORPHISM_CANDIDATE", "witness_status": "STANDARD_ALGEBRA_QUALIFIERS_NEEDED"},
    {"id": "X3", "map": "description <-> performance", "grade": "STRUCTURAL_ANALOGY", "witness_status": "AUTHOR_BOUNDED_CORRESPONDENCE_NOT_ISOMORPHISM"},
    {"id": "X4", "map": "category arrows <-> possible acts", "grade": "METAPHORICAL_TO_STRUCTURAL_ANALOGY", "witness_status": "INTERPRETIVE_READING_NOT_THEOREM"},
    {"id": "X5a", "map": "Noether symmetry -> conservation (physics theorem)", "grade": "STRUCTURAL_ISOMORPHISM_VERIFIED", "witness_status": "GENUINE_PHYSICS_THEOREM"},
    {"id": "X5b", "map": "Noether constraint -> inert description/performance seam", "grade": "STRUCTURAL_ANALOGY", "witness_status": "BRIDGE_NOT_THEOREM"},
    {"id": "X6", "map": "choice adds (actor, permission) beyond (amount, from, to)", "grade": "STRUCTURAL_ANALOGY", "witness_status": "DEPENDS_ON_X1"},
    {"id": "X7", "map": "James 2:26 <-> unenacted truth", "grade": "METAPHORICAL", "witness_status": "THEOLOGICAL_READING_PENDING_HUMAN_RULING"}
  ],
  "formal_receipts": {
    "MATH_MORAL_OPERATIONS.lean": {
      "sha": "a548f39a…",
      "run": "MIM.06.ACTS::2026.api.11.LEAN.0001",
      "api_uuid": "api-56dbee4b",
      "theorems_named": ["ledger_projection_not_injective", "free_monoid_irreversible"],
      "compiled": true,
      "source_supplied": false,
      "axioms_printed": false,
      "sorry_free_verified": false,
      "negative_controls": false,
      "status": "MISSING_SOURCE_UNAUDITED"
    },
    "EpistemicFirewall.lean": {"status": "CONTEXT_ONLY_NOT_A_RECEIPT_FOR_THIS_PAPER"},
    "T3GraceSemantics.lean": {"status": "CONTEXT_ONLY_NOT_A_RECEIPT_FOR_THIS_PAPER"}
  },
  "verdict": {
    "C1": "SURVIVES",
    "C2": "SURVIVES_WITH_QUALIFICATION",
    "C3": "SURVIVES_WITH_QUALIFICATION",
    "C4": "SUPPORTS",
    "C5": "SURVIVES",
    "C6": "DOWNGRADE",
    "C7": "SURVIVES",
    "C8": "SURVIVES",
    "C9": "SURVIVES",
    "C10": "SURVIVES_AS_STRUCTURAL_ANALOGY",
    "C11": "SURVIVES",
    "C12": "THEOLOGICAL_INTERPRETATION",
    "overall": "PAPER_DISCIPLINED_AND_BOUNDED_THREE_SOFT_OVERREACHES_ONE_CLAUSE_FIXES"
  },
  "open_questions": [
    "Lean source for MATH_MORAL_OPERATIONS.lean (SHA a548f39a…) with #print axioms and sorry-free build log",
    "Governing Master Equation compact record and hash for MIM.06",
    "Registration or explicit paper-local labeling of UP-C10",
    "Human ruling on James 2:26 exegesis (K4)",
    "Whether A6.3's registration under A5.1 should be annotated as stance-independent for this use"
  ],
  "continuity_notes": ["CN-01", "CN-02", "CN-03", "CN-04", "CN-05"]
}
```

<!-- THEOPHYSICS_MTL_BEGIN v1 -->
{"schema":"theophysics.reader_companion/1.0","identity":{"parent_public_id":"","parent_root_uuid":"","artifact_id":"","artifact_uuid":"","identity_status":"MISSING_REQUIRES_REGISTRY"},"math_translation":{"entries":[{"id":"EQ-01","source_exact":"pi: E -> B, E=(amount,from,to,actor,permission), B=(amount,from,to)","symbolic_math":"\\pi: E \\to B,\\quad \\pi\\circ\\pi=\\pi,\\quad \\pi \\text{ not injective}","word_form":"the projection from full exchanges to balances keeps amount-from-to and drops actor and permission; applying it twice changes nothing; many exchanges map to one balance record","common_sense":"The ledger keeps the money numbers and throws away who did it and whether they were allowed.","structural_breakdown":"Projection because only some fields survive; idempotent because re-projecting a balance changes nothing; non-injective because the dropped fields are exactly what would distinguish two exchanges.","terms":[{"symbol":"pi","meaning":"projection map from exchanges to balances","theological_meaning":"not supplied by source"}],"bridge_grade":"STRUCTURAL_ANALOGY","flags":["UNAUDITED_FORMAL_WITNESS"]},{"id":"EQ-02","source_exact":"balances form a group; append-only history forms a free monoid","symbolic_math":"(B,\\circ) \\text{ group};\\quad (H,\\cdot)