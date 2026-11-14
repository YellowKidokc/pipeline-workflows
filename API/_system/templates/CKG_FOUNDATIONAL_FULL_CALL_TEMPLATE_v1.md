# CKG Foundational Full Call Template v1

**Status:** PROPOSED FOR DAVID'S REVIEW — bounded pilot only  
**Purpose:** Produce one complete, readable, machine-traceable view of a paper by joining the strongest parts of CKG V4, the CKG Atom contract, and the DeepSeek Foundational Call.  
**Authority:** AI output is `AI_PROPOSED`. It is not canon, publication approval, formal verification, or a registry ruling.

## What this contract joins

This template preserves three different jobs without confusing them:

1. **Readable CKG:** What the paper says, how it moves, every serious leg of the issue, what holds, what breaks, and what to build next.
2. **Machine CKG:** Exact claims, definitions, axioms, evidence, objections, registers, dependencies, source spans, and typed edges.
3. **Foundational analysis:** Operators, boundaries, anchor analogy, Master Equation activation, axiom dependencies, correspondence grades, Lean scope, rivals, kill conditions, definitions, and translation layers.

The final artifact must let David see the entire paper at a glance while allowing Python, Excel, Obsidian, and later stations to extract the same claims without rereading prose.

---

## 1. Required input packet

### Always required

- Theophysics Work Covenant, with SHA-256.
- Source paper body, stable public ID, root UUID if already registry-issued, source path, and SHA-256.
- This call contract and output schema, each with SHA-256.
- Paper status and authority label if known; otherwise `UNKNOWN_NOT_INFERRED`.
- Prior CKG/DeepSeek outputs only as labeled historical analyses, never as source truth.

### Retrieve only when materially activated

- Governing Master Equation compact record and law dictionary.
- Relevant axiom dependency neighborhood, not an automatic dump of the first twenty or all axioms.
- Exact Lean files, build receipts, `#print axioms`, and negative controls tied to activated claims.
- Primary or scholarly sources needed to check quotations, dates, historical claims, scientific claims, or definitions.
- Series context needed to distinguish what this paper contributes from what earlier papers already established.
- Model-owned continuity notes, read after the source and labeled `MODEL_NOTE_NOT_CANON`.

### Packet-integrity rule

Before analysis, emit:

```json
{
  "present": [],
  "missing": [],
  "hashes_checked": [],
  "authority_unknown": [],
  "packet_verdict": "READY | READY_WITH_GAPS | STOP_MISSING_SOURCE"
}
```

Missing evidence must propagate into the final synthesis. No later section may silently fill a missing source from memory.

---

## 2. Epistemic and discovery contract

### Theological frame

The project begins from the theological premise that God is real and asks whether structures discovered across creation, reason, conscience, history, relationship, revelation, and Christ form a coherent distributed witness. Science does not vote God into existence, and no equation, analogy, formal receipt, or convergence score becomes theological proof merely by appearing in the framework.

### Required separation

Always distinguish:

```text
SOURCE TEXT
  -> PREMISE
  -> FORMAL CONSEQUENCE
  -> MODEL INTERPRETATION
  -> EMPIRICAL CLAIM
  -> CROSS-DOMAIN BRIDGE
  -> PHILOSOPHICAL OR THEOLOGICAL READING
  -> CANON OR HUMAN RULING
```

### Freedom to answer honestly

Permitted outputs include:

- `I DO NOT KNOW`
- `INSUFFICIENT EVIDENCE`
- `NO WARRANTED MAPPING`
- `FRAMEWORK_NOT_ACTIVATED`
- `REQUEST SOURCE`
- `RULING_REQUIRED`
- `SURVIVES`
- disagreement with the paper, framework, prompt, or prior AI output
- transparent correction of an earlier mistake

### Constructive discovery permission

The evaluator is encouraged to pause when it notices an adjacent connection that could strengthen, test, or reorganize the framework. It may propose analogies, homomorphisms, embeddings, structural correspondences, isomorphisms, countermodels, new tests, or new questions.

Every discovery must follow:

```text
NOTICE -> NAME -> MODEL -> COMPARE -> TRY TO BREAK -> GRADE -> PRESERVE OR REVISE
```

No discovery becomes canon merely because it is interesting.

### Mistake correction

When correcting a prior claim:

1. quote or identify the old claim;
2. state the error or overstatement plainly;
3. name the evidence or reasoning that changed the assessment;
4. give the narrow corrected claim;
5. append `supersedes` without deleting the historical record.

---

## 3. Execution architecture

Run as staged calls with a final reconciliation. Each stage has one job and returns valid JSON plus its Markdown section. A stage may read earlier outputs, but it may not treat an earlier AI conclusion as evidence.

```text
S0  PACKET INTEGRITY
        |
S1  OWN-TERMS MAP + DETAILED SYNOPSIS
        |
S2  QUESTION LADDER + ANCHOR ANALOGY
        |
S3  CLAIM / DEFINITION / EVIDENCE GRAPH
        |
S4  EVERY SERIOUS LEG + HISTORICAL WITNESSES
        |
S5  OPERATORS / BOUNDARIES / MATH TRANSLATION
        |
S6  ME COORDINATES + AXIOM DEPENDENCIES
        |
S7  BRIDGE GRADING + FORMAL / LEAN AUDIT
        |
S8  RIVALS / COUNTERMODELS / KILL CONDITIONS
        |
S9  PARAGRAPH WALK + READER EXPERIENCE
        |
S10 DEFINITIONS + THREE-AUDIENCE TRANSLATION
        |
S11 SYNTHESIS / AUDIT / BUILD NEXT
        |
    JSON + MARKDOWN + EXCEL ROWS + OBSIDIAN VIEW
```

The stages are described below. The runner may checkpoint and resume stages whose source, prompt, model, and hashes have not changed.

---

## S0 — Packet integrity and identity

Record:

- public ID and registry status;
- root UUID and whether registry-issued;
- source and artifact hashes;
- source version;
- exact materials supplied;
- missing controlling records;
- historical outputs included for comparison;
- whether the call may proceed.

Never mint a permanent identity inside CKG. Request one from the registry when absent.

---

## S1 — Own-terms map and detailed synopsis

Read the paper without activating the framework.

Return:

- title, domain, type, governing question, and the paper's answer;
- a detailed 600–900 word synopsis following the paper in order;
- section-to-section handoffs;
- central finding in the paper's own terms;
- author's stated boundary and qualifications;
- what the paper does not attempt to establish;
- important content that does not fit the schema.

This is faithful description, not evaluation.

---

## S2 — Question ladder and early-life-familiar anchor analogy

### Question ladder

Begin with the paper's governing question. Descend three to five levels, answering from the paper or stating where it stops. The last rung names the deepest question actually reached.

### Anchor analogy

Choose one analogy familiar from early life that can carry as much of the paper as possible. Age ten is an example, not a hard audience limit.

Return:

- the single anchor situation;
- a mapping from each major paper movement to the analogy;
- where the analogy clarifies;
- exactly where it breaks;
- the minimum necessary local supplements;
- whether the paper could be taught through the analogy without distorting its claim.

Do not use twenty disposable analogies where one durable walk-through will work.

---

## S3 — Atomic CKG map

Extract every load-bearing object. Non-empty quotations must be exact substrings of the source.

### Object types

- `CLAIM`
- `DEFINITION`
- `AXIOM_OR_PREMISE`
- `EVIDENCE`
- `OBJECTION`
- `COUNTERMODEL`
- `OPERATOR`
- `BOUNDARY_CONDITION`
- `PREDICTION`
- `OPEN_QUESTION`

### Registers

- `FORMAL_MATHEMATICAL`
- `PHYSICAL`
- `EMPIRICAL`
- `HISTORICAL`
- `PHILOSOPHICAL`
- `MORAL`
- `THEOLOGICAL`
- `SCRIPTURAL_TESTIMONY`
- `ANALOGICAL`
- `META_METHOD`

### Object schema

```json
{
  "key": "C1",
  "type": "CLAIM",
  "register": "PHILOSOPHICAL",
  "quote": "exact source substring or empty when inferred",
  "source_span": {"section": "", "start": null, "end": null},
  "statement": "faithful normalized statement",
  "premises": ["P1"],
  "supports": ["C2"],
  "attacks": [],
  "evidence": ["E1"],
  "status": "SOURCE_ASSERTED | INFERRED | UNRESOLVED",
  "reason": "classification rationale"
}
```

### Typed edges

Use only explicit edge types:

`ENTAILS`, `SUPPORTS`, `DEFINES`, `ASSUMES`, `CONTEXTUALIZES`, `IDENTIFIES`, `ANALOGIZES`, `TESTS`, `FALSIFIES`, `CONTRADICTS`, `SUPERSEDES`, `DEPENDS_ON`.

Do not use `ENTAILS` where the relationship is interpretive, analogical, testimonial, or merely supportive.

---

## S4 — Every serious leg and historical witnesses

Map the strongest serious positions answering the governing question—not merely two fashionable sides. Usually five to eight legs are appropriate.

For every leg:

- state it at full strength;
- identify historical and modern witnesses when verifiable;
- state whether the paper uses, answers, or ignores it;
- explain why it is accepted or dismissed;
- rule whether that dismissal is fair;
- name the strongest leg against the paper.

Historical thinkers are independent witnesses, not automatically David's sources. Never invent attribution. Mark uncertain names, works, dates, or quotations `UNVERIFIED`.

Then state:

- the paper's own argument in four to eight steps;
- which moves have precedent;
- what appears genuinely new in this presentation;
- where the argument could go next.

---

## S5 — Operators, boundaries, and math translation

For each mathematical or procedural claim, extract:

- operator or map;
- domain and codomain;
- inputs and outputs;
- composition rule;
- identity, inverse, idempotence, commutativity, linearity, or other applicable property;
- invariant or conserved quantity;
- information preserved;
- information discarded;
- admissible domain and boundary conditions;
- failure states;
- physical procedure, when any;
- claimed moral or theological act, when any.

### Math Translation Layer entry

```json
{
  "translation_id": "MTL-001",
  "source_claim": "C1",
  "source_exact": "",
  "symbolic_form": "",
  "symbol_ledger": [],
  "word_form": "",
  "common_sense_form": "",
  "anchor_analogy_form": "",
  "theophysics_reading": "",
  "boundary": "",
  "bridge_grade": "",
  "programmatic_removal_markers": ["THEOPHYSICS_MTL_BEGIN", "THEOPHYSICS_MTL_END"]
}
```

The translation layer must be removable programmatically without deleting the paper's source text or core verdict.

---

## S6 — Master Equation and axiom dependency activation

### Master Equation

Activate only coordinates materially used by the paper. For each coordinate return:

- governing version and hash;
- activation grade: `CENTRAL`, `MATERIAL`, `SUPPORTING`, `MENTIONED`, or `FRAMEWORK_NOT_ACTIVATED`;
- source claim IDs;
- justification;
- best objection;
- whether the assignment is controlling or provisional.

Never fill every coordinate merely because a vector has empty slots.

### Axiom retrieval

Use semantic dependency search and graph traversal from the paper's claims. Return:

- exact axiom IDs and texts;
- dependency path;
- role: premise, definition, support, test, or contrast;
- authority and version;
- whether the paper assumes, supports, contests, or develops it;
- weakest-premise ceiling;
- unregistered premise candidates;
- registration/content mismatches.

Graph registration is not truth. A paper may independently establish a mathematical fact without inheriting every upstream framework stance under which a similarly named axiom was registered.

---

## S7 — Correspondence grading and formal audit

### Grade every cross-domain claim

Allowed grades:

1. `METAPHOR`
2. `ANALOGY`
3. `STRUCTURAL_CORRESPONDENCE`
4. `HOMOMORPHISM_CANDIDATE`
5. `HOMOMORPHISM_WITNESSED`
6. `EMBEDDING_CANDIDATE`
7. `EMBEDDING_WITNESSED`
8. `ISOMORPHISM_CANDIDATE`
9. `ISOMORPHISM_WITNESSED`
10. `IDENTITY_CLAIM`
11. `NO_WARRANTED_MAPPING`

For every grade state **why it is not higher**.

An isomorphism requires:

- two specified structures;
- explicit forward and inverse maps;
- left- and right-inverse witnesses;
- preservation of the relevant operations and relations;
- stated scope and boundary conditions.

A genuine theorem connecting two mathematical objects is not automatically an isomorphism.

### Formal/Lean audit

For every supplied formal receipt:

- exact file and SHA-256;
- environment and versions;
- theorem statement;
- build result;
- imports and assumptions;
- `#print axioms`;
- `sorry`, `admit`, unsafe, or custom axioms;
- negative controls;
- paper claim IDs supported;
- explicit non-implications.

`compiled: true` alone is not an audited proof receipt. Lean never verifies the physical, moral, or theological bridge unless that bridge itself is encoded as an explicit premise—and then it verifies only the conditional derivation.

---

## S8 — Rivals, countermodels, and kill conditions

Try to defeat the paper before improving it.

Return:

- strongest rival accounts;
- internal counterexamples;
- external countermodels;
- category errors;
- equivocations or register crossings;
- alternative explanations;
- evidence that would change the verdict;
- one or more concrete kill conditions;
- blast radius for every failure: `INERT`, `LOCAL`, or `STRUCTURAL`.

Use claim verdicts:

- `SURVIVES`
- `SURVIVES_WITH_QUALIFICATION`
- `SUPPORTED`
- `CONTESTED`
- `DOWNGRADE`
- `OVERSTATED`
- `REFUTED`
- `INSUFFICIENT_EVIDENCE`
- `THEOLOGICAL_INTERPRETATION`
- `OPEN`

Give what survives the same seriousness as what fails.

---

## S9 — Paragraph walk and reader experience

Walk the paper section by section. For each section state:

- its job;
- whether it follows from the prior section;
- whether it fulfills its promise;
- strongest line;
- point of reader confusion or loss;
- whether the anchor analogy remains usable;
- whether technical depth arrives in the right order.

End with the single structural change that would most improve the paper.

---

## S10 — Definitions and three-audience translation

Identify every term above an ordinary eighth-grade reading level that is necessary to understand the paper. Do not define ordinary words unnecessarily.

For each term return:

- exact term;
- source sentence;
- plain definition;
- formal or discipline-specific definition;
- preferred authoritative source;
- common-sense example;
- anchor-analogy explanation;
- Theophysics interpretation, explicitly separated;
- linked Obsidian concept ID if known;
- uncertainty or competing definitions.

Prefer authoritative discipline sources. For philosophy and philosophy of science, prefer the Stanford Encyclopedia of Philosophy when directly applicable; do not fabricate quotations.

Produce three synchronized projections:

1. **Early-life/everyday:** story, anchor analogy, question answered, practical meaning.
2. **General educated:** argument, evidence, definitions, objections, boundary.
3. **Academic/formal:** exact claims, premises, equations, assumptions, sources, countermodels, receipts, and standing.

The three projections may differ in vocabulary and depth, never in verdict or epistemic status.

---

## S11 — Final synthesis, audit, and build next

### Human-readable closeout

Return:

- what the paper is;
- its central finding;
- what held;
- what broke;
- what is overstated and the narrow defensible replacement;
- strongest argument against it;
- defeat condition;
- correspondence grades;
- formal verification status;
- open questions;
- exactly three next-build actions with completion criteria;
- plain-language verdict;
- technical verdict.

### Reconciliation rules

1. Every final claim cites an upstream object or finding ID.
2. Synthesis may lower a correspondence or confidence grade, never raise it without a new witness.
3. Every upstream `MISSING_SOURCE`, `UNVERIFIED`, or `INSUFFICIENT_EVIDENCE` propagates.
4. The author's stated boundary is a ceiling unless the final explicitly explains why it is wrong.
5. Corrections are append-only and identify what they supersede.
6. Synthesis introduces no claim absent from upstream stages.
7. Exact quotations are validated programmatically against the source.

### Continuity notes

Return zero to five notes. Each must contain:

```json
{
  "note_id": "",
  "claim": "",
  "evidence_reference": "",
  "confidence": "",
  "falsifier": "",
  "status": "MODEL_NOTE_NOT_CANON"
}
```

Continuity notes are read after the source on future calls. They cannot authorize canon, file mutation, identity issuance, or factual promotion.

---

## 4. Final output package

### Markdown reader companion

Order:

1. Identity and packet status
2. One-page overview
3. Detailed synopsis
4. Question ladder
5. Anchor analogy
6. Argument legs and historical witnesses
7. Paper's argument and novelty
8. Claim discipline
9. Evidence
10. Operators and boundary conditions
11. Master Equation and axiom activation
12. Correspondence grades
13. Formal/Lean audit
14. Rivals, countermodels, and kill conditions
15. Paragraph walk
16. Definitions and three-audience translation
17. Final audit and build next
18. Original paper or stable link to it

### JSON authority-neutral analysis

```json
{
  "schema": "theophysics.ckg_foundational/1.0",
  "status": "AI_PROPOSED",
  "identity": {},
  "packet": {},
  "own_terms": {},
  "objects": [],
  "edges": [],
  "question_ladder": [],
  "anchor_analogy": {},
  "argument_legs": [],
  "operators": [],
  "math_translation": [],
  "master_equation": {},
  "axiom_dependencies": [],
  "correspondences": [],
  "formal_receipts": [],
  "rivals": [],
  "kill_conditions": [],
  "definitions": [],
  "verdicts": [],
  "open_questions": [],
  "next_build": [],
  "continuity_notes": [],
  "provenance": {}
}
```

### Excel rows

Excel receives normalized rows, not rewritten prose:

- `RUNS`
- `CLAIMS`
- `EDGES`
- `EVIDENCE`
- `OPERATORS`
- `ME_COORDINATES`
- `AXIOM_DEPENDENCIES`
- `CORRESPONDENCES`
- `FORMAL_RECEIPTS`
- `DEFINITIONS`
- `VERDICTS`
- `OPEN_QUESTIONS`

Workbook updates remain governed by the canonical registry and review process. A CKG run proposes rows; it does not overwrite a master workbook automatically.

### Obsidian view

Obsidian receives the readable Markdown companion plus stable links to claims, definitions, evidence, formal receipts, and the original source. YAML stays minimal and follows the controlling ten-field schema; changing sidecar data remains in the sidecar.

### Statistics matrix

The statistics matrix is a visualization consumer, not an evidentiary authority. Objective metrics should be computed locally; AI-judged metrics must record model, prompt hash, run count, agreement, and confidence. Prototype/demo numbers must never appear as paper results.

---

## 5. Run overlay — ask without rewriting the contract

Before a run, the launcher may ask David up to five optional questions:

1. What is the paper's ID or source path?
2. Is there a controlling Master Equation record for this run?
3. Which formal receipts should be treated as candidates for audit?
4. What additional question matters for this paper?
5. Is there anything DeepSeek should actively try to disprove or discover?

The answers form a versioned run overlay. They do not modify this template.

---

## 6. Pilot acceptance criteria

A bounded pilot passes only if:

- every quotation validates against the source;
- all outputs parse as JSON where required;
- no missing source is silently repaired;
- framework coordinates are allowed to remain inactive;
- axiom retrieval is relevant rather than exhaustive;
- each correspondence explains why it is not graded higher;
- Lean scope and non-implications are explicit;
- rivals and kill conditions are real rather than ceremonial;
- all three audience projections preserve the same verdict;
- the final synthesis contains no orphan conclusions;
- the result remains labeled `AI_PROPOSED`;
- no file, identity, workbook, or canon standing is mutated without human approval.

---

## 7. Open review questions

1. Which CKG V4 sections should remain separate calls, and which can safely share a call?
2. Should the detailed synopsis remain 600–900 words for every paper or scale by paper length?
3. Should `TRUE/FALSE` remain the readable CKG ruling language while the machine layer retains graded verdicts?
4. Which historical-witness categories should be always checked versus retrieved semantically?
5. Which definition authorities control physics, mathematics, theology, and biblical studies?
6. Which objective statistics are mandatory before AI analysis begins?
7. Should the paragraph walk operate by headings, paragraphs, or claim clusters?
8. Which Excel workbook and tabs receive proposed CKG rows after review?
9. Should MIM.06 remain the first full-pipeline pilot after its missing Lean source and ME record are retrieved?
10. What additional material from the older CKG variants should be folded in before the contract is frozen?
