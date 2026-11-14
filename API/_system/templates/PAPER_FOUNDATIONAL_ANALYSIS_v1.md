# Foundational Per-Paper Analysis Template v1

**Status:** PROPOSED TEMPLATE — review before making this a mandatory CKG contract  
**Purpose:** One repeatable analysis spine for every substantial paper. It extends the generic API review with the Theophysics-specific questions that CKG must not omit.  
**Authority:** Analytical output is a proposal with receipts. It cannot mint IDs, change canon, or upgrade a bridge by assertion.

---

## 0. Identity, source, and scope

| Field | Required value |
|---|---|
| Registry ID | `SERIES.POSITION.SLUG` supplied by registry |
| Source version and SHA-256 |  |
| Title and series |  |
| Paper type | closed value from registry |
| Dominant argument form | closed value from registry |
| Truth / verification / canon status | closed values; do not infer promotion |
| Analysis model, provider, prompt hash, run ID |  |
| Tested scope | exact pages, sections, or full paper |
| Not inspected | explicit list |

The ten registry fields are recorded in the sidecar/output record: `id`, `series`, `type`, `role_mix`, `argument`, `truth`, `verification`, `canon`, `subjects`, and `laws`.

## 1. The ordinary-language spine

Explain the paper before analyzing it technically.

1. State the central point in one sentence an eighth-grade reader can understand.
2. Build one child-familiar central analogy.
3. Map every major reasoning step onto one ordered path.
4. For each step, record what the reader must carry into the next step.
5. State exactly where the analogy stops matching.

Do not introduce symbols until the ordinary sequence is intelligible. Do not force one analogy through an unmatched step.

## 2. Definitions and word gate

Define every term above an eighth-grade reading level and every specialized ordinary word.

| Term | Plain definition | Category | Simple analogy | Source tier/status | Obsidian target | First appearance |
|---|---|---|---|---|---|---|

Prefer approved project definitions for framework terms, SEP for philosophy, IEP secondarily, supplied primary/technical sources for science and mathematics, and Wikipedia only for general orientation. Never invent a quotation or pretend retrieval occurred.

Identify equivocation: where does the same word change meaning between domains or steps?

## 3. Philosophical lineage and procedure family

### 3.1 Philosophical fit

| Tradition / philosopher | Shared proposition or method | Exact fit | Difference | Source checked? |
|---|---|---|---|---|

Check relevant families without forcing them: realism, nominalism, Platonism, Aristotelianism, Thomism, Augustinianism, phenomenology, personalism, process philosophy, natural law, virtue ethics, deontology, consequentialism, pragmatism, philosophy of science, structural realism, critical realism, and rival views actually implicated by the paper.

### 3.2 Non-physics law or regularity

Name any established process outside fundamental physics that follows the paper's structure. These may be:

- empirical regularities;
- scaling laws or power laws;
- learning or experience curves;
- production functions;
- optimization principles;
- control or decision procedures;
- economic, biological, computational, or organizational laws;
- heuristics, when no stronger status is justified.

Example: Wright's law / the experience curve says unit cost commonly falls by a roughly constant percentage whenever cumulative production doubles. Do not call a regularity a physical law or universal theorem.

| Candidate | Domain | Formal shape | Steps/order | Boundary conditions | What matches | What does not | Evidence status |
|---|---|---|---|---|---|---|---|

## 4. Physics-process audit

Identify real physical processes with the same candidate structure.

| Physics process | State space | Operator/dynamics | Inputs | Outputs | Direction | Stages | Boundary conditions | Conservation/loss | Source |
|---|---|---|---|---|---|---|---|---|---|

Search only relevant families: preparation, transformation, measurement, relaxation, diffusion, phase transition, symmetry breaking/restoration, error correction, feedback/control, decoherence, dissipation, information transfer, projection, composition, invariance, and irreversible channels.

Do not treat an interpretation of quantum mechanics as an uncontested physical receipt.

## 5. Comparison factor: what exactly is shared?

For each cross-domain pair, name the comparison factor. It may be an invariant, relation, order, topology, causal graph, operator algebra, conservation rule, boundary behavior, transition sequence, or information-flow pattern.

| Map ID | Domain A / object | Domain B / object | Comparison factor | Preserved structure | Lost structure | Same direction? | Same order? | Same arity/stage count? | Reverse prediction? |
|---|---|---|---|---|---|---|---|---|---|

“Turtles and boats are alike” is incomplete. State the property: both may have a protective outer shell, but one is a living organism and the other is an artifact. The factor and the loss are both mandatory.

## 6. Bridge-grade and isomorphism obligations

Use the weakest grade the evidence supports:

1. `METAPHORICAL` — evocative language only.
2. `STRUCTURAL_ANALOGY` — selected relations resemble each other.
3. `HOMOMORPHISM_CANDIDATE` — a proposed map preserves named operations in one direction.
4. `EMBEDDING_CANDIDATE` — one structure is proposed to occur faithfully inside another.
5. `STRUCTURAL_ISOMORPHISM_CANDIDATE` — a bijective, structure-preserving map and inverse are specified but not fully verified.
6. `STRUCTURAL_ISOMORPHISM_VERIFIED` — objects, map, inverse, operations, composition, identities, boundary behavior, and countermodels have been checked in the declared scope.
7. `IDENTITY` — literally the same object, not merely equivalent descriptions; use exceptionally.

### Required isomorphism test

- Define both domains, objects, types, units, and admissible states.
- Specify the forward map `f` and inverse `f⁻¹`.
- Test injectivity and surjectivity.
- For every named operation, test `f(op_A(x,...)) = op_B(f(x),...)`.
- Preserve identity, composition, ordering, directionality, stage count/arity, and boundary behavior.
- Record what is lost. If anything structurally required is lost, downgrade.
- Supply a reverse-use test: does a result in B constrain or predict A?
- Supply the strongest counterexample and kill condition.
- Cite formal/model/source receipts. A verbal one-to-one list is not yet an isomorphism.

## 7. Adjacent-process search

Ask: is there a process tangent to the paper that becomes a better physics or formal mapping than the one the author named?

| Candidate process | Why adjacent | Exact step correspondence | Improvement over current map | New failure risk | Verdict |
|---|---|---|---|---|---|

Prefer a six-step process for a six-step argument or a twelve-step process for a twelve-step argument only when order, direction, transition rules, and boundaries also match. Equal step count alone proves nothing.

## 8. Operator and boundary-condition ledger

| ID | Exact expression/process | Domain/codomain | Operator type | Inputs/outputs | Units | Identity/fixed points | Invertible? | Commutative? | Linear? | Boundary/initial conditions | Limiting cases | Failure mode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

Separate:

- consciousness: awareness of the option field;
- conscience: normative evaluation;
- will: selection;
- agency: conversion of selection into an operation;
- action: state transition;
- history: append-only record.

Call the choice-to-action transition the `agency seam` or `volitional seam` unless the paper supplies a better defined term.

## 9. Master Equation crosswalk

Provide a short analysis unless the paper centrally depends on the Master Equation.

| Variable/term | Activated? | Paper object | Direction/sign | Evidence | Mapping grade | Drift warning |
|---|---|---|---|---|---|---|

State the exact governing Master Equation version and hash. Do not mix historical variable meanings. “Appears relevant” is not derivation.

## 10. Ten Laws crosswalk

| Law | Relevance | Exact paper claim/process | Operator or invariant | Evidence | Bridge grade | Contradiction/drift |
|---|---|---|---|---|---|---|

Include only laws the paper bears on. A blank mapping is better than a decorative one.

## 11. Axiom crosswalk

Check the approved core axiom set (initial target: first twenty registered axioms).

| Axiom ID/version | Used as premise, derived result, analogy, or conflict? | Exact dependency | Receipt/hash | Status | Consequence if axiom changes |
|---|---|---|---|---|---|

Do not silently turn a local assumption into a root axiom. Do not call Lean compilation proof of the bridge.

## 12. Claims, proofs, and evidence

| Claim ID | Exact claim | Role | Premises | Inference | Evidence/source | Proof/test | Result | Truth status | Kill condition | Open objection |
|---|---|---|---|---|---|---|---|---|---|---|

Roles use the closed list: `claim`, `evidence`, `bridge`, `objection`, `proof`, `open_question`.

Maintain separate receipts for source verification, syntax/import, compilation, model/simulation, Lean kernel, public HTTP, and end-to-end behavior.

## 13. Lean 4 and formalization targets

| Target ID | Formal statement | Types/definitions required | Assumptions | Expected theorem | Countermodel first | Lean status | `#print axioms` | What remains unverified |
|---|---|---|---|---|---|---|---|---|

Lean checks the mathematical skeleton under assumptions. It never verifies that a mathematical structure is morally or theologically identical.

## 14. Rivals, dichotomies, and decision points

| Question | Side A | Side B | False dichotomy? | Shared premise | Deciding evidence | Current verdict |
|---|---|---|---|---|---|---|

Include the strongest rival account. Identify whether the paper presents a real dichotomy, a continuum, multiple alternatives, or a category mistake.

## 15. No-overreach and survival audit

| Original statement | Strongest supported statement | What broke | What survived | Blast radius | Required next test |
|---|---|---|---|---|---|

Blast radius: `INERT`, `LOCAL`, or `STRUCTURAL`.

## 16. Reader and Math Translation Companion

Append the machine-extractable reader companion defined in `API/_system/config/MATH_TRANSLATION_LAYER_OUTPUT_CONTRACT.md`. It includes the central analogy, common-sense account, MTL entries, Theophysics lens, limits, and eighth-grade definitions. Python stores it separately from publication prose.

## 17. Output and sidecar

Primary deliverables:

- human-readable Markdown/HTML analysis;
- strict JSON following this section order;
- spreadsheet tables for mappings, claims, definitions, operators, laws, and axioms;
- call and source receipts;
- sidecar history rather than mutable metadata stuffed into the note.

End every run with:

- what was verified;
- what was not verified;
- missing references;
- conflicts with governing registries;
- proposed next calls;
- human rulings required.

---

## DeepSeek lossless reference capsule

DeepSeek should receive a compact stable core on every relevant call, with deeper material fetched only when needed.

### Tier A — always present, short

- crew/Covenant and epistemic boundaries;
- identity and ten-field registry contract;
- current Master Equation ID, exact expression, variable definitions, status, and hash;
- Ten Laws IDs, one-line definitions, current statuses, and hashes;
- first twenty axiom IDs, exact statements, dependencies, statuses, and hashes;
- bridge-grade definitions and isomorphism obligations;
- reader-companion contract.

### Tier B — indexed retrieval map

For each Tier A entry: canonical path, UUID/registry ID, version, SHA-256, aliases, superseded IDs, and related papers. No prose duplication.

### Tier C — on-demand packets

Full papers, proofs, Lean sources, receipts, primary-source extracts, objections, historical versions, and countermodels loaded only when the task requires them.

### Lossless rules

- Condense by references and exact identifiers, not by deleting qualifications.
- Preserve assumptions, statuses, countermodels, failures, and supersession history.
- Never silently merge conflicting definitions.
- If Tier A is insufficient, request the exact Tier C packet instead of guessing.
- Record the capsule version and hashes in every run receipt.

---

## Relationship to the generic ten calls

The older generic calls remain useful for broad coverage. This template governs the Theophysics-specific synthesis above them:

1. synopsis and ordinary spine;
2. definitions;
3. philosophical/procedural lineage;
4. claims and argument forms;
5. proofs and evidence;
6. physics/operators/boundaries;
7. cross-domain maps and strict bridge grading;
8. Master Equation, Ten Laws, and axioms;
9. Lean/formal targets and adversarial audit;
10. reader companion, no-overreach audit, and handoff.

No section may claim external verification merely because an API supplied an answer.
