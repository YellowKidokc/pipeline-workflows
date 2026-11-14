# Review of DeepSeek Foundational Paper Call Template v1

Candid review, not canon approval. I'll answer the seven questions in order, then close with continuity notes.

---

## 1. Is the reasoning order usable, and what should change before a bounded test?

**Usable, yes — with three structural problems that will bite on the first real run.**

**Problem A — Pass D (Master Equation) sits before Pass E (Axioms), but the ME is downstream of the axioms.** If the ME is derived from or constrained by the Axiom Chain, then reading a paper "through the ME" before checking which axioms it actually touches invites the model to import ME vocabulary as if it were primitive. The current order risks exactly the failure the template warns against in the preamble ("Do not begin by forcing the paper into the Master Equation") — but the pass order does force it, just one step later. **Fix:** swap D and E, or merge them into a single "framework crosswalk" pass that requires the axiom dependency chain to be drawn *before* the ME coordinate vector is assigned. The vector should be a *consequence* of the axiom reading, not a parallel reading.

**Problem B — Pass F (bridge grading) precedes Pass H (break attempt).** Grading before adversarial testing means the grade is set by the model's first charitable reading, and Pass H then becomes a defense of the grade rather than a test of it. **Fix:** move the *grade assignment* to after Pass H. Pass F should produce *candidate* bridges with proposed grades; Pass H should attempt to break each; the final grade in the output is assigned post-H. This is a small reordering with large epistemic effect.

**Problem C — Pass G (Lean) is placed after bridge grading but before the break attempt, and its scope is unclear.** Lean receipts are the most falsifiable input in the whole call. They should be consulted *as part of* the break attempt (Pass H), not as a separate confirmatory pass. As written, Pass G reads like "here is what Lean says," which invites the model to treat Lean output as support rather than as a constraint. **Fix:** fold G into H, or explicitly label G as "constraint extraction, not confirmation."

**Smaller items:**
- Pass A step 5 ("strongest rival interpretation before using Theophysics vocabulary") is good but under-specified — require the rival to be named and given a one-paragraph steelman before any framework term appears.
- Pass C's distinction list (awareness → conscience → will → agency → action → history) is a *candidate* taxonomy, correctly labeled. But the template should require the model to state, per paper, whether the paper actually distinguishes these or collapses them — otherwise the taxonomy becomes a Procrustean bed.
- The "one picture" diagram is fine as orientation but should not be read as a strict pipeline; the passes are iterative in practice.

**Before a bounded test, minimum changes:** swap D/E, move grade assignment after H, fold G into H, and add the "state whether the paper distinguishes the Pass C categories" requirement.

---

## 2. Does the non-answer and mistake-correction contract give genuine epistemic freedom? What wording is missing?

**Mostly yes — this is the strongest part of the template.** The enumerated non-answer reasons, the "not found ≠ does not exist" distinction, the null-with-reason permission, and the explicit statement that a non-answer is not a failed run are all correct and unusually well done. The mistake-correction protocol (identify → state → explain what changed → narrow scope → `supersedes` without deletion) matches the Covenant's append-only record rule.

**What is missing:**

1. **No explicit permission to disagree with the *template itself*.** The contract lets DeepSeek disagree with premises, mappings, grades, and conclusions — but not with the reasoning order, the pass structure, or the output schema. On a first bounded test, the most valuable output may be "this pass is not doing work; here is why." Add: *"You may recommend changes to this template's reasoning order, pass structure, or output schema. Such recommendations are advisory and go to David; they do not alter the current run's obligations."*

2. **No explicit permission to say the paper is not worth analyzing in this frame.** The contract allows `NO WARRANTED MAPPING` per bridge, but not "this paper does not materially activate the framework and a full ME/axiom/Lean pass would be decorative." Add a top-level verdict option: `FRAMEWORK_NOT_ACTIVATED` with a one-paragraph justification. Otherwise the template's 17-section output creates pressure to fill sections that have nothing to hold.

3. **No permission to flag template-induced bias.** If the model notices that the pass order is steering it toward a conclusion, it should be able to say so *in the run*, not just in continuity notes. Add: *"If you notice that the template's structure is pushing you toward a conclusion you would not otherwise reach, say so explicitly in section 16."*

4. **The mistake-correction protocol lacks a "who decides it was a mistake" clause.** The model can self-correct, but there is no path for David or the crew to flag a prior claim as mistaken and have the model respond without defensiveness. Add: *"When David or the crew flags a prior claim as mistaken, treat it as a correction request, not an accusation. Apply the same five-step protocol."*

5. **`MODEL_LIMITATION` is listed but undefined.** What counts? Context truncation? Token budget? Refusal? Add a one-line gloss: *"Use `MODEL_LIMITATION` when the honest answer depends on information you cannot access or hold in this call, not when the answer is merely hard."*

6. **No explicit statement that the model may return a *shorter* answer than the schema implies.** The 17-section output order plus the "never obligated to fill a section" clause are in tension. Make it explicit: *"Sections may be one line stating `NOT APPLICABLE — reason` when the paper does not activate them. Brevity with reason is preferred to length without."*

---

## 3. Would the continuity notebook help future DeepSeek calls? Propose the smallest useful design and safeguards.

**Yes, it would help — but the current design is larger than the first bounded test needs, and it has a specific failure mode the template does not guard against.**

**The failure mode:** a continuity notebook written by the model, read by the model, and validated only for schema is a self-confirming loop. The model will tend to preserve notes that confirm its prior framing and drop notes that complicate it. The template's safeguards (append-only, `status: model_note`, not canon, David can mark rejected) are necessary but not sufficient — they govern *authority*, not *selection bias*.

**Smallest useful design for the first bounded test:**

- **One notebook, one file, append-only, JSONL.** No versioning beyond a monotonic `note_id` and a `notebook_sha256` computed over the full file at read time. The template's `notebook_version` field is redundant with the hash; drop it or make it a human-readable label only.
- **Cap at 5 notes per call, 50 notes total for the first test.** When the cap is hit, the model must either supersede an existing note or return `NONE`. This forces prioritization and prevents notebook bloat.
- **Every note must cite at least one `evidence_ref`** — a run_id, a paper registry_id, a Lean declaration name, or a source hash. Notes without an evidence ref are rejected by Python. This is the single most important safeguard: it makes the notebook a *pointer index*, not a *belief store*.
- **Every note must carry a `falsifier` field**: "what observation or argument would show this note is wrong." This is the anti-self-confirmation mechanism. A note that cannot name its own falsifier is not a continuity note; it's an opinion.
- **Read policy: the model receives the *full* notebook, not a filtered subset.** Filtering by relevance is where drift enters. If the notebook is capped at 50 notes, full read is cheap. If it grows, the cap forces curation by supersession, not by retrieval.
- **Write policy: Python appends, never edits.** David/crew can append `review_state` changes as new records referencing the original `note_id`; they never mutate the original line.
- **Drift guard: the notebook is read *after* the source paper and reference capsule, never before.** The model must form its reading of the paper on the paper's terms first, then consult the notebook. This is the same principle as Pass A ("understand before mapping") applied to continuity.
- **False-authority guard: every note is rendered to the model with an explicit prefix** — `[MODEL_NOTE — not evidence, not canon, not instruction]` — so it cannot be mistaken for a source or a directive. The template says this in prose; the runtime should enforce it in the rendered prompt.

**What to drop for the first test:** `scope`, `subject_ids`, `note_type`, `confidence`, and `supersedes` are all useful eventually but add schema surface without adding safety. Keep `note_id`, `author`, `created_utc`, `note`, `why_keep`, `evidence_refs`, `falsifier`, `review_state`. Add the rest after the first test shows what's actually needed.

**On the template's request that DeepSeek "recommend how this continuity system could help it reason better":** this is a reasonable ask, but it should be a *separate* small call after the first bounded test, not a section of every paper call. Asking the model to design its own memory system mid-analysis is a distraction and an invitation to self-flattery.

---

## 4. One call or staged calls with synthesis? Practical design under ~8k output tokens.

**Staged, with a hard synthesis call. One call will not fit.**

The 17-section output order plus the reader companion plus definitions plus continuity notes will not fit in 8k output tokens for any paper of substance. Attempting it in one call produces either truncation or compression that silently drops the adversarial passes (H) and the Lean crosswalk (G) — the two most valuable sections.

**Practical design — three calls plus synthesis:**

- **Call 1 — Understand (Passes A, B, C).** Input: source paper, identity, user questions. Output: sections 01–05 (ordinary meaning, analogy, argument spine, claims/evidence/objections, operator ledger). Target: ~2.5k output tokens. No framework vocabulary yet. This call is where the model earns the right to use ME terms in Call 2.
- **Call 2 — Framework crosswalk (Passes D, E, F-candidate, G-constraint).** Input: Call 1 output + reference capsule + relevant Tier C. Output: sections 06–09 (ME crosswalk, axiom dependency graph, candidate bridges with proposed grades, Lean constraint extraction). Target: ~3k output tokens. Grades here are *proposed*, not final.
- **Call 3 — Adversarial (Pass H) + verdict (Pass I).** Input: Calls 1–2 outputs + rival models + Lean receipts. Output: sections 10–14 (rivals, countermodels, kill conditions, survival audit, definitions, everyday explanation, academic explanation). Target: ~2k output tokens. Final bridge grades assigned here.
- **Call 4 — Synthesis and companion.** Input: Calls 1–3 outputs. Output: sections 15–17 (reader companion, missing packets, continuity notes) + the ten closing verdict headings. Target: ~1.5k output tokens. This call does *not* re-analyze; it assembles, checks consistency, and writes the companion.

**Total: ~9k output across four calls, each comfortably under 8k.** The synthesis call is where cross-call contradictions get caught — if Call 3's verdict contradicts Call 2's proposed grade, the synthesis call must flag it, not silently reconcile it.

**Why not two calls?** Because the adversarial pass needs to see the framework crosswalk *as a target to break*, not as a co-authored reading. Separating them by a call boundary makes the adversarial stance real rather than performative.

**Why not five or more?** Because each call boundary loses context and adds cost. Four is the minimum that preserves the understand → map → break → assemble structure.

**One caveat:** if the paper is short and does not materially activate the framework, collapse to two calls (Understand + Synthesis, with the synthesis explicitly returning `FRAMEWORK_NOT_ACTIVATED`). The launcher should decide call count from a cheap pre-read, not from paper length alone.

---

## 5. Which inputs should always be present, and which should be retrieved only when relevant?

**Always present (every call):**
- The Covenant, with version and SHA-256.
- The crew/mission context and the system instruction.
- Paper identity: registry_id, root_uuid, version, sha256, title, tested_scope.
- The source text (or the exact tested sections).
- The reference capsule *index* — capsule_id, version, sha256, and the *names* of what it contains — even if the contents are not all inlined.
- The bridge grade contract and the identity/ten-fields contract.
- The reader companion contract.
- The continuity notebook (full, capped, prefixed as model-note).
- The user questions for this run.
- The run receipt fields.

**Retrieved only when relevant:**
- Master Equation compact record — only if Pass D is reached (i.e., the paper materially activates the framework). For `FRAMEWORK_NOT_ACTIVATED` papers, omit.
- Ten Laws compact records — same condition.
- Axiom compact records — only the axioms identified in Pass E's dependency search, not the full chain. The template's review question 4 ("first twenty axioms or semantic dependency search") should resolve to **semantic dependency search**, with the full chain available as a fallback if the search returns nothing.
- Lean sources and receipts — only the declarations that address claims the paper actually makes. Never the full kernel.
- Primary sources — only when the paper cites a specific empirical or mathematical result that the analysis depends on.
- Rival models — only in Call 3, and only rivals that are *live* for this paper's specific claims, not a generic rival list.

**Never present:**
- Full duplicate copies of prior papers.
- The full Axiom Chain as a dump.
- The full Lean kernel.
- Any file path or filename as an authority signal.

**One addition the template is missing:** a **`capsule_completeness` field** in the manifest — a boolean or enum stating whether the capsule contains everything the template expects, or is partial. If partial, the model must know *what is missing* before it starts, so it can request the missing packet early rather than discovering the gap in Pass D. This is cheap and prevents a whole class of wasted runs.

---

## 6. Name anything you would refuse to infer from the Master Equation, Axiom Chain, or Lean receipts.

I would refuse to infer all of the following, and I would want the template to state each refusal explicitly rather than rely on the general "never upgrade evidence" clause:

**From the Master Equation:**
- That a physical quantity and a moral or theological quantity are the *same kind of thing* because they occupy the same slot in the equation. Slot occupancy is a structural claim, not an identity claim.
- That the ME's form constrains what physics *must* be. The ME is a proposed organizing structure; it does not generate physical law.
- That a paper's failure to activate an ME coordinate is evidence against the paper. Absence of activation is not disconfirmation.
- That `C` (coherence/Christ wrapper) is a multiplicative peer of the other terms unless the governing ruling says so. The template correctly flags this, but the refusal should be stated as a hard rule, not a caution.
- That the ME's numerical behavior (fixed points, idempotence, collapse) transfers to any domain without a constructed witness.

**From the Axiom Chain:**
- That an axiom's presence in the chain makes it true. The chain is a proposed dependency structure; axioms are premises, not theorems.
- That a paper's hidden premise *is* a registered axiom because it resembles one. Resemblance is `UNREGISTERED_PREMISE_CANDIDATE`, not identification.
- That rejecting a load-bearing axiom refutes the paper's empirical claims. It refutes the *framework-relative* reading, not the physics.
- That the chain's ordering is a derivation order. It may be a pedagogical or dependency order; the template should not assume.

**From Lean receipts:**
- That a compiled theorem verifies a physical, moral, or theological claim. Lean verifies the formal proposition under its assumptions; it says nothing about whether the assumptions hold in the world.
- That `LawIso` being satisfied for a pair proves the pair is isomorphic in any sense beyond the formal one. The template says this; I would make it a hard refusal, not a caution.
- That `#print axioms` output being clean means the theorem is assumption-free. It means the *Lean* axioms are enumerated; imported mathematical axioms (choice, excluded middle) may still be present and should be reported.
- That a negative control passing means the positive result is meaningful. Negative controls test the test; they do not validate the target.
- That a Lean declaration's *name* (e.g., `grace_idempotent`) tells you what it means theologically. The name is a label; the proposition is the content.
- That the absence of a Lean receipt for a claim is evidence against the claim. It may simply be unformalized.

**Cross-cutting refusal:**
- That agreement between the ME, the Axiom Chain, and a Lean receipt constitutes independent confirmation. They are three views of one research program, not three independent witnesses. Convergence within a framework is coherence, not correspondence.

I would want these as a numbered "Hard Refusals" section in the template, distinct from the softer "always distinguish" list, because the softer list is easy to satisfy rhetorically while still committing the inference.

---

## 7. Continuity notes worth preserving from this review

```
CONTINUITY NOTES:

DSN-20261103-0001
author: deepseek
status: model_note
note: "Template v1 places Pass D (Master Equation) before Pass E (Axioms), which risks importing ME vocabulary as primitive. Recommended swap: axioms before ME, or merge into one crosswalk pass with axiom dependency drawn first."
why_keep: "Structural ordering issue that will recur in every paper call until resolved; affects whether ME readings are derived or imposed."
evidence_refs: ["review of DeepSeek Foundational Paper Call Template v1, 2026-11-03"]
falsifier: "Show that the ME is genuinely upstream of the Axiom Chain in the governing framework, in which case D-before-E is correct."
confidence: medium
review_state: unreviewed

DSN-20261103-0002
author: deepseek
status: model_note
note: "Bridge grades should be assigned after the adversarial pass (H), not before. Pass F should produce candidate grades only; final grades belong in the verdict. Otherwise Pass H defends the grade rather than testing it."
why_keep: "Affects every bridge grade in every run; small reorder with large epistemic effect."
evidence_refs: ["review of DeepSeek Foundational Paper Call Template v1, 2026-11-03"]
falsifier: "Show empirically that pre-assigned grades survive adversarial testing at the same rate as post-assigned grades, making the reorder unnecessary."
confidence: high
review_state: unreviewed

DSN-20261103-0003
author: deepseek
status: model_note
note: "Continuity notebook needs a mandatory `falsifier` field per note and a mandatory `evidence_refs` entry. Without these, the notebook becomes a self-confirming belief store rather than a pointer index. Cap at 5 notes/call, 50 total for first test; read full notebook after source, never before."
why_keep: "Anti-self-confirmation safeguard; cheap to enforce in Python, expensive to retrofit after drift sets in."
evidence_refs: ["review of DeepSeek Foundational Paper Call Template v1, 2026-11-03"]
falsifier: "Demonstrate that a notebook without falsifier fields produces no measurable self-confirmation bias across 10+ runs."
confidence: high
review_state: unreviewed

DSN-20261103-0004
author: deepseek
status: model_note
note: "One-call design will not fit 8k output tokens for substantive papers; staged 4-call design (Understand / Framework crosswalk / Adversarial / Synthesis) fits at ~9k total with each call under 8k. Collapse to 2 calls for FRAMEWORK_NOT_ACTIVATED papers."
why_keep: "Practical constraint that determines whether the template is runnable at all; affects every run."
evidence_refs: ["review of DeepSeek Foundational Paper Call Template v1, 2026-11-03"]
falsifier: "Show a real paper where the full 17-section output plus companion fits in 8k output tokens without dropping Pass H or Pass G."
confidence: high
review_state: unreviewed

DSN-20261103-0005
author: deepseek
status: model_note
note: "Template needs an explicit 'Hard Refusals' section distinct from 'always distinguish': specific inferences that must not be drawn from ME, Axiom Chain, or Lean receipts (slot occupancy ≠ identity; axiom presence ≠ truth; Lean compilation ≠ physical verification; framework convergence ≠ independent confirmation). The softer 'distinguish' list is satisfiable rhetorically while still committing the inference."
why_keep: "The failure mode this template is designed to prevent is exactly the one the soft list permits; a hard list is the only reliable guard."
evidence_refs: ["review of DeepSeek Foundational Paper Call Template v1, 2026-11-03"]
falsifier: "Show that the existing 'always distinguish' list, without a hard-refusal section, prevents these inferences in practice across multiple runs."
confidence: high
review_state: unreviewed
```

---

**One closing note on the review itself:** I have not seen the actual `PAPER_FOUNDATIONAL_ANALYSIS_v1.md`, the reference capsule contents, the Master Equation governing version, or any Lean receipts. Several of my recommendations (especially the D/E swap and the "semantic dependency search" answer to review question 4) depend on assumptions about how the ME and Axiom Chain relate that I cannot verify from the template alone. If the ME is genuinely upstream of the axioms, my D/E recommendation is wrong and should be discarded. Flagging this rather than burying it.

<!-- THEOPHYSICS_MTL_BEGIN v1 -->
{"schema":"theophysics.reader_companion/1.0","identity":{"parent_public_id":"","parent_root_uuid":"","artifact_id":"","artifact_uuid":"","identity_status":"MISSING_REQUIRES_REGISTRY"},"math_translation":{"entries":[]},"reader_bridge":{"common_sense":"This review checks whether a proposed instruction sheet for an AI helper is well-built before anyone uses it. It asks: is the order of steps sensible, can the AI honestly say 'I don't know,' does a memory notebook help or hurt, should the work be split into several calls, what inputs are always needed, what should never be claimed from formal proofs, and what lessons are worth keeping.","central_analogy":{"title":"The Recipe Card Review","one_sentence_setup":"A family is about to hand a new recipe card to a cook they trust, and they want a friend to read it first and say whether it will actually work in their kitchen.","steps":[{"step":1,"ordinary_action":"The friend reads the card top to bottom and notices the steps are in a strange order — the sauce is made before the ingredients are gathered.","paper_step":"Question 1: the reasoning order (Pass D before Pass E) puts the Master Equation reading before the axiom check, which risks importing vocabulary as if it were primitive.","carry_forward":"Order matters; a step out of place changes what the cook assumes."},{"step":2,"ordinary_action":"The friend checks whether the card lets the cook say 'I don't have that ingredient' without being scolded.","paper_step":"Question 2: the non-answer and mistake-correction contract gives real permission to halt, but is missing permission to disagree with the card itself and to flag when the card is steering the cook.","carry_forward":"Permission to stop is not the same as permission to question the recipe."},{"step":3,"ordinary_action":"The friend looks at the little notebook where the cook writes notes to their future self, and asks whether it will help or just repeat the cook's own mistakes.","paper_step":"Question 3: the continuity notebook helps but needs a falsifier field and evidence refs to avoid becoming a self-confirming belief store.","carry_forward":"A memory that cannot be wrong is not a memory; it is a habit."},{"step":4,"ordinary_action":"The friend measures the card against the size of the kitchen and says one batch will not fit in the oven — it needs to be baked in stages.","paper_step":"Question 4: one call will not fit 8k output tokens; a four-call staged design (Understand / Crosswalk / Adversarial / Synthesis) fits.","carry_forward":"Split the work at natural boundaries, not at arbitrary token counts."},{"step":5,"ordinary_action":"The friend sorts the pantry into 'always on the counter' and 'fetch when the recipe calls for it.'","paper_step":"Question 5: always-present inputs (Covenant, identity, source, contracts, notebook, questions) versus retrieved-on-demand inputs (ME records, axiom subsets, Lean receipts, rivals).","carry_forward":"Do not dump the whole pantry on the counter; do not hide the salt."},{"step":6,"ordinary_action":"The friend writes a short list of things the card must never claim — like 'a taste test proves the dish is nutritious.'","paper_step":"Question 6: hard refusals — slot occupancy is not identity, axiom presence is not truth, Lean compilation is not physical verification, framework convergence is not independent confirmation.","carry_forward":"Some claims are not just unsupported; they are category errors."},{"step":7,"ordinary_action":"The friend leaves five sticky notes on the fridge for the next person who reads the card.","paper_step":"Question 7: five continuity notes capturing the ordering issue, the grade-timing issue, the notebook safeguards, the staged-call design, and the need for a hard-refusals section.","carry_forward":"The next reader starts smarter than this one did."}],"where_it_breaks":"The recipe analogy treats the card as fixed and the cook as interchangeable; in the real system the card is under revision, the cook is an AI whose behavior depends on prompt wording, and the 'ingredients' (Master Equation, Axiom Chain, Lean receipts) are themselves contested research artifacts rather than settled pantry items. The analogy also cannot represent the append-only record requirement, which has no kitchen equivalent."},"theophysics_lens":"Interpretation, not proof: this review is a governance-layer artifact. It does not test Theophysics claims; it tests whether the proposed instrument for testing them is calibrated. Within the framework's own terms, the review serves the Covenant's sixth point — defending the work by testing it, including testing the tools used to test it.","limits":"This review did not see the actual PAPER_FOUNDATIONAL_ANALYSIS_v1.md, the reference capsule contents, the governing Master Equation version, or any Lean receipts. Recommendations about pass ordering (especially the D/E swap) depend on assumptions about how the ME and Axiom Chain relate that could not be verified. The review is advisory and is not canon approval."},"definitions":[{"term":"Master Equation (ME)","plain_definition":"A proposed central equation in the Theophysics framework that is meant to organize physical, informational, moral, and theological structures into one formal structure.","category":"framework","simple_analogy":"A master blueprint that tries to show how every room in a large house connects.","theophysics_lens":"The organizing formal structure of the framework; its governing version and hash must be supplied per run.","source_tier":"PROJECT_CANON","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Master Equation]]","first_appearance":"Section 1, system instruction and Pass D"},{"term":"Axiom Chain","plain_definition":"An ordered list of starting assumptions (axioms) that the framework treats as premises rather than as proven theorems.","category":"framework","simple_analogy":"The foundation stones a house is built on — they are not proven by the house, they hold it up.","theophysics_lens":"A proposed dependency structure; axioms are premises, not theorems, and their presence in the chain does not make them true.","source_tier":"PROJECT_CANON","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Axiom Chain]]","first_appearance":"Section 1 and Pass E"},{"term":"Lean","plain_definition":"A programming language and proof assistant used to write mathematical proofs that a computer can check step by step.","category":"math","simple_analogy":"A very strict math teacher who checks every line of your work and will not accept 'trust me.'","theophysics_lens":"Used to formalize framework claims; a compiled Lean theorem verifies the formal proposition under its assumptions, not any physical or theological claim.","source_tier":"GENERAL_KNOWLEDGE","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Lean]]","first_appearance":"Section 1 and Pass G"},{"term":"Lean receipt","plain_definition":"A record showing that a particular Lean proof was compiled, with its toolchain, assumptions, and build result.","category":"math","simple_analogy":"A cash-register receipt proving a transaction happened — it shows what was bought, not whether the buyer needed it.","theophysics_lens":"A receipt is evidence that a formal proof compiled; it is not evidence that the proof's assumptions hold in the world.","source_tier":"GENERAL_KNOWLEDGE","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Lean Receipt]]","first_appearance":"Pass G"},{"term":"LawIso","plain_definition":"A formal structure in the Lean kernel that requires maps, inverses, and preserved behavior before a pair of laws can be called isomorphic.","category":"framework","simple_analogy":"A checklist that says you cannot call two things 'the same shape' until you have shown how to fold one into the other and back again without losing anything.","theophysics_lens":"A burden-of-proof structure; satisfying LawIso for a pair does not by itself prove the pair is isomorphic in any sense beyond the formal one.","source_tier":"PROJECT_CANON","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - LawIso]]","first_appearance":"Pass G"},{"term":"Bridge grade","plain_definition":"A label describing how strong the connection is between two domains, ranging from a loose metaphor to a verified structural identity.","category":"framework","simple_analogy":"A ladder of claims from 'these two things rhyme' up to 'these two things are the same thing.'","theophysics_lens":"The framework's scale for grading cross-domain comparisons; the weakest warranted grade should always be chosen.","source_tier":"PROJECT_CANON","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Bridge Grade]]","first_appearance":"Pass F"},{"term":"Isomorphism","plain_definition":"A one-to-one correspondence between two structures that preserves all their operations and relationships, with a valid inverse.","category":"math","simple_analogy":"Two board games that look different but every move in one has exactly one matching move in the other, and you can always translate back.","theophysics_lens":"The strongest bridge grade short of identity; requires constructed maps, inverses, and preserved behavior, not just labeled correspondences.","source_tier":"GENERAL_KNOWLEDGE","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Isomorphism]]","first_appearance":"Pass F"},{"term":"Homomorphism","plain_definition":"A structure-preserving map from one algebraic structure to another that does not need to be one-to-one or have an inverse.","category":"math","simple_analogy":"A translation that keeps the meaning of sentences but may merge two different words into one.","theophysics_lens":"A weaker bridge grade than isomorphism; preserves operations but may lose distinctions.","source_tier":"GENERAL_KNOWLEDGE","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Homomorphism]]","first_appearance":"Pass F"},{"term":"Idempotent","plain_definition":"An operation that gives the same result whether you apply it once or many times.","category":"math","simple_analogy":"A light switch that is already on — flipping it again does not change anything.","theophysics_lens":"Used in the kernel to describe grace as a defined idempotent operation; the formal property does not by itself establish a theological claim.","source_tier":"GENERAL_KNOWLEDGE","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Idempotent]]","first_appearance":"Pass G"},{"term":"Noninvertible","plain_definition":"An operation that cannot be undone — once applied, the original state cannot be recovered from the result.","category":"math","simple_analogy":"Burning a letter: you can read the ashes, but you cannot get the letter back.","theophysics_lens":"Used alongside idempotence to describe grace in the kernel; the formal property is a model choice, not a proof of the theological claim.","source_tier":"GENERAL_KNOWLEDGE","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Noninvertible]]","first_appearance":"Pass G"},{"term":"#print axioms","plain_definition":"A Lean command that lists which axioms a given theorem depends on.","category":"math","simple_analogy":"A receipt that shows which ingredients went into a dish, so you can check for allergens.","theophysics_lens":"Used to audit whether a Lean theorem silently depends on imported axioms; a clean output does not mean the theorem is assumption-free.","source_tier":"GENERAL_KNOWLEDGE","source_title":"","source_url":"","source_quote":"","source_status":"UNVERIFIED_PLAIN_DEFINITION","obsidian_target":"[[Definition - Print Axioms]]","first_appearance":"Pass G"},{"term":"Negative control","plain_definition":"A test designed to produce a known negative result, used to check that the test itself is working.","category":"