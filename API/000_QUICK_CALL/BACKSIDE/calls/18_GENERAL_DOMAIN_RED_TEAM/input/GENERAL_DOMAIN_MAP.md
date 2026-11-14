# A General-Domain Operator Map

**Scope note.** This document defines structural vocabulary *inside* each domain before any cross-domain mapping is attempted. It does not analyze any Theophysics Axiom Node, does not assume a theological conclusion, and does not treat mathematical notation as physical instantiation. Where I propose a formalization that is not standard, I mark it **[PROPOSAL]**. No citations are fabricated; where I say "standard" I mean "standard in the relevant textbook or field-consensus sense," and where consensus is absent I say so.

---

## 1. Master Table (concise)

| Domain | State | State space | Operator / transformation | Dynamics | Boundary conditions (I/T/S/C/A) | Constraints | Inputs | Outputs / observables | Invariants | Stability / attractors | Composition | Reversibility | Measurement | Failure / category errors |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Physics** | Full physical configuration (positions, momenta, fields) at a time | Phase space / Hilbert space / field configuration space | Time-evolution map (Hamiltonian flow, unitary U(t), channel) | Deterministic or stochastic ODE/PDE/Schrödinger; open-system master eq. | I: initial data; T: terminal/asymptotic; S: spatial BCs; C: environmental coupling; A: admissible states (e.g., finite energy) | Conservation laws, equations of motion, positivity, unitarity (closed) | External fields, boundary drives, noise | Trajectories, spectra, cross-sections, expectation values | Energy, momentum, charge, unitarity (closed), CPT | Equilibria, limit cycles, attractors, thermal states | Composition of flows / channels (semigroup) | Reversible if unitary/closed; irreversible if dissipative/open | Instruments, scattering, interferometry, calorimetry | Confusing model with system; treating BC as operator; treating measurement as unitary |
| **Mathematics** | An element of a specified set (with structure) | The structured set (group, manifold, vector space, category) | Function/map between structured sets; functor; operator on a space | Iteration, flow, or family of maps indexed by a parameter | I: domain restriction; T: codomain/target; S: none intrinsic (spatial only if geometric); C: ambient structure; A: well-definedness (type-correctness) | Type constraints, axioms, well-definedness, continuity/differentiability as declared | Arguments, parameters | Values, images, fixed points, spectra | Structural invariants (dimension, genus, homotopy, conserved quantities of a flow) | Fixed points, periodic orbits, invariant sets | Function composition; functor composition | Depends on map (bijection ⇒ invertible) | Proof; computation; counterexample | Confusing notation with object; treating a map as a physical process; type errors |
| **Logic** | A valuation / assignment / proof state | Set of well-formed formulas; set of valuations; proof tree | Inference rule application; consequence operator Cn(·) | Derivation sequences; closure under rules | I: premises/axioms; T: conclusion/goal; S: none; C: background theory; A: well-formedness | Syntactic well-formedness, soundness, consistency | Premises, assumptions | Theorems, derivations, truth values | Validity, soundness, consistency, completeness (meta) | Closure, fixed points of Cn, consistency as persistence | Rule composition; transitivity of consequence | Proof steps generally not "reversible" in physics sense; classical logic non-reversible under information loss | Proof checking; model checking; countermodel | Treating inference as agency; conflating truth with provability; equivocation |
| **Language** | Utterance / parse state / discourse state | Set of strings; parse trees; discourse representation structures; speaker-hearer common ground | Grammar rules, semantic composition, pragmatic update | Parsing, generation, discourse update over time | I: prior context/common ground; T: communicative goal; S: none intrinsic; C: speech situation; A: grammaticality/well-formedness | Grammar, semantics, pragmatics, Gricean maxims (descriptive) | Signal, context, intentions (as modeled) | Utterances, interpretations, entailments, implicatures | Compositionality, truth conditions (under model), conventional meaning | Conventions as stable equilibria; repair as re-equilibration | Composition of syntactic/semantic rules; discourse update | Utterances are events; information can be lost or added; not physically reversible | Acceptability judgments, corpora, comprehension tests | Treating language as consciousness; treating report as the experience; conflating use with mention |
| **Consciousness** | A phenomenal/phenomenal-plus-access state of a subject (as modeled) | Space of possible experiential/functional states (model-dependent) | Transition between experiential states; attention shift; global broadcast (theory-dependent) | Temporal flow of experience; state transitions | I: prior state; T: none standard; S: none standard; C: embedding in world/body; A: theory-dependent admissibility | Theory-dependent (e.g., integration, broadcast, recurrent processing) | Sensory input, internal states | Reports, behavior, neural correlates | Theory-dependent (e.g., integrated information, global availability) | Theory-dependent; sleep/wake as regimes | Composition is theory-dependent and contested | Contested; often treated as irreversible in experience | Report, behavior, neural measurement (all indirect) | Treating information processing as sufficient for consciousness; treating report as proof of experience |
| **Emotion** | An affective state with components (appraisal, physiology, expression, action tendency, feeling) | Multi-component state space (appraisal vector × physiological × behavioral × phenomenal) | Appraisal-update, regulation, expressive transition | Temporal dynamics of appraisal and response | I: prior affective state; T: none standard; S: none; C: social/cultural context; A: model-dependent | Component constraints; appraisal-consistency; regulation capacity | Stimulus, appraisal inputs, bodily state | Reports, physiology, expression, action tendencies | Model-dependent (e.g., core affect dimensions) | Attractor states (moods), regulation targets | Composition of appraisal and regulation operators | Partly reversible (regulation), partly not (memory) | Self-report, physiology, behavior, coded expression | Treating emotion as a scalar without a declared model and measurement procedure |

---

## 2. Detailed Domain Definitions

For each domain I give: (1) plain-language explanation; (2) domain-native technical meaning; (3) two strong examples; (4) one non-example/common misuse; (5) what would be required to formalize or test it.

### 2.1 Physics

**State.** *Plain:* the complete physical description of a system at an instant — where everything is and how it is moving, or the field configuration. *Technical:* a point in phase space (classical), a ray/vector in Hilbert space (quantum), or a field configuration on a spacelike slice (field theory).

**State space.** *Plain:* the collection of all possible states. *Technical:* phase space Γ (classical), projective Hilbert space ℋ (quantum), configuration space of fields (QFT).

**Operator / transformation.** *Plain:* the rule that carries one state to another. *Technical:* Hamiltonian flow φ_t, unitary U(t)=e^{−iHt/ℏ}, or a quantum channel (completely positive trace-preserving map) for open systems.

**Dynamics.** *Plain:* how states change in time. *Technical:* Hamilton's equations, Schrödinger equation, Lindblad master equation, or stochastic (Langevin/Fokker–Planck) evolution.

**Boundary conditions.** *Initial:* data at t₀. *Terminal:* asymptotic or final-time conditions (e.g., outgoing scattering states). *Spatial:* values/derivatives on a spatial boundary (Dirichlet/Neumann). *Contextual:* coupling to an environment or reservoir (open-system context). *Admissibility:* which states are physically allowed (finite energy, positivity, unitarity for closed systems). *Note:* a boundary condition is not an operator; it constrains the solution set.

**Constraints.** Conservation laws (energy, momentum, charge), equations of motion, positivity of density matrices, unitarity for closed systems, causality.

**Inputs.** External fields, boundary drives, initial data, noise (in stochastic models).

**Outputs / observables.** Trajectories, spectra, cross-sections, expectation values ⟨A⟩, correlation functions.

**Invariants.** Energy (time-independent H), momentum (translation invariance), charge, unitarity (closed), CPT.

**Stability / attractors.** Equilibria, limit cycles, strange attractors, thermal states, decoherence-free subspaces.

**Composition.** Flows compose: φ_{t+s}=φ_t∘φ_s; channels compose as CPTP maps (semigroup for Markovian).

**Reversibility.** Unitary/closed evolution is reversible; dissipative/open evolution is generally irreversible.

**Measurement / verification.** Instruments, scattering experiments, interferometry, calorimetry; theory-to-data comparison via predicted observables.

**Failure conditions / category errors.** Confusing the model with the system; treating a boundary condition as an operator; treating measurement as unitary evolution (the measurement problem); treating a mathematical symbol as a physical object.

**Formalize/test:** specify the state space and Hamiltonian/channel; derive predictions; compare to experiment. *Test:* reproducible measurement of predicted observables.

---

### 2.2 Mathematics

**State.** *Plain:* an element of a specified structured set. *Technical:* x ∈ X where X carries structure (group, vector space, manifold, category).

**State space.** *Plain:* the structured set itself. *Technical:* the object X in a category; e.g., a Hilbert space, a smooth manifold, a group.

**Operator / transformation.** *Plain:* a rule assigning outputs to inputs. *Technical:* a function f: X→Y preserving declared structure (homomorphism, linear map, smooth map, functor).

**Dynamics.** *Plain:* iteration or a parameterized family of maps. *Technical:* a discrete dynamical system x_{n+1}=f(x_n), a flow φ_t, or a one-parameter subgroup.

**Boundary conditions.** *Initial:* domain restriction / starting element. *Terminal:* codomain/target. *Spatial:* only if the object is geometric (manifold boundary). *Contextual:* ambient category or structure. *Admissibility:* well-definedness and type-correctness. *Note:* "boundary condition" is not native to most of mathematics; it is imported from analysis/PDE.

**Constraints.** Type constraints, axioms, well-definedness, declared regularity (continuity, differentiability, measurability).

**Inputs.** Arguments, parameters.

**Outputs / observables.** Values, images, fixed points, spectra, homology groups.

**Invariants.** Dimension, genus, homotopy type, conserved quantities of a flow, characteristic classes.

**Stability / attractors.** Fixed points, periodic orbits, invariant sets, basins.

**Composition.** Function composition; functor composition; associativity.

**Reversibility.** A map is invertible iff bijective (with structure-preserving inverse); otherwise not.

**Measurement / verification.** Proof, computation, counterexample.

**Failure / category errors.** Confusing notation with object; treating a map as a physical process; type errors (applying a map outside its domain).

**Formalize/test:** state the objects, the map, and the property to be proved; verify by proof or counterexample.

---

### 2.3 Logic

**State.** *Plain:* a stage of reasoning — a set of premises, a valuation, or a partial proof. *Technical:* a valuation v: Prop→{0,1}; a sequent; a node in a proof tree.

**State space.** *Plain:* all well-formed formulas, or all valuations, or all proof trees. *Technical:* the set of wffs; the set of valuations; the proof-theoretic derivability relation.

**Operator / transformation.** *Plain:* applying an inference rule. *Technical:* a rule of inference (modus ponens, ∀-introduction); the consequence operator Cn: 2^Γ→2^Γ with Cn(Γ)={φ: Γ⊢φ}.

**Dynamics.** *Plain:* a derivation sequence. *Technical:* a sequence of sequents; closure under rules; fixed-point iteration of Cn.

**Boundary conditions.** *Initial:* premises/axioms. *Terminal:* conclusion/goal. *Spatial:* none. *Contextual:* background theory (e.g., classical vs intuitionistic). *Admissibility:* well-formedness of formulas. *Note:* "boundary condition" is not native; the native notions are premises and background theory.

**Constraints.** Syntactic well-formedness, soundness (⊢ ⇒ ⊨), consistency (no φ with both φ and ¬φ derivable).

**Inputs.** Premises, assumptions.

**Outputs / observables.** Theorems, derivations, truth values.

**Invariants.** Validity, soundness, consistency; completeness as a meta-property.

**Stability / attractors.** Closure (Cn(Cn(Γ))=Cn(Γ)); consistency as a persistence property.

**Composition.** Rule composition; transitivity of consequence (if Γ⊢φ and φ⊢ψ then Γ⊢ψ).

**Reversibility.** Proof steps are not "reversible" in the physical sense; classical logic loses information under some inferences (e.g., from φ∨ψ you cannot recover which disjunct).

**Measurement / verification.** Proof checking, model checking, countermodel construction.

**Failure / category errors.** Treating inference as agency; conflating truth with provability; equivocation between object- and meta-language.

**Formalize/test:** specify the proof system and semantics; check soundness/completeness; test by proof or countermodel.

---

### 2.4 Language

**State.** *Plain:* the current utterance, parse, or discourse situation. *Technical:* a string; a parse tree; a discourse representation structure (DRS); the common ground.

**State space.** *Plain:* all strings / parses / discourse states. *Technical:* Σ* (Kleene star); the set of parse trees generated by a grammar; the set of DRSs.

**Operator / transformation.** *Plain:* a grammatical rule, a semantic composition rule, or a pragmatic update. *Technical:* rewrite rules of a grammar; function application / predicate abstraction in compositional semantics; discourse update (e.g., Stalnakerian common-ground update).

**Dynamics.** *Plain:* parsing/generation over time; discourse unfolding. *Technical:* derivation sequences; incremental parsing; update semantics.

**Boundary conditions.** *Initial:* prior context/common ground. *Terminal:* communicative goal (pragmatic, not formal). *Spatial:* none intrinsic. *Contextual:* speech situation, shared assumptions. *Admissibility:* grammaticality/well-formedness. *Note:* "boundary condition" is not native; the native notions are context and common ground.

**Constraints.** Grammar, semantics, pragmatics (Gricean maxims as descriptive regularities, not laws).

**Inputs.** Acoustic/orthographic signal, context, (modeled) speaker intentions.

**Outputs / observables.** Utterances, interpretations, entailments, implicatures.

**Invariants.** Compositionality (meaning of whole from parts); truth conditions under a model; conventional meaning.

**Stability / attractors.** Conventions as stable equilibria (Lewis-style); repair as re-equilibration.

**Composition.** Composition of syntactic and semantic rules; discourse update composes.

**Reversibility.** Utterances are events; information can be added or lost; not physically reversible.

**Measurement / verification.** Acceptability judgments, corpora, comprehension experiments.

**Failure / category errors.** Treating language as consciousness; treating a report as the experience; conflating use with mention.

**Formalize/test:** specify grammar and semantics; derive interpretations; test against judgments/corpora.

---

### 2.5 Consciousness

**State.** *Plain:* what it is like to be the subject right now, plus the functional state that accompanies it (as modeled). *Technical:* theory-dependent — e.g., a global workspace state, an integrated-information state, a recurrent-processing state. There is **no consensus** formal state space.

**State space.** *Plain:* the set of possible experiential/functional states. *Technical:* theory-dependent; contested.

**Operator / transformation.** *Plain:* a shift of attention or a transition between experiential states. *Technical:* theory-dependent (e.g., global broadcast, attention shift, recurrent update).

**Dynamics.** *Plain:* the flow of experience over time. *Technical:* theory-dependent; often modeled as state transitions in a dynamical system.

**Boundary conditions.** *Initial:* prior state. *Terminal:* none standard. *Spatial:* none standard. *Contextual:* embedding in world/body. *Admissibility:* theory-dependent. *Note:* "boundary condition" is not native; the field lacks agreed formal boundaries.

**Constraints.** Theory-dependent (integration, broadcast, recurrent processing).

**Inputs.** Sensory input, internal states.

**Outputs / observables.** Reports, behavior, neural correlates.

**Invariants.** Theory-dependent (e.g., integrated information Φ, global availability).

**Stability / attractors.** Theory-dependent; sleep/wake as regimes.

**Composition.** Theory-dependent and contested.

**Reversibility.** Contested; often treated as irreversible in experience.

**Measurement / verification.** Report, behavior, neural measurement — all indirect.

**Failure / category errors.** Treating information processing as sufficient for consciousness; treating report as proof of experience.

**Formalize/test:** specify a theory with a formal state space and a measurable correlate; test predictions against report/behavior/neural data. **No consensus formalization exists.**

---

### 2.6 Emotion

**State.** *Plain:* an affective state with several components — appraisal, bodily response, expression, action tendency, and feeling. *Technical:* a multi-component state vector (appraisal dimensions × physiological variables × behavioral tendencies × phenomenal report). **No single scalar is standard.**

**State space.** *Plain:* the product of component spaces. *Technical:* model-dependent; e.g., core-affect (valence, arousal) plus appraisal dimensions.

**Operator / transformation.** *Plain:* appraisal update, regulation, expressive transition. *Technical:* appraisal-update functions; regulation operators (reappraisal, suppression); expressive transitions.

**Dynamics.** *Plain:* how emotions unfold and fade. *Technical:* temporal dynamics of appraisal and response; often modeled as dynamical systems.

**Boundary conditions.** *Initial:* prior affective state. *Terminal:* none standard. *Spatial:* none. *Contextual:* social/cultural context. *Admissibility:* model-dependent. *Note:* "boundary condition" is not native.

**Constraints.** Component constraints; appraisal-consistency; regulation capacity.

**Inputs.** Stimulus, appraisal inputs, bodily state.

**Outputs / observables.** Reports, physiology, expression, action tendencies.

**Invariants.** Model-dependent (e.g., core-affect dimensions).

**Stability / attractors.** Attractor states (moods); regulation targets.

**Composition.** Composition of appraisal and regulation operators.

**Reversibility.** Partly reversible (regulation), partly not (memory).

**Measurement / verification.** Self-report, physiology, behavior, coded expression.

**Failure / category errors.** Treating emotion as a scalar without a declared model and measurement procedure.

**Formalize/test:** declare the component model and measurement procedure; test predictions against multi-channel data.

---

## 3. Cross-Domain Relationship Matrix

Grades: **SAME_FORMAL_OBJECT (SFO)**, **PRECISE_CORRESPONDENCE (PC)**, **STRUCTURAL_SIMILARITY (SS)**, **ANALOGY (A)**, **UNRESOLVED (U)**, **CATEGORY_ERROR (CE)**.

| | Math | Logic | Language | Consciousness | Emotion |
|---|---|---|---|---|---|
| **Physics** | PC (state space ↔ Hilbert/manifold; operator ↔ map; invariant ↔ conserved quantity) | SS (dynamics ↔ derivation; both have closure) | A (signal ↔ utterance) | U (no agreed bridge) | U (no agreed bridge) |
| **Math** | — | PC (proof ↔ derivation; Cn ↔ closure operator) | SS (grammar ↔ formal system) | U | U |
| **Logic** | PC (above) | — | SS (semantics ↔ model theory) | CE if inference→agency | CE if inference→emotion |
| **Language** | SS | SS | — | CE if language→consciousness | SS (expression ↔ affect) |
| **Consciousness** | U | CE if inference→agency | CE if language→consciousness | — | U |
| **Emotion** | U | CE if inference→emotion | SS | U | — |

**Notes on grades.**
- Physics↔Math is **PC**, not SFO: the Hilbert space is a mathematical object, but "the physical state" is not literally the same typed object as "a vector in ℋ" — the identification is a modeling choice with an invariant (predicted observables).
- Logic↔Math is **PC**: the consequence operator Cn is a closure operator, a standard mathematical object; the correspondence is explicit with an invariant (closure).
- Language↔Logic is **SS**: grammar resembles a formal system, but the mechanisms and ontologies differ.
- Any mapping that treats inference as agency, language as consciousness, or emotion as a scalar without a model is a **CE**.

---

## 4. Separate Agency Model

**Agent.** *Plain:* a system that can represent alternatives, evaluate them, and act. *Technical:* **[PROPOSAL]** a tuple (S, A, B, D, J, C, I, Π) where S is state, A the choice set, B belief, D desire, J practical judgment, C consent, I intention, Π policy. This is a *modeling schema*, not a claim about metaphysics.

**Available alternatives / choice set.** The set of actions the agent represents as open. *Note:* "represented as open" ≠ "metaphysically open."

**Attention / experience.** The selection of what is processed and (if applicable) experienced. Attention is not itself agency.

**Belief.** A representation of how things are (credence-bearing).

**Desire / attraction.** A representation of how things should be (valence-bearing).

**Practical judgment.** The all-things-considered evaluation of alternatives.

**Consent / endorsement.** The agent's endorsement of a course — distinct from mere desire or judgment.

**Intention.** A commitment to act.

**Action and omission.** Doing or not doing; omission is an action-analogue only under a declared model.

**Responsibility conditions.** **[PROPOSAL]** an agent is responsible for φ only if φ is in the choice set, the agent had the capacity to evaluate, and the action flowed from the agent's endorsement (with defeaters for coercion, ignorance, etc.).

**Historical record.** The trace of actions/omissions; the basis for attributions.

**Influenced without being determined.** Transitions from attention→appraisal→desire→judgment→consent→intention→action may be *influenced* by reasons, cues, and habits without being *determined* by them. **A formal separation of these stages does not prove libertarian free will**; it only makes the stages distinguishable for modeling.

---

## 5. Worked Example: Temptation / Consent

**Chain:** event/suggestion → attention → appraisal → desire → rationalization → judgment → consent → intention → action/omission → history.

**Scenario (abstract).** A suggestion S occurs. The agent attends to it (A). Appraisal yields "this would be pleasant" (D). Rationalization R produces a reason "it's harmless." Judgment J weighs R against counter-reasons. Consent C endorses J. Intention I commits. Action/omission O follows. History H records it.

**Where a reason becomes an excuse.** A reason becomes an excuse when it is *generated after* the desire and *serves to license* it without independent evidential weight — i.e., when R's function is to reduce the cost of C rather than to track truth. Formally: R is an excuse if R's acceptance is explained by D rather than by R's evidential merit.

**Where an excuse becomes an endorsed intention.** An excuse becomes an endorsed intention when C ratifies R and I commits to O *on the basis of* R. At that point R is no longer a post-hoc rationalization but a premise of the intention.

**No external tempter is inferred.** The presence of a thought is not evidence of an external agent; the model treats S as an event in the agent's cognitive stream.

---

## 6. Worked Example: Grace / Restoration

**Components to distinguish:**
1. **Idempotent release / debt cancellation.** A single operation that sets a "debt" component to zero and is idempotent (applying twice = applying once). *Why separate:* it is a discrete, non-progressive operator.
2. **Restored standing.** A status component (e.g., "in good standing") set to a value. *Why separate:* status is not the same as debt; one can be restored in standing while repair is incomplete.
3. **Progressive repair / healing.** A gradual operator on a damage component, typically monotone and time-extended. *Why separate:* it is not idempotent and not instantaneous.
4. **Rebuilding trust.** A relational component updated by evidence over time; distinct from both standing and repair.
5. **Habit formation.** A policy component updated by repetition; distinct from trust.
6. **Preserved history.** A record component that is *not* reset by cancellation; it persists as a constraint on future interpretation.

**Why separate state components/operators are required.** Cancellation (idempotent, discrete) cannot be represented by the same operator as healing (progressive, monotone) or trust-rebuilding (evidence-driven) or habit formation (repetition-driven). Collapsing them into one "restoration" scalar loses the distinctions that make the phenomena intelligible and testable.

---

## 7. Minimal Shared Meta-Schema (for later Axiom Nodes or HTML)

**[PROPOSAL]** A node record:

```
{
  "domain": "physics|mathematics|logic|language|consciousness|emotion",
  "state": {"description": "...", "formal_type": "..."},
  "state_space": {"description": "...", "formal_type": "..."},
  "operator": {"description": "...", "formal_type": "...", "composition": "..."},
  "dynamics": {"description": "...", "formal_type": "..."},
  "boundary_conditions": {
     "initial": "...", "terminal": "...", "spatial": "...",
     "contextual": "...", "admissibility": "..."
  },
  "constraints": ["..."],
  "inputs": ["..."],
  "outputs_observables": ["..."],
  "invariants": ["..."],
  "stability": {"description": "...", "formal_type": "..."},
  "reversibility": "reversible|irreversible|mixed|contested",
  "measurement": ["..."],
  "failure_modes": ["..."],
  "category_errors": ["..."],
  "formalization_status": "standard|proposal|contested|absent",
  "cross_domain_links": [{"target": "...", "grade": "SFO|PC|SS|A|U|CE", "note": "..."}]
}
```

This schema is deliberately domain-neutral; it does not presuppose any cross-domain identity.

---

## 8. No-Overreach Audit

- **Not every limitation is a boundary condition.** I flagged where "boundary condition" is imported (math, logic, language, consciousness, emotion) and distinguished initial/terminal/spatial/contextual/admissibility.
- **Not every change is an operator.** I reserved "operator" for declared maps with a specified state space; I did not call attention shifts or appraisals "operators" without a model.
- **Mathematical notation is not physical instantiation.** The Physics↔Math link is graded PC, not SFO.
- **Inference is not agency.** Logic↔Consciousness and Logic↔Emotion are graded CE where agency is implied.
- **Language is not consciousness.** Language↔Consciousness is graded CE.
- **Emotion is not a scalar** without a declared model and measurement procedure.
- **Information processing does not imply consciousness or agency.** Stated explicitly in the consciousness and agency sections.
- **A formal separation of agency stages does not prove libertarian free will.** Stated explicitly.
- **No external tempter is inferred** from the presence of a thought.
- **No fabricated citations; no claimed empirical consensus** where none exists (consciousness, emotion formalization).

---

## 9. Unresolved Research Questions

1. Is there a consensus formal state space for consciousness? (Currently: no.)
2. Can emotion be given a single formal state space with validated measurement, or is it irreducibly multi-component?
3. What is the precise formal relationship between the consequence operator Cn and physical closure/equilibria? (Currently SS at best.)
4. Can the agency schema (S, A, B, D, J, C, I, Π) be given operational definitions that are testable without begging metaphysical questions?
5. What are the admissibility conditions for "consent" and "endorsement" that distinguish them from mere desire or judgment?
6. Can the grace/restoration components (cancellation, standing, repair, trust, habit, history) be given independent measurement procedures?
7. Is there a principled grade between PC and SS for cases like Physics↔Logic (dynamics vs derivation)?
8. What would count as evidence for or against the claim that a transition is "influenced but not determined"?
9. How should "omission" be modeled — as an action-analogue, a non-event, or a policy output?
10. What are the failure conditions for the meta-schema itself (e.g., when does a node record become unfalsifiable)?

---

**Status of this document.** Definitions are standard where marked; proposals are marked **[PROPOSAL]**; contested or absent formalizations are marked as such. No theological conclusion is assumed, and no Axiom Node is analyzed.