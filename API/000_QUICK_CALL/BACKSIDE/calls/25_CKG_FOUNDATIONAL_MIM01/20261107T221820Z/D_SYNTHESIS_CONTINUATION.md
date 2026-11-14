```json
{
  "schema": "theophysics.ckg_foundational",
  "schema_version": "1.0",
  "identity": {
    "parent_public_id": "MIM.01.TRUTH",
    "parent_root_uuid": "936a3f9a-98a3-5842-8108-0e09827aac86",
    "artifact_id": "MIM.01.TRUTH::api.stage_d.reconciliation",
    "artifact_uuid": "",
    "identity_status": "MISSING_REQUIRES_REGISTRY",
    "identity_note": "Parent UUID is frontmatter-declared, not registry-verified. Artifact UUID not minted by this station."
  },
  "status": {
    "packet_id": "MIM.01.TRUTH",
    "title": "Objective Truth",
    "series": "MIM",
    "position": "01",
    "document_class": "declaration_register_floor_laying_paper",
    "publication_status": "NOT_PUBLICATION_APPROVED",
    "proposal_status": "AI_PROPOSED",
    "canon_status": "NOT_CANON",
    "master_equation_activated": false,
    "axiom_chain_activated": false,
    "lean_scope": "formal skeleton only; moral/theological bridge unverifiable by Lean",
    "sha256": "39625B4D…B73EA137",
    "sha256_status": "SUPPLIED_NOT_RECOMPUTED",
    "path": "…\\MIM_Math-Is-Moral\\01_MIM.01_Objective-Truth\\MIM.01.TRUTH.md",
    "missing_sources": [
      "Paper 0 (Mephistopheles' Problem) — referenced, not supplied",
      "Papers 11 and 12 — referenced, not supplied",
      "Obsidian image embeds (Pasted image 20261102123737.png, Pasted image 20261102124013.png) — content unknown",
      "DEEP API run receipt and eval report (api-9b4c3b7b) — referenced, not supplied",
      "card_MIM.01.TRUTH.html — referenced, not supplied",
      "Governing ME compact record — not supplied",
      "MIM.01-specific Lean receipt — not supplied"
    ],
    "supplied_collaborator_notes": [
      "Claude/Fable audit note, 2026-11-07 — named collaborator light pass, not canon"
    ]
  },
  "claims": [
    {"key": "MIM01-CLAIM-01", "text": "Some things are true before anyone knows them, and they stay true whether anyone ever does.", "exact_quote": true, "confidence": "HIGH", "grade": "ESTABLISHED_BY_ILLUSTRATION_AND_SELF_DEFEAT"},
    {"key": "MIM01-CLAIM-02", "text": "A fact, once it's a fact, has a claim on you: on what you're allowed to believe, and on what you're allowed to do.", "exact_quote": true, "confidence": "MODERATE", "flag": "OVERSTATED — second half handed to Papers 11–12"},
    {"key": "MIM01-CLAIM-03", "text": "A standard exists before anyone measures against it. Measurement finds the standard. It does not create it.", "exact_quote": true, "confidence": "HIGH"},
    {"key": "MIM01-CLAIM-04", "text": "The is of the orbit came with an ought for the astronomer.", "exact_quote": true, "confidence": "MODERATE", "flag": "LOCAL — obligation is epistemic/professional, not unconditional"},
    {"key": "MIM01-CLAIM-05", "text": "You ought not believe that 2 + 2 = 5.", "exact_quote": true, "confidence": "MODERATE", "flag": "Presupposes arithmetic realism"},
    {"key": "MIM01-CLAIM-06", "text": "To believe something is to take it as true. That's the whole job of a belief, the way a heart's whole job is to pump.", "exact_quote": true, "confidence": "MODERATE", "flag": "Contested premise (functionalist/evolutionary countermodels)"},
    {"key": "MIM01-CLAIM-07", "text": "The standard isn't laid on belief from outside. It's built into what believing is.", "exact_quote": true, "confidence": "LOW_TO_MODERATE", "flag": "Practice-relative objection not yet answered in body"},
    {"key": "MIM01-CLAIM-08", "text": "Hume's rule holds: you can't build an ought out of premises that have no ought in them.", "exact_quote": true, "confidence": "HIGH", "note": "Concession"},
    {"key": "MIM01-CLAIM-09", "text": "The floor of reason was never neutral: correct reasoning already answers to a standard, and an argument can fail whether its author cares or not.", "exact_quote": true, "confidence": "MODERATE", "flag": "Conditional on CLAIM-06/07"},
    {"key": "MIM01-CLAIM-10", "text": "Hume was right about the rule. What people built on top of it, a world where every fact is neutral, was never his to give them.", "exact_quote": true, "confidence": "MODERATE"},
    {"key": "MIM01-CLAIM-11", "text": "The proof is the self-defeat: the denial of truth uses truth, and the denial of every 'ought' uses one.", "exact_quote": true, "confidence": "HIGH", "flag": "Ad hominem — defeats asserting skeptic, not skepticism as position"},
    {"key": "MIM01-CLAIM-12", "text": "Before anything can be true or false, before any ought can bind, someone has to be able to tell this from that.", "exact_quote": true, "confidence": "MODERATE", "note": "Forward pointer, not argued"}
  ],
  "definitions": [
    {"key": "MIM01-DEF-01", "term": "si fallor, sum", "definition": "If I am mistaken, I exist.", "exact_quote": true},
    {"key": "MIM01-DEF-02", "term": "is-ought gap", "definition": "The rule that no 'should' comes out of an argument unless a 'should,' or a want, went in somewhere.", "exact_quote": true},
    {"key": "MIM01-DEF-03", "term": "belief (constitutive)", "definition": "To believe something is to take it as true.", "exact_quote": true},
    {"key": "MIM01-DEF-04", "term": "unconditional ought", "definition": "A 'should' with no 'if' attached.", "exact_quote": true},
    {"key": "MIM01-DEF-05", "term": "self-defeat", "definition": "The denial of truth uses truth; the denial of every 'ought' uses one.", "exact_quote": true}
  ],
  "arguments": [
    {"key": "MIM01-ARG-01", "name": "Self-defeat of the truth-denier", "premises": ["MIM01-CLAIM-01"], "conclusion": "The asserting truth-denier cannot escape truth.", "target": "asserting skeptic", "strength": "HIGH", "type": "pragmatic/transcendental"},
    {"key": "MIM01-ARG-02", "name": "Constitutive norm of belief", "premises": ["MIM01-AX-02", "MIM01-CLAIM-06", "MIM01-CLAIM-07"], "conclusion": "Believing a falsehood is a mistake independent of want.", "target": "asserting ought-denier", "strength": "LOW_TO_MODERATE", "type": "constitutive-norm argument", "status": "ARGUED_NOT_ESTABLISHED", "gap": "practice-relative objection unanswered in body"},
    {"key": "MIM01-ARG-03", "name": "Self-defeat of the ought-denier", "premises": ["MIM01-CLAIM-11"], "conclusion": "The asserting ought-denier uses an ought to deny ought.", "target": "asserting skeptic", "strength": "HIGH", "type": "pragmatic/transcendental"},
    {"key": "MIM01-ARG-04", "name": "Practice-relative repair (proposed, not in body)", "premises": ["belief is a life norm, not a practice norm", "the skeptic must believe his own objection to assert it"], "conclusion": "The 'if you are a believer' condition cannot be exited.", "target": "asserting practice-relativist", "strength": "MODERATE", "type": "constitutive-norm repair", "status": "PROPOSED_NOT_IN_BODY", "residual_gap": "silent skeptic not caught"}
  ],
  "operators": [
    {"key": "MIM01-OP-01", "symbol": "true(p) ⟹ believing ¬p is a mistake", "kind": "material implication schema", "status": "SCHEMA_NOT_THEOREM", "flags": ["UNDEFINED_TERM: mistake", "NO_EXPLICIT_QUANTIFIERS", "IMPLICATION_STRENGTH_UNSPECIFIED"], "source": "Stage B EQ-01"}
  ],
  "boundaries": [
    {"key": "MIM01-BND-01", "text": "Does not prove God.", "status": "EXPLICIT_LIMIT"},
    {"key": "MIM01-BND-02", "text": "Does not prove which moral rules are true.", "status": "EXPLICIT_LIMIT"},
    {"key": "MIM01-BND-03", "text": "Does not refute the silent skeptic.", "status": "EXPLICIT_LIMIT"},
    {"key": "MIM01-BND-04", "text": "Illustrations illustrate; they do not prove.", "status": "EXPLICIT_LIMIT"},
    {"key": "MIM01-BND-05", "text": "Boundary card is correct and unusually clean; preserve verbatim downstream.", "status": "AUDIT_CONFIRMED"}
  ],
  "axiom_links": [
    {"key": "MIM01-AX-01", "text": "Truth is independent of knowers.", "exact_quote": false, "status": "PARAPHRASE of CLAIM-01"},
    {"key": "MIM01-AX-02", "text": "Belief has a constitutive aim at truth.", "exact_quote": true, "attribution": "Williams", "status": "ATTRIBUTED_NOT_DEFENDED"},
    {"key": "MIM01-AX-03", "text": "Laws of logic are laws of how one ought to think.", "exact_quote": true, "attribution": "Frege", "status": "ATTRIBUTED_NOT_DEFENDED"},
    {"key": "MIM01-AX-04", "text": "A fact can never give you a 'should'.", "exact_quote": true, "attribution": "Hume", "status": "CONCEDED"},
    {"key": "MIM01-AX-05", "text": "The silent skeptic is not refuted.", "exact_quote": true, "status": "EXPLICIT_LIMIT"},
    {"key": "MIM01-AX-06", "text": "Axiom Chain has no epistemic-normativity coordinate; nearest (A11.1, A11.2) are moral, downstream of BC6.", "exact_quote": false, "status": "CROSSWALK_GAP", "source": "Stage B §4.2, §4.5"}
  ],
  "bridge_grades": [
    {"key": "MIM01-BRG-01", "bridge": "Apollo 13 illustration → truth-independence", "grade": "STRUCTURAL_ANALOGY", "carries": "defect claim", "breaks_at": "obligation claim"},
    {"key": "MIM01-BRG-02", "bridge": "Kepler/Mars ellipse → standard-before-measurement", "grade": "STRUCTURAL_ANALOGY", "carries": "defect claim", "breaks_at": "unconditional obligation (only intra-practice)"},
    {"key": "MIM01-BRG-03", "bridge": "Crooked ruler → measurement vs standard", "grade": "STRUCTURAL_ANALOGY", "carries": "steps 1–9", "breaks_at": "step 10 (unconditional ought)"},
    {"key": "MIM01-BRG-04", "bridge": "Heart → belief", "grade": "STRUCTURAL_ANALOGY", "carries": "defect only", "breaks_at": "obligation claim", "note": "Weaker than ruler for obligation; retire before repair"},
    {"key": "MIM01-BRG-05", "bridge": "2+2=5 → arithmetic realism", "grade": "STRUCTURAL_ANALOGY", "carries": "against realist", "breaks_at": "fictionalist/formalist"},
    {"key": "MIM01-BRG-06", "bridge": "Master Equation coordinates A1.2, A1.1/A1.0", "grade": "STRUCTURAL_ISOMORPHISM", "status": "PROVISIONAL", "note": "Zero coordinates materially activated"},
    {"key": "MIM01-BRG-07", "bridge": "Theological reading of truth-as-floor", "grade": "METAPHORICAL", "note": "Interpretation only; not proof"}
  ],
  "evidence": [
    {"key": "MIM01-EV-01", "text": "Apollo 13 oxygen tank rupture — fact obtained before knowledge, unchanged by knowledge.", "role": "illustration", "argumentative_weight": "INERT", "confidence": "HIGH (fact)"},
    {"key": "MIM01-EV-02", "text": "Kepler's Mars ellipse — orbit was elliptical before Kepler computed it.", "role": "illustration", "argumentative_weight": "INERT", "confidence": "HIGH (fact)"},
    {"key": "MIM01-EV-03", "text": "Augustine, si fallor sum — the doubter presupposes existence.", "role": "historical precedent", "argumentative_weight": "SUPPORTIVE", "confidence": "HIGH"},
    {"key": "MIM01-EV-04", "text": "Hume, is-ought passage — no ought from is alone.", "role": "conceded premise", "argumentative_weight": "LOAD_BEARING_CONCESSION", "confidence": "HIGH"},
    {"key": "MIM01-EV-05", "text": "Frege, laws of logic as laws of thought.", "role": "attributed premise", "argumentative_weight": "SUPPORTIVE", "confidence": "MODERATE"},
    {"key": "MIM01-EV-06", "text": "Williams, belief aims at truth.", "role": "attributed premise", "argumentative_weight": "LOAD_BEARING", "confidence": "MODERATE (contested)"},
    {"key": "MIM01-EV-07", "text": "Crooked ruler thought experiment.", "role": "illustration", "argumentative_weight": "INERT", "confidence": "HIGH"},
    {"key": "MIM01-EV-08", "text": "Heart/pump analogy.", "role": "illustration", "argumentative_weight": "INERT (undercuts obligation)", "confidence": "HIGH"}
  ],
  "rivals": [
    {"key": "MIM01-RIV-01", "name": "Practice-relative constitutive norms (chess/knife)", "strength": "STRONGEST", "status": "NAMED_NOT_ANSWERED_IN_BODY", "repair": "life-norm vs practice-norm distinction (proposed, not in body)", "residual": "silent skeptic"},
    {"key": "MIM01-RIV-02", "name": "Functionalist countermodel to constitutive aim", "strength": "STRONG", "status": "NOT_DEFENDED", "type": "premise objection"},
    {"key": "MIM01-RIV-03", "name": "Evolutionary countermodel to constitutive aim", "strength": "STRONG", "status": "NOT_DEFENDED", "type": "premise objection"},
    {"key": "MIM01-RIV-04", "name": "Silent skeptic / skepticism as position", "strength": "MODERATE", "status": "CONCEDED", "note": "Paper's target is asserting skeptic"},
    {"key": "MIM01-RIV-05", "name": "Deflationism about truth", "strength": "MODERATE", "status": "NOT_ADDRESSED"},
    {"key": "MIM01-RIV-06", "name": "Expressivism about normativity", "strength": "MODERATE", "status": "NOT_ADDRESSED"},
    {"key": "MIM01-RIV-07", "name": "Pragmatist account of belief", "strength": "MODERATE", "status": "NOT_ADDRESSED"},
    {"key": "MIM01-RIV-08", "name": "Cuneo, companions-in-guilt (priority/novelty)", "strength": "STRUCTURAL", "status": "NOT_CITED", "type": "novelty issue, not refutation"}
  ],
  "kill_conditions": [
    {"key": "MIM01-KILL-01", "condition": "A sound published argument that constitutive norms are always practice-relative and never life norms.", "targets": "MIM01-ARG-02, MIM01-ARG-04", "status": "OPEN"},
    {"key": "MIM01-KILL-02", "condition": "A sound functionalist or evolutionary countermodel showing belief has no constitutive aim at truth.", "targets": "MIM01-AX-02, MIM01-ARG-02", "status": "OPEN"},
    {"key": "MIM01-KILL-03", "condition": "A formalization showing the schema cannot be made a theorem under any interpretation.", "targets": "MIM01-OP-01", "status": "OPEN"},
    {"key": "MIM01-KILL-04", "condition": "A registry record showing an epistemic-normativity coordinate already in the Axiom Chain.", "targets": "MIM01-AX-06", "status": "OPEN"},
    {"key": "MIM01-KILL-05", "condition": "A published argument showing the paper's route is not structurally Cuneo's.", "targets": "MIM01-RIV-08", "status": "OPEN (would resolve novelty in paper's favor)"}
  ],
  "verdict": {
    "code": "ARGUED_NOT_ESTABLISHED",
    "summary": "Core thesis (T1) holds by illustration and self-defeat. Central argument (T2 via constitutive norm) is argued but not established: strongest objection (practice-relative norms) named but not answered in body; constitutive-aim premise contested and undefended against countermodels.",
    "confidence": {"T1": "MODERATE", "T2": "LOW_TO_MODERATE"},
    "formal_status": "SCHEMA_NOT_THEOREM",
    "crosswalk_status": "ZERO_COORDINATES_ACTIVATED; TWO_PROVISIONAL_ADJACENCIES",
    "novelty_status": "REDISCOVERY_OF_CUNEO_2007; NOT_CITED",
    "boundary_status": "CORRECT_AND_CLEAN",
    "plain_language": "Right about the big thing (truth is independent of knowers; you cannot argue against truth without using it). Shaky about the small thing (that truth puts an unconditional ought on belief): the argument has a hole the paper names but has not yet patched in the body."
  },
  "open_questions": [
    "Is the life-norm vs practice-norm distinction sound, and does it survive the silent skeptic?",
    "Does belief have a constitutive aim at truth, or is that a functionalist/evolutionary artifact?",
    "Is the paper's route to the conclusion new relative to Cuneo, or a restatement?",
    "Should the heart analogy be retired in favor of the ruler for the obligation claim?",
    "Does the Axiom Chain need a new epistemic-normativity coordinate, or a bridge to A11.1/A11.2?"
  ],
  "provenance": {
    "stage": "D — FINAL RECONCILIATION",
    "upstream_stages": ["A", "B", "C"],
    "reconciliation_discipline": "Confidence and correspondence grades lowered where upstream disagreement or missing source requires; none raised.",
    "agreements": [
      "T1 is strongest and most defensible (Stage C STRONGEST-1; Stage A CLAIM-01).",
      "Constitutive-norm move is load-bearing and not yet repaired in body (Stage A Leg C; Stage C Rival B / STRUCTURAL-1).",
      "Formal line is a schema, not a theorem (Stage B EQ-01).",
      "Illustrations carry defect, not obligation (Stage A §4; Stage C Counterexamples 2, 4).",
      "Self-defeat is ad hominem in the technical sense (Stage A Leg D; Stage C Rival C).",
      "Position is a rediscovery of Cuneo 2007 (Stage A audit note; Stage C Rival F).",
      "Zero ME coordinates materially activated; two provisional adjacencies (Stage B §3).",
      "Axiom Chain lacks epistemic-normativity coordinate (Stage B §4.2, §4.5)."
    ],
    "disagreements_reconciled": [
      "Analogy grades: both STRUCTURAL_ANALOGY at best; heart weaker than ruler for obligation; retire heart before repair.",
      "Identity: MISSING_REQUIRES_REGISTRY; parent UUID frontmatter-declared only.",
      "Practice-relative objection: STRUCTURAL-1 is governing kill condition; repair proposed but not in body; confidence LOW_TO_MODERATE pending repair.",
      "Rivals introduced by Stage C recorded; none defeated; none raised to kill condition because paper's narrow target survives them."
    ],
    "build_next": [
      {"key": "BN-1", "action": "Add practice-relative repair to body before reader raises chess/knife objection; distinguish practice norms (exitable) from life norms (non-exitable); concede silent skeptic.", "completion": ["repair in body", "names and answers chess/knife", "concedes silent skeptic", "tested against Stage C MUST DEFEND-2", "reader finds objection pre-answered"], "blast_radius": "STRUCTURAL-1"},
      {"key": "BN-2", "action": "Cite Cuneo, The Normative Web (2007); position paper as new route or restatement; narrow novelty claim.", "completion": ["Cuneo cited in body", "positioning paragraph states (a) or (b)", "novelty narrowed", "citation verified against actual text"], "blast_radius": "STRUCTURAL-4"},
      {"key": "BN-3", "action": "Apply five narrow replacements (OVERSTATED-1..5); move silent-skeptic concession to own paragraph.", "completion": ["all five applied", "silent-skeptic own paragraph", "rhetoric matches argument", "skim-reader takes away defended claim"], "blast_radius": "LOCAL-3, OVERSTATED-1..5"}
    ],
    "continuity_notes": [
      {"key": "CN-1", "topic": "Practice-relative repair is load-bearing missing piece", "confidence": "HIGH needed; MODERATE sufficient", "falsifier": "sound argument that constitutive norms are always practice-relative", "status": "MODEL_NOTE_NOT_CANON"},
      {"key": "CN-2", "topic": "Axiom Chain lacks epistemic-normativity coordinate", "confidence": "HIGH lacks; MODERATE new-coordinate-vs-bridge", "falsifier": "registry record showing existing coordinate", "status": "MODEL_NOTE_NOT_CANON"},
      {"key": "CN-3", "topic": "Position is rediscovery of Cuneo", "confidence": "HIGH structurally same; MODERATE adds nothing new", "falsifier": "published argument that route is not Cuneo's", "status": "MODEL_NOTE_NOT_CANON"},
      {"key": "CN-4", "topic": "Heart analogy undercuts obligation claim", "confidence": "HIGH gives defect not obligation; MODERATE retire before repair", "falsifier": "argument that broken heart is blameworthy in relevant sense", "status": "MODEL_NOTE_NOT_CANON"},
      {"key": "CN-5", "topic": "Formal line is schema not theorem", "confidence": "HIGH schema; MODERATE rhetoric overstates", "falsifier": "formalization with quantifiers, truth condition for 'mistake', specified implication strength", "status": "MODEL_NOTE_NOT_CANON"}
    ],
    "lean_scope_note": "Lean can verify only the stated formal skeleton (MIM01-OP-01 as schema); it cannot verify the moral or theological bridge (MIM01-BRG-07, MIM01-ARG-02's normative conclusion).",
    "generated_by": "api.stage_d.reconciliation",
    "generated_at": "continuation pass — compact completion"
  }
}
```

**Human summary**

- **What the paper is:** A floor-laying declaration paper, not a proof paper. It asserts that truth is knower-independent (T1) and that facts carry a claim on belief (T2), defending T2 by relocating the ought into the constitutive norm of belief rather than deriving it from neutral facts.
- **What holds:** T1 is strong and well-supported by illustration and self-defeat. The paper's boundary card is unusually clean and should be preserved verbatim. Hume's rule is honestly conceded.
- **What breaks:** The central move (constitutive norm → unconditional ought) is argued but not established. The strongest objection — that constitutive norms are practice-relative and exitable