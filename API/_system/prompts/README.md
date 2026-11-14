# THEOPHYSICS CLASSIFICATION PROMPTS — Master Index
# Location: D:\GitHub\pipeline-workflows\API\_system\prompts\
# Date: Nov 5, 2026
# For: Codex / plugin build

These 13 prompt files define the complete classification system for
the Theophysics Semantic AI plugin and the pipeline-workflows API.

Each file is one classification lens. Each lens runs independently
as its own API call with its own output file.

## The Lenses

| # | File | ID | Runs | Purpose |
|---|------|----|------|---------|
| 00 | 00_INTAKE.md | intake | Once per note | UUID, register, percentage breakdown across 31-folder canonical taxonomy, domain tags, primary law/axiom |
| 01 | 01_CLAIM_ATOM.md | atom | On demand | Narrowest independently gradable assertions |
| 02 | 02_EVIDENCE.md | evidence | On demand | Empirical data, measurements, observations |
| 03 | 03_PROOF.md | proof | On demand | Formal derivations, Lean receipts, math steps |
| 04 | 04_ARGUMENT.md | argument | On demand | Premise-conclusion chains, rhetorical moves |
| 05 | 05_STORY.md | story | On demand | Narrative, testimony, declaration-register prose |
| 06 | 06_ISOMORPHISM.md | isomorphism | On demand | Cross-domain structural mappings |
| 07 | 07_SCRIPTURE.md | scripture | On demand | Load-bearing biblical references |
| 08 | 08_WITNESS.md | witness | On demand | Historical thinkers as independent convergence |
| 09 | 09_OBJECTION.md | objection | On demand | Kill conditions, counterarguments, honest blanks |
| 10 | 10_SPIRITUAL_TERM.md | spiritual_term | On demand | Derived terms with parent equations |
| 11 | 11_CANON_STATUS.md | canon_status | On demand | Admission status (candidate/admitted/open/retired) |
| 12 | 12_OPEN_QUESTION.md | open_question | On demand | Gaps, tensions, future work |
| 13 | 13_PHYSICS_PROCESS.md | physics_process | On demand | Specific physical mechanism match (Landauer, Noether, BEC, etc.) |
| 14 | 14_EXTERNAL_LAW.md | external_law | On demand | Match to known laws in business, biology, psychology, game theory, etc. |
| 99 | 99_EVALUATOR.md | eval | After any pass | Second AI checks first AI's output — field-by-field accuracy, tag audit, percentage audit, question audit |

## How They Work Together

1. INTAKE runs first and once — UUID, series code, core questions, tag words, percentage breakdown, confidence self-report
2. Any combination of 01-14 can run on demand, in any order
3. EVALUATOR (99) runs after any pass completes — checks the first AI's work
4. The first AI KNOWS it will be evaluated — this is stated in every prompt
5. Each lens writes its output to a separate file keyed by the document's UUID
6. Original document is never modified after the intake stamp
7. All output files link back to the original by UUID

## Topic Axis (replaces Work/Personal/Finance)

| Topic | Description |
|-------|-------------|
| Master Equation | χ and its ten variables |
| Ten Laws | Laws 1-10, symmetry pairs |
| Axiom Chain | The 188-axiom sequence |
| Coherence | Coherence/decoherence dynamics |
| Fruits | Fruits of the Spirit, nine-vector |
| Grace | Grace, redemption, atonement |
| Consciousness | Observer, Φ, measurement |
| Boundary Conditions | BC1-BC8 |
| Trinity | Three-observer structure |
| Creation | Cosmology, origins |
| Moral Conservation | Law 9, Noether, directional |
| Cross-Domain | Bridge mappings, isomorphisms |

## For the Obsidian Plugin (Semantic AI)

These prompts can be imported as a preset taxonomy via the plugin's
Import JSON feature. Each prompt becomes a Category with its ID as
the category id. The Topic axis replaces the default topics.

## For the Pipeline API

Each prompt maps to a station folder (or a new one). The BACKSIDE/
folder in each station holds the prompt. The INBOX/OUTBOX pattern
stays the same. The 00_INTAKE pass should run automatically on any
new file entering any station.
