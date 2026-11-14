# STAGE B — FOUNDATIONAL AND FORMAL CROSSWALK
## MIM.01.TRUTH — "Objective Truth"

*Bounded pilot. AI_PROPOSED. No governing ME compact record supplied; all ME assignments PROVISIONAL. Source, premise, formal consequence, model, empirical claim, cross-domain bridge, theology, and human ruling kept distinct. No MIM.01-specific Lean receipt supplied.*

---

## 1. Operators, maps, domains, codomains, invariants, boundaries

The paper contains **one explicit formal expression** and **several implicit operators** that its prose relies on without naming. I separate what is *written* from what is *operating*.

### 1.1 The one explicit formal expression

```
true(p) ⟹ believing ¬p is a mistake
```

| Component | Value | Status |
|---|---|---|
| Operator | `⟹` (material implication, or a stronger entailment — the paper does not specify which) | **UNDERSPECIFIED** |
| Domain of `true(·)` | Propositions | Stated by usage ("if something is true") |
| Codomain of `true(·)` | {⊤, ⊥} — truth values | Implicit |
| Domain of `believing(·)` | Agents × propositions | Implicit; agent is universally quantified but not written |
| Codomain of `believing(·)` | Belief states | Implicit |
| Predicate `is a mistake` | Unanalyzed normative predicate | **UNDEFINED_TERM** — the paper's central claim rests on it and it is never given a truth condition |
| Composition | `true(p)` on the antecedent; `believing(¬p)` on the consequent; `mistake` applied to the consequent | Sequential, not composed |
| Invariant claimed | Truth of *p* is independent of any agent's epistemic state; mistake-of-denial is independent of any agent's conative state | Stated in prose ("No 'if you want' appears anywhere in that line") |
| Boundary condition | The line is asserted to hold for *all* p and *all* agents — including the silent skeptic, who is conceded not to be refuted | The paper's own §"Where the math stops" |

**What the line does NOT contain, and the paper is honest about it:** no quantifier over agents, no definition of "mistake," no specification of whether `⟹` is material or strict, no account of what makes a belief-state a mistake (failing at a function? violating a norm? being false?). The line is a *schema*, not a formula. That is not a defect for a declaration-register paper, but it is the exact place a formalization would have to begin.

### 1.2 Implicit operators the prose relies on

| # | Operator | Domain → Codomain | What it does in the paper | Where it is load-bearing |
|---|---|---|---|---|
| O-1 | **Discovery / measurement** `M` | World-states → Agent-belief-states | "Measurement finds the standard. It does not create it." | Kepler section; the tank |
| O-2 | **Constitutive aim** `A` | Belief-states → Truth-values | "belief aims at truth" (Williams) | The unconditional-ought argument |
| O-3 | **Obligation** `O` | (Agent, Proposition) → Deontic status | "The data put him under an obligation" | Kepler; the 2+2=5 case |
| O-4 | **Self-defeat** `SD` | Assertion → Contradiction | "the denial of truth uses truth" | §"The man who tried to doubt it"; §"Where the math stops" |
| O-5 | **Distinction / discrimination** `D` | (Object, Object) → {same, different} | "someone has to be able to tell this from that" | Closing section — handed to next paper |
| O-6 | **Is-ought separation** `H` | (Premise-set) → {contains-ought, does-not} | Hume's rule | §"The 'should' that was already there" |

### 1.3 Composition rules the paper asserts

- **O-1 ∘ O-2:** Discovery finds a standard that belief already answers to. The paper's claim is that these compose without remainder — the standard found by measurement is the same standard belief aims at. **This composition is asserted, not shown.** It is the load-bearing joint of the whole paper.
- **O-4 ∘ O-3:** Self-defeat generates obligation. The skeptic who denies truth uses truth, therefore *ought not* deny it. The composition is: assertion → contradiction → deontic status. **The middle arrow (contradiction → deontic status) is the move Hume's rule is supposed to block, and the paper's answer is that the deontic status was already internal to assertion.** Whether that answer succeeds is the paper's central question, not a settled result.
- **O-5 → (O-1, O-2, O-3, O-4):** The closing section claims distinction is *prior* to all of the above. This is a forward pointer, not a composition the paper executes.

### 1.4 Information preserved / discarded

| Operation | Preserved | Discarded |
|---|---|---|
| O-1 (measurement) | The standard (the orbit, the bend) | The agent's expectation (the circle, the straight ruler) |
| O-2 (belief's aim) | Truth-tracking | The believer's preferences, wants, practice-membership |
| O-3 (obligation) | The claim on the agent | The agent's consent, force, punishment |
| O-4 (self-defeat) | The truth the denial uses | The denial's content |
| O-5 (distinction) | The difference | The relata as such |

The paper's central information-preservation claim is: **the ought is not discarded when the want is discarded.** That is what "no 'if' appears in the line" means operationally. Whether the paper *shows* this or *asserts* it is the question Stage A's Leg C already identified.

### 1.5 Boundary conditions the paper states

1. Does not prove God.
2. Does not prove which moral rules are true.
3. Does not refute the silent skeptic.
4. Stories illustrate; they do not prove.
5. Hume's no-calculation rule is kept.
6. The proof is the self-defeat, and only the self-defeat.

These are the paper's own kill-conditions on its own reach. They are unusually clean and should be preserved verbatim in any downstream use.

---

## 2. Math Translation Layer entries

### EQ-01 — The formal line

| Field | Content |
|---|---|
| `id` | EQ-01 |
| `source_exact` | `\text{true}(p) \;\Longrightarrow\; \text{believing } \lnot p \text{ is a mistake}` |
| `symbolic_math` | `\mathrm{true}(p) \Rightarrow \mathrm{Mistake}(\mathrm{Bel}(\neg p))` |
| `word_form` | IF [p is true] THEN [the act of believing not-p is a mistake] |
| `common_sense` | If a thing is actually so, then believing the opposite of it is an error — and that stays an error whether or not anyone cares, checks, or agrees. |
| `structural_breakdown` | `true(·)` is a predicate on propositions; `⟹` is implication (material or strict — unspecified); `believing` is an agent-relative act; `¬` is negation; `is a mistake` is an unanalyzed normative predicate applied to the belief-act. The line has no explicit quantifier over agents, no explicit quantifier over propositions, and no truth condition for "mistake." It is a schema. |
| `terms` | `p` — a proposition (math: truth-bearer; theology: not assigned here). `true(·)` — correspondence-or-deflationary truth predicate (paper does not choose; the argument works under either). `believing` — the act of taking-as-true (Williams). `¬` — negation. `is a mistake` — failing at the constitutive aim of belief (paper's reading); **not defined in the source**. |
| `bridge_grade` | **NOT_A_BRIDGE** — this is a formal restatement of the paper's own claim, not a cross-domain mapping. It is the paper's internal formalization, and its status is *asserted*, not *derived*. |
| `flags` | `UNDEFINED_TERM` (mistake), `FREE_PARAMETER` (implication strength), `OVERSTATED` if read as a theorem rather than a schema |

**Anchor analogy (from Stage A, carried forward):** *The crooked ruler.* If the ruler is bent, believing it straight is a mistake — and that is a mistake whether or not the child wants a straight tower. **Where the analogy breaks:** the child can put the ruler down; the paper's claim is that the skeptic cannot put belief down. The analogy carries the first clause and stops one square short of the second.

**Theophysics reading (interpretation, not proof):** The line is the formal shadow of Proverbs 11:1 — a false balance is abomination, a just weight is delight. The scale's honesty is not a matter of the merchant's preference. The line says the same about belief. **This is a structural resonance, not a derivation.** The paper does not derive the Proverbs text from the line or vice versa; it places them side by side.

**Boundary:** The line does not establish that *any* particular p is true. It does not establish that "mistake" is a moral category rather than a functional one. It does not establish that the obligation is unconditional rather than practice-relative — that is exactly the open question Stage A's Leg C names.

---

### EQ-02 — The implicit constitutive-aim schema

| Field | Content |
|---|---|
| `id` | EQ-02 |
| `source_exact` | "To believe something is to take it as true. That's the whole job of a belief, the way a heart's whole job is to pump." (prose, not a displayed equation) |
| `symbolic_math` | `\mathrm{Bel}(p) \;\vDash\; \mathrm{Aim}(\mathrm{true}(p))` — belief *constitutively aims at* truth |
| `word_form` | FOR ANY belief that p: the belief is correct exactly when p is true, and this correctness-condition is internal to what it is to believe |
| `common_sense` | A belief is the kind of thing that can be right or wrong about how things are. That is not a rule added from outside; it is what a belief is for. |
| `structural_breakdown` | `Bel(·)` is the belief-relation; `Aim(·)` is the constitutive-teleology operator; `true(·)` is the target. The schema asserts that the aim is *internal* (constitutive) rather than *external* (imposed). The heart analogy is the paper's argument for internality: a heart that fails to pump is defective *as a heart*, not as a heart-plus-external-standard. |
| `terms` | `Aim` — constitutive function (philosophy: teleology of a kind; theology: not assigned). `Constitutive` — the norm is internal to the kind. `Heart` — the paper's analogy for a thing whose function defines its success condition. |
| `bridge_grade` | **STRUCTURAL_ANALOGY** — the heart/belief parallel is an analogy, not an identity. A heart is a biological organ with a selected function; a belief is not. The paper uses the analogy to motivate the constitutive claim, not to prove it. |
| `flags` | `UNDEFINED_TERM` (constitutive), `OVERSTATED` if the heart analogy is read as establishing rather than illustrating |

**Anchor analogy:** *The heart.* A heart that does not pump is a defective heart — not because someone imposed a rule, but because pumping is what a heart is for. **Where it breaks:** a heart can be replaced; a belief cannot be stepped outside of. The paper's repair (you cannot step out of believing) is not carried by the heart analogy, which is why Stage A's audit note flags the chess/knife objection as the strongest leg against.

**Theophysics reading:** The constitutive aim is the formal shape of "the law written on the heart" (Romans 2:15) — a standard internal to the creature rather than imposed from outside. **Interpretation, not proof.** The paper does not cite Romans 2:15; the resonance is structural.

**Boundary:** The schema does not establish that the constitutive aim generates a *moral* obligation rather than a *functional* one. That is the companions-in-guilt bridge (Cuneo), which the paper explicitly defers to Papers 11–12.

---

### EQ-03 — The self-defeat schema

| Field | Content |
|---|---|
| `id` | EQ-03 |
| `source_exact` | "the denial of truth uses truth, and the denial of every 'ought' uses one" |
| `symbolic_math` | `\mathrm{Assert}(\neg \exists t.\, \mathrm{true}(t)) \;\Rightarrow\; \mathrm{Uses}(\mathrm{true}(\cdot))` |
| `word_form` | IF someone asserts that nothing is true THEN their assertion itself relies on the truth of its own content |
| `common_sense` | You cannot argue that arguing is impossible without arguing. The denial of truth has to be true to be worth saying, and that is the truth it denies. |
| `structural_breakdown` | `Assert(·)` is the speech-act operator; `¬∃t.true(t)` is the denial; `Uses(·)` is the pragmatic-presupposition operator. The schema is *pragmatic*, not semantic: it does not show that "nothing is true" is false; it shows that asserting it is self-undermining. The paper is explicit about this — the silent skeptic is not caught. |
| `terms` | `Assert` — the act of putting forward as true. `Uses` — pragmatic reliance. `Self-defeat` — the act's success-condition contradicts the act's content. |
| `bridge_grade` | **NOT_A_BRIDGE** — internal to the paper's argument. |
| `flags` | `UNDEFINED_TERM` (uses), `OVERSTATED` if read as a semantic refutation rather than a pragmatic one |

**Anchor analogy:** *The liar's hand raised.* A man who says "I have no hands" while waving one has not been logically refuted — he has been caught in the act. **Where it breaks:** the silent man with no hands is not caught. The paper concedes this.

**Theophysics reading:** The self-defeat structure is the formal shape of Romans 1:18–20 — the suppression of truth is itself an act that presupposes the truth it suppresses. **Interpretation, not proof.**

**Boundary:** The schema refutes the *asserting* skeptic, not skepticism as a position. The paper says so.

---

### EQ-04 — Hume's rule (as the paper states it)

| Field | Content |
|---|---|
| `id` | EQ-04 |
| `source_exact` | "no 'should' comes out of an argument unless a 'should,' or a want, went in somewhere" |
| `symbolic_math` | `\Gamma \nvdash \Box O(\varphi)` if `\Gamma` contains no deontic operator and no conative operator |
| `word_form` | FROM a premise-set containing no ought and no want, NO ought follows |
| `common_sense` | You cannot get a "you should" out of a pile of "it is" statements unless one of those statements already had a "should" or a "want" hiding in it. |
| `structural_breakdown` | `Γ` is the premise-set; `⊢` is derivability; `□O(φ)` is unconditional obligation; the rule is a *negative* constraint on derivations. The paper concedes the rule and then argues that the premise-set of reason already contains an ought — so the rule is not violated, it is satisfied by a premise the Humean did not notice. |
| `terms` | `O` — obligation operator. `□` — unconditionality. `Want` — conative state (the paper's informal term for the "if" clause). |
| `bridge_grade` | **NOT_A_BRIDGE** — this is the paper's statement of a logical constraint, not a cross-domain mapping. |
| `flags` | `UNDEFINED_TERM` (want — the paper uses it informally) |

**Anchor analogy:** *The umbrella.* It is raining. Should you take an umbrella? Only if you want to stay dry. The want is the hidden premise. **Where it breaks:** the paper's counter-case (2+2=5) is supposed to have no hidden want. Whether it succeeds is the open question.

**Theophysics reading:** Not applicable — Hume's rule is a logical constraint, not a theological claim.

**Boundary:** The paper concedes the rule holds. Its argument is that the rule is *satisfied*, not violated, by the unconditional ought on belief. Whether the concession is honest or a shell game is the question Stage A's Leg B raises.

---

### EQ-05 — The distinction operator (forward pointer)

| Field | Content |
|---|---|
| `id` | EQ-05 |
| `source_exact` | "Before anything can be true or false, before any ought can bind, someone has to be able to tell this from that." |
| `symbolic_math` | `\mathrm{Dist}(a,b) \;\prec\; \{\mathrm{true}(\cdot),\, O(\cdot)\}` — distinction is prior to truth and obligation |
| `word_form` | BEFORE any proposition can be true or false, and BEFORE any ought can bind, an agent must be able to discriminate one thing from another |
| `common_sense` | You cannot say "that's true" or "you should" about something you cannot even tell apart from something else. Telling-apart comes first. |
| `structural_breakdown` | `Dist(·,·)` is the discrimination relation; `≺` is the priority relation (logical or genetic — the paper does not specify). The claim is that truth and obligation *presuppose* discrimination. This is the paper's hand-off to the next paper, not a claim it argues for. |
| `terms` | `Dist` — discrimination. `≺` — priority (underspecified). |
| `bridge_grade` | **NOT_A_BRIDGE** — internal forward pointer. |
| `flags` | `UNDEFINED_TERM` (priority relation), `FREE_PARAMETER` (logical vs. genetic priority) |

**Anchor analogy:** *Telling the bent ruler from the straight one.* Before the child can say "the ruler is wrong," she has to be able to tell the two apart. **Where it breaks:** the analogy makes discrimination look like a perceptual act; the paper's claim is broader (any agent, any discrimination).

**Theophysics reading:** The distinction operator is the formal shape of Genesis 1's separations (light from dark, waters from waters) — creation as a sequence of distinctions. **Interpretation, not proof.** The paper does not make this connection; it is a structural resonance.

**Boundary:** The paper does not argue for the priority claim; it hands it forward. This is honest and should be preserved as such.

---

## 3. Master Equation coordinates — PROVISIONAL

**No governing ME compact record is supplied.** Every assignment below is **PROVISIONAL** and marked **FRAMEWORK_NOT_ACTIVATED** where the ME coordinate would require a compact record to activate. I am not assigning ME coordinates on the basis of the Axiom Chain alone; the Axiom Chain is framework evidence, not the ME.

| Paper element | Candidate ME coordinate | Activation status | Why |
|---|---|---|---|
| `true(p) ⟹ believing ¬p is a mistake` | **FRAMEWORK_NOT_ACTIVATED** | Not activated | No ME compact record supplied; the line is a local formal schema, not an ME coordinate. |
| Constitutive aim of belief (EQ-02) | **FRAMEWORK_NOT_ACTIVATED** | Not activated | Would require the ME's account of χ / Logos-field semantics (D2.1, D2.2) to be supplied as a compact record. Not supplied. |
| Self-defeat (EQ-03) | **FRAMEWORK_NOT_ACTIVATED** | Not activated | The Axiom Chain has no self-defeat coordinate; the firewall's `validFirewallEdge` is a *grammar* check, not an ME coordinate. |
| Hume's rule (EQ-04) | **FRAMEWORK_NOT_ACTIVATED** | Not activated | No ME coordinate for is-ought; the chain's A11.1 (Moral Realism) and A11.2 (Coherence-Morality Identity) are downstream and not activated by this paper. |
| Distinction (EQ-05) | **PROVISIONAL → A1.2 (Distinction)** | **PROVISIONAL** | A1.2 is an AX_CORE primitive in the Axiom Chain. The paper's closing claim ("someone has to be able to tell this from that") is structurally adjacent to A1.2. **But:** the paper does not cite A1.2, does not derive from it, and the Axiom Chain's A1.2 is a metaphysical primitive, not an epistemic operator. The adjacency is a **STRUCTURAL_CORRESPONDENCE**, not an activation. Marked PROVISIONAL. |
| Truth-before-knowing (CLAIM-01) | **PROVISIONAL → A1.1 (Existence) / A1.0 (Co-Arising)** | **PROVISIONAL** | Same caveat: structural adjacency, not activation. The paper's claim is epistemic-metaphysical; A1.1 is a bare primitive. |
| Unconditional ought on belief (CLAIM-05) | **FRAMEWORK_NOT_ACTIVATED** | Not activated | The chain's nearest coordinate is A11.1 (Moral Realism, FW_EXTENDED, depends on BC6). BC6 is not activated by this paper. Assigning A11.1 would be a category error: the paper's claim is about *epistemic* normativity, and A11.1 is about *moral* normativity. The companions-in-guilt bridge (Cuneo) is exactly the bridge that would connect them, and the paper defers it to Papers 11–12. |

**Summary:** Zero ME coordinates are materially activated by this paper. Two structural adjacencies (A1.2, A1.1/A1.0) are noted as PROVISIONAL and should not be read as activation. The paper is a *floor-laying* paper; it does not reach the ME.

---

## 4. Semantic axiom dependency neighborhood

### 4.1 Exact IDs the paper's claims touch

| Paper claim | Nearest Axiom Chain ID | Dependency path | Weakest-premise ceiling | Mismatch |
|---|---|---|---|---|
| CLAIM-01 (truth before knowing) | A1.1 Existence; A1.0 Co-Arising | A1.0 → A1.1 | AX_CORE (bedrock) | **Mismatch:** A1.1 is a bare metaphysical primitive; the paper's claim is epistemic ("before anyone knows"). The chain has no epistemic primitive. The adjacency is structural, not derivational. |
| CLAIM-03 (standard before measurement) | A1.2 Distinction; A1.3 (Distinction ENABLES Information) | A1.0 → A1.2; A1.0 → A1.3 | AX_CORE (A1.2); AX_SCAFFOLD (A1.3) | **Mismatch:** A1.3 is "distinction enables information," not "standard precedes measurement." The paper's standard/measurement distinction is not in the chain. |
| CLAIM-05 (unconditional ought on belief) | A11.1 Moral Realism; A11.2 Coherence-Morality Identity | BC6 → A11.1; BC6 → A11.2 | FW_EXTENDED (both), capped by BC6 | **Mismatch:** A11.1/A11.2 are *moral* realism, not *epistemic* normativity. The paper's claim is epistemic. The chain has no epistemic-normativity coordinate. The companions-in-guilt bridge (Cuneo) is the missing link, and it is not in the chain. |
| CLAIM-06/07 (constitutive aim of belief) | **No coordinate** | — | — | **Unregistered premise candidate.** The chain has no entry for "belief has a constitutive aim at truth." This is a premise the paper relies on (via Williams) that the Axiom Chain does not carry. |
| CLAIM-08 (Hume's rule holds) | **No coordinate** | — | — | **Unregistered premise candidate.** The chain has no is-ought coordinate. Hume's rule is a logical constraint the paper concedes; the chain does not represent it. |
| CLAIM-11 (self-defeat) | **No coordinate** | — | — | **Unregistered premise candidate.** The chain has no self-defeat coordinate. The Lean firewall's `validFirewallEdge` is a grammar check, not a self-defeat theorem. |
| CLAIM-12 (distinction prior to truth/ought) | A1.2 Distinction | A1.0 → A1.2 | AX_CORE | **Mismatch:** A1.2 is a metaphysical primitive; the paper's claim is about an *agent's* capacity to discriminate. The chain's A1.2 does not carry the agent. |

### 4.2 Dependency paths (as the chain actually runs)

```
A1.0 (Co-Arising) ─┬─ A1.1 (Existence) ──────────────── [paper's CLAIM-01 adjacency]
                   ├─ A1.2 (Distinction) ─────────────── [paper's CLAIM-03, CLAIM-12 adjacency]
                   └─ A1.3 (Distinction ENABLES Info) ── [paper's CLAIM-03 adjacency]

BC6 (Infinite Energy Source) ─┬─ A11.1 (Moral Realism) ── [paper's CLAIM-05 adjacency]
                              └─ A11.2 (Coherence-Morality Identity) ── [paper's CLAIM-05 adjacency]
```

**Critical observation:** The paper's central claim (CLAIM-05, the unconditional ought on belief) is *epistemic* normativity. The chain's nearest coordinates (A11.1, A11.2) are *moral* normativity, and they sit downstream of BC6, which is a boundary assertion (FW_EXTENDED, "theological entry point"). **The chain does not have an epistemic-normativity coordinate.** This is the single most important mismatch in the crosswalk. The paper's argument, if it succeeds, would be a *new* coordinate the chain does not currently carry — or it would be a bridge (companions-in-guilt) that the chain has not yet built.

### 4.3 Weakest-premise ceilings

| Paper claim | Ceiling inherited from chain | Paper's own grade | Effective ceiling |
|---|---|---|---|
| CLAIM-01 | AX_CORE (A1.1) | Asserted + illustrated + self-defeat | **AX_CORE adjacency, but the paper's argument is not a derivation from A1.1.** Effective grade: the paper's own argument, not the chain's. |
| CLAIM-03 | AX_CORE (A1.2) / AX_SCAFFOLD (A1.3) | Asserted + illustrated | Same: adjacency, not derivation. |
| CLAIM-05 | FW_EXTENDED (A11.1/A11.2), capped by BC6 | Argued (constitutive norm + self-defeat) | **FW_EXTENDED at best, and only if the companions-in-guilt bridge is built.** The paper does not build it; it defers to Papers 11–12. |
| CLAIM-06/07 | **No coordinate** | Attributed to Williams | **Unregistered premise.** The chain cannot grade it. |
| CLAIM-08 | **No coordinate** | Conceded to Hume | **Unregistered premise.** |
| CLAIM-11 | **No coordinate** | Argued (pragmatic self-defeat) | **Unregistered premise.** |

### 4.4 Unregistered premise candidates

These are premises the paper relies on that the Axiom Chain does not carry. They are candidates for registration, not registrations.

| # | Premise | Where the paper uses it | Why the chain lacks it |
|---|---|---|---|
| UP-1 | Belief has a constitutive aim at truth (Williams) | EQ-02; the unconditional-ought argument | The chain has no philosophy-of-mind coordinate for belief. |
| UP-2 | Laws of logic are laws of how one ought to think (Frege) | §"The 'should' that was already there" | The chain has no logic-as-norm coordinate. |
| UP-3 | Self-defeat is a valid proof strategy | §"The man who tried to doubt it"; §"Where the math stops" | The chain has no self-defeat coordinate. |
| UP-4 | Hume's is-ought rule holds | §"The 'should' that was already there" | The chain has no is-ought coordinate. |
| UP-5 | Epistemic normativity and moral normativity are structurally parallel (companions in guilt) | Implicit in the paper's deferral to Papers 11–12 | The chain has no bridge between epistemic and moral normativity. This is the missing bridge. |
| UP-6 | A standard can exist before any measurement | §"Eight minutes of arc" | The chain has A1.2 (Distinction) but no standard/measurement coordinate. |

### 4.5 Mismatches (explicit)

1. **Epistemic vs. moral normativity.** The paper's central claim is epistemic; the chain's nearest coordinates are moral. This is not a small gap; it is the gap the paper's own forward pointer (Papers 11–12) is meant to close.
2. **Agent-relative vs. agent-free.** The paper's claims are about *agents* (Kepler, the skeptic, the believer); the chain's primitives (A1.1, A1.2) are agent-free. The chain's A5.1 (Observation Requirement) is agent-relative but is a *stance* (FW_EXTENDED, Copenhagen-family), not a core primitive. The paper does not invoke A5.1.
3. **Constitutive vs. primitive.** The paper's "constitutive aim of belief" is a *constitutive* claim (the norm is internal to the kind); the chain's primitives are *metaphysical* (existence, distinction). These are different kinds of claim. The chain cannot grade the paper's constitutive claim without a philosophy-of-mind coordinate it does not have.
4. **Self-defeat vs. grammar.** The paper's proof strategy is self-defeat; the Lean firewall's `validFirewallEdge` is a *grammar* check on edges. The firewall does not formalize self-defeat. This is not a defect of the firewall; it is a scope limit that must be stated.

---

## 5. Cross-domain mapping grades

Each mapping is graded on the ladder: METAPHOR < ANALOGY < STRUCTURAL_CORRESPONDENCE < HOMOMORPHISM_CANDIDATE/WITNESSED < EMBEDDING_CAND