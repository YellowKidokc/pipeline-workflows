# Per-Paper Knowledge Map Template v1

**Status:** PROPOSED — review before mandatory use  
**Purpose:** A blank, ordered build contract that turns one paper into an inspectable derivation map instead of a pile of tables.  
**Governing example:** Master Equation Complete Derivation Chain v4.0. Reuse its architecture and honesty rules, not its claims as automatic facts.

## Map at a glance

```text
[0 Identity + source]
          |
          v
[1 Reader door] --> [2 Question + narrow thesis]
                          |
                          v
[3 Definitions] --> [4 Primitive basis / premises]
                          |
                          v
[5 State spaces + objects] --> [6 Operators + procedures]
                                      |
                                      v
                              [7 Derivation chain]
                               /       |       \
                              v        v        v
                    [8 Boundaries] [9 Bridges] [10 Receipts]
                              \        |        /
                               v       v       v
                         [11 Rivals + kill tests]
                                      |
                                      v
                [12 Master Equation / Laws / Axioms crosswalk]
                                      |
                                      v
                      [13 Reader companion + definitions]
                                      |
                                      v
                         [14 Red ledger + handoff]
```

Fill in this order. A failed dependency sends the run backward; it must never be skipped silently.

## 0 — Identity and provenance gate

```yaml
paper_identity:
  parent_public_id: ""          # registry-issued SERIES.POSITION.SLUG
  parent_root_uuid: ""          # permanent root supplied by registry
  source_path: ""
  source_sha256: ""
  source_version: ""
  exact_scope_read: ""
  not_read: []
analysis_identity:
  artifact_id: ""               # PARENT::api.<station>.<run>
  artifact_uuid: ""             # registry/identity service supplies it
  schema_version: "paper-knowledge-map/1.0"
  prompt_hash: ""
  model: ""
  run_id: ""
```

Stop with `MISSING_REQUIRES_REGISTRY` if identity is absent. Never invent a UUID or turn a display label into identity.

## 1 — Reader door

Open with one concrete situation a child could picture. State the point in one sentence, then walk one continuous analogy through the major steps. Record exactly where it stops matching. This is the entry door, not evidence.

## 2 — Governing question and narrow thesis

State the exact question, the narrowest defensible thesis, the stronger claim not yet earned, and the claim's jurisdiction: mathematical, physical, empirical, philosophical, historical, theological, or mixed.

## 3 — Definition gate

Every technical term and every word above an eighth-grade reading level becomes a `definition` node. Record the project definition, outside definition/source, analogy, domain, and any meaning shift. Equivocation is a failed edge, not a footnote.

## 4 — Primitive basis and premises

Separate primitives from definitions, imported results, observations, and theological starting claims. Each premise receives a source span and status. Dependence does not turn a premise into a theorem.

## 5 — Formal objects and state spaces

Name what is transformed: sets, histories, fields, vectors, ledgers, agents, graphs, propositions, or physical states. Give types, units, domains, codomains, invariants, and what lies outside the model.

## 6 — Operator and procedure inventory

This section is mandatory and Python-addressable. Every definitive operation gets an `operator` node:

```yaml
operator:
  node_id: "OP-01"
  name: ""
  formal_signature: ""          # domain -> codomain
  equation_or_rule: ""
  physical_procedure: ""
  inputs: []
  outputs: []
  preconditions: []
  boundary_conditions: []
  invariants: []
  conserved_or_lost: []
  directionality: ""
  reversible: null
  units_dimensions: ""
  source_span: ""
  claim_status: "OPEN"
```

Do not call a theme an operator. Without a map, transformation, rule, or procedure, classify it as a concept and expose the missing formalization.

## 7 — Derivation chain

Build a directed graph. Allowed node types are `primitive`, `definition`, `premise`, `observation`, `state_space`, `equation`, `operator`, `boundary_condition`, `lemma`, `theorem`, `bridge`, `identification`, `prediction`, `countermodel`, `receipt`, `open_problem`, and `teaching_layer`.

Every edge carries the Master Equation v4 three-surface discipline:

```yaml
edge:
  edge_id: "EDGE-001"
  from: "NODE-001"
  to: "NODE-002"
  relation: "DERIVES"           # DEFINES, IMPORTS, CONSTRAINS, TESTS, MAPS_TO, IDENTIFIES, CONTRADICTS
  formal_claim: ""
  bridge_claim: ""
  kill_condition: ""
  assumptions: []
  loss_or_non_equivalence: ""
  source_span: ""
  status: "OPEN"
```

No edge is publication-ready without its formal claim, bridge claim when cross-domain, and kill condition. `IDENTIFIES` must not be rewritten as `DERIVES`.

## 8 — Boundary and agency-seam map

For every boundary condition, state its supplier, admissible domain, edge behavior, and whether it is measured, chosen, imported, or proposed. Mark the agency seam when the model moves from alternatives to personal selection, completed action, and append-only history. Consciousness, conscience, will, agency, action, and history are distinct nodes unless the paper proves otherwise.

## 9 — Cross-domain atlas

Compare the paper to relevant philosophy, non-physics regularities, physical processes, theology, and ordinary experience. Grade each relation `STRUCTURAL_IDENTITY`, `STRUCTURAL_ISOMORPHISM`, `STRUCTURAL_ANALOGY`, `METAPHORICAL`, or `NOT_A_BRIDGE`.

An isomorphism requires typed objects, structure-preserving forward and inverse maps, matching composition/order, and declared loss. Matching stage counts is insufficient.

## 10 — Evidence and verification receipts

Attach exact spans, primary sources, calculations, simulations, Lean declarations, `#print axioms`, hashes, and countermodels to the nodes they test. Lean verifies encoded implications under assumptions; it does not verify physical instantiation, morality, history, or theology.

## 11 — Rivals, break tests, and no-overreach audit

Give the strongest rival explanation and evidence that would favor it. Try to break every load-bearing bridge. Use `SURVIVES_CURRENT_TEST`, `BROKEN`, `UNTESTED`, or `OUT_OF_JURISDICTION`.

## 12 — Framework crosswalk

Only after the paper stands alone, map it to the Master Equation equation family, Ten Laws, approved axioms, and registry fields. Each link is `direct_dependency`, `structural_relation`, `interpretive_relation`, or `none`. Missing reference context remains `NOT_EVALUATED`.

## 13 — Reader and Math Translation Companion

Produce the separately extractable companion with the same parent identity. Translate equations operator-for-operator, define hard terms, preserve the central analogy, give common-sense and labeled Theophysics readings, and state limits.

## 14 — Red ledger and handoff

End with visible unresolved items. Each gap records owner, dependency, closure test, publication impact, and next station. Red remains red until evidence changes the status; a claim that changes layers must be renamed.

## Machine status and visual grammar

Color is presentation; Python reads the label:

- `VERIFIED` — green — scoped receipt attached.
- `DEFINED` — blue — encoded, not thereby verified in reality.
- `MAPPED` — gold — controlled bridge with limits and kill condition.
- `PROPOSED` — amber — candidate awaiting test.
- `OPEN` or `BROKEN` — red — missing, failed, or unformulated.
- `TEACHING_LAYER` — purple — analogy or simplified explanation.

Render connected cards or a dependency spine. Tables may support detail but may not replace the map.

## Completion gate

A run is complete only with exact provenance, a connected dependency graph, typed operators and boundaries, three-surface edges, receipts tied to claims, a red ledger, and the extractable reader companion. Empty sections require an explicit reason.
