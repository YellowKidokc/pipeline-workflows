# STAGE B — CONTINUATION

## 5. Cross-domain mapping grades (completed)

Ladder used: `METAPHOR < ANALOGY < STRUCTURAL_CORRESPONDENCE < HOMOMORPHISM_CANDIDATE/WITNESSED < EMBEDDING_CANDIDATE < IDENTITY`. Weaker grade chosen when uncertain.

| # | Mapping | Source domain | Target domain | Grade | Justification | What would upgrade it |
|---|---|---|---|---|---|---|
| M-1 | Crooked ruler → false belief | Physical instrument vs. standard | Belief vs. truth | **ANALOGY** | Carries "measurement finds standard, does not create it." Fails at "cannot put belief down." | A formal account of belief as inescapable measurement-act |
| M-2 | Heart → belief | Biological organ function | Constitutive aim of belief | **ANALOGY** | Motivates internality of norm; heart is selected-function, belief is not | Philosophy-of-mind account of constitutive norms (not in chain) |
| M-3 | Kepler's 8 arcmin → obligation | Empirical anomaly | Deontic status | **STRUCTURAL_CORRESPONDENCE** | Data→obligation is the paper's load-bearing move; structure matches (resistance→correction→ought) but the deontic arrow is asserted | A derivation of `O` from `resists` — the Hume-blocked step |
| M-4 | 2+2=5 → unconditional ought | Arithmetic necessity | Epistemic obligation | **STRUCTURAL_CORRESPONDENCE** | Parallel necessity-structure; but arithmetic necessity is logical, obligation is normative — the parallel is the claim, not the proof | Companions-in-guilt bridge (UP-5) |
| M-5 | Liar's raised hand → self-defeat | Speech-act pragmatics | Semantic refutation | **ANALOGY** | Pragmatic catch, not semantic refutation; paper concedes silent skeptic | A semantic (not pragmatic) self-defeat theorem |
| M-6 | Proverbs 11:1 balance → truth predicate | Scripture | Formal line EQ-01 | **METAPHOR** | Structural resonance only; no derivation either direction | None available — this is a theological reading, correctly labeled |
| M-7 | Romans 2:15 law-on-heart → constitutive aim | Scripture | EQ-02 | **METAPHOR** | Resonance; paper does not cite it | None — labeled interpretation |
| M-8 | Romans 1:18–20 suppression → self-defeat | Scripture | EQ-03 | **METAPHOR** | Resonance; paper does not cite it | None — labeled interpretation |
| M-9 | Genesis 1 separations → distinction operator | Scripture | EQ-05 | **METAPHOR** | Resonance; paper does not make the connection | None — labeled interpretation |
| M-10 | A1.2 Distinction → paper's CLAIM-12 | Axiom Chain primitive | Epistemic discrimination | **STRUCTURAL_CORRESPONDENCE** (PROVISIONAL) | Adjacency only; chain's A1.2 is agent-free metaphysical, paper's is agent-relative epistemic | An agent-carrying coordinate in the chain |
| M-11 | A11.1/A11.2 → CLAIM-05 | Moral realism | Epistemic normativity | **ANALOGY** at best; **category mismatch** | Different normativity types; bridge (UP-5) missing | Companions-in-guilt bridge built and registered |

**No mapping reaches HOMOMORPHISM_CANDIDATE or above.** The highest grade achieved is STRUCTURAL_CORRESPONDENCE (M-3, M-4, M-10), and each of those is either the paper's own asserted move (M-3, M-4) or a provisional adjacency (M-10). **No cross-domain mapping in this paper is witnessed by a formal structure-preserving map.**

---

## 6. Operators (consolidated)

| Op | Symbol | Type signature | Explicit/Implicit | Defined in source? | Load-bearing? |
|---|---|---|---|---|---|
| Implication | `⟹` | Prop × Prop → Prop | Explicit | Strength unspecified | Yes (EQ-01) |
| Truth predicate | `true(·)` | Prop → {⊤,⊥} | Explicit (by usage) | No (correspondence vs. deflationary open) | Yes |
| Belief | `Bel(·)` | Agent × Prop → BeliefState | Explicit (by usage) | No | Yes |
| Negation | `¬` | Prop → Prop | Explicit | Standard | Yes |
| Mistake | `Mistake(·)` | BeliefState → Deontic/Functional status | Explicit (by usage) | **No — UNDEFINED_TERM** | Yes (central) |
| Discovery/measurement | `M` | WorldState → BeliefState | Implicit | No | Yes (Kepler) |
| Constitutive aim | `Aim(·)` | BeliefState → TruthValue | Implicit | No (via Williams) | Yes |
| Obligation | `O(·,·)` | Agent × Prop → Deontic | Implicit | No | Yes |
| Self-defeat | `SD(·)` | Assertion → Contradiction | Implicit | No | Yes |
| Distinction | `Dist(·,·)` | Object × Object → {same,diff} | Implicit | No | Forward pointer |
| Is-ought separation | `H` | PremiseSet → {has-ought, no-ought} | Implicit | No (Hume) | Yes (constraint) |
| Priority | `≺` | Op × Op → Bool | Implicit | No (logical vs. genetic unspecified) | Forward pointer |

**Count:** 1 explicit formal operator (`⟹`), 11 implicit operators. **Zero operators have a truth condition supplied in the source.** The paper is a declaration-register document; this is consistent with its genre but is the exact gap any formalization must close.

---

## 7. Boundary conditions (consolidated)

### 7.1 Paper's own stated boundaries (verbatim-preserved)

| # | Boundary | Where stated |
|---|---|---|
| B-1 | Does not prove God | §"Where the math stops" |
| B-2 | Does not prove which moral rules are true | §"Where the math stops" |
| B-3 | Does not refute the silent skeptic | §"Where the math stops" |
| B-4 | Stories illustrate; they do not prove | Throughout |
| B-5 | Hume's no-calculation rule is kept | §"The 'should' that was already there" |
| B-6 | The proof is the self-defeat, and only the self-defeat | §"Where the math stops" |

### 7.2 Boundaries the crosswalk adds (audit-imposed)

| # | Boundary | Why |
|---|---|---|
| B-7 | EQ-01 is a **schema**, not a theorem | No quantifiers, no truth condition for "mistake," implication strength unspecified |
| B-8 | Self-defeat is **pragmatic**, not semantic | Catches the asserting skeptic, not skepticism |
| B-9 | Constitutive aim is **asserted via Williams**, not derived | UP-1 unregistered in chain |
| B-10 | Unconditional ought is **epistemic**, not moral | Chain's A11.1/A11.2 are moral; category mismatch |
| B-11 | Companions-in-guilt bridge is **deferred**, not built | Paper defers to Papers 11–12; UP-5 unregistered |
| B-12 | No ME coordinate is **materially activated** | No ME compact record supplied |
| B-13 | No Lean receipt covers MIM.01 | No MIM.01-specific receipt supplied |
| B-14 | Scripture resonances are **METAPHOR**, not derivation | Paper does not cite the texts; crosswalk adds them as labeled interpretation |

---

## 8. Master Equation activation status

| ME element | Status | Reason |
|---|---|---|
| ME compact record | **NOT SUPPLIED** | No governing record in context |
| χ / Logos-field semantics (D2.1, D2.2) | **FRAMEWORK_NOT_ACTIVATED** | Requires compact record |
| Any ME coordinate assignment | **PROVISIONAL** at best; **FRAMEWORK_NOT_ACTIVATED** in fact | No record to activate against |
| A1.2 adjacency (CLAIM-12) | **PROVISIONAL** | Structural correspondence, not activation |
| A1.1/A1.0 adjacency (CLAIM-01) | **PROVISIONAL** | Structural correspondence, not activation |
| A11.1/A11.2 adjacency (CLAIM-05) | **FRAMEWORK_NOT_ACTIVATED** | Category mismatch (epistemic vs. moral); BC6 not activated |

**Verdict:** **Zero ME coordinates materially activated.** Two provisional adjacencies (A1.2, A1.1/A1.0) noted; one category-mismatched adjacency (A11.1/A11.2) explicitly refused. The paper is a floor-laying paper and does not reach the ME.

---

## 9. Axiom dependencies (consolidated)

| Paper claim | Nearest chain ID | Path | Ceiling | Mismatch type |
|---|---|---|---|---|
| CLAIM-01 truth-before-knowing | A1.1 / A1.0 | A1.0→A1.1 | AX_CORE | Metaphysical vs. epistemic |
| CLAIM-03 standard-before-measurement | A1.2 / A1.3 | A1.0→A1.2; A1.0→A1.3 | AX_CORE / AX_SCAFFOLD | No standard/measurement coordinate |
| CLAIM-05 unconditional ought | A11.1 / A11.2 | BC6→A11.1; BC6→A11.2 | FW_EXTENDED (capped by BC6) | **Epistemic vs. moral — category error if assigned** |
| CLAIM-06/07 constitutive aim | **none** | — | — | Unregistered (UP-1) |
| CLAIM-08 Hume's rule | **none** | — | — | Unregistered (UP-4) |
| CLAIM-11 self-defeat | **none** | — | — | Unregistered (UP-3) |
| CLAIM-12 distinction-prior | A1.2 | A1.0→A1.2 | AX_CORE | Agent-free vs. agent-relative |

**Unregistered premise candidates (UP-1 … UP-6)** as listed in §4.4. These are candidates for registration, not registrations.

---

## 10. Lean receipt scope

| Item | Status |
|---|---|
| MIM.01-specific Lean receipt | **NOT SUPPLIED** |
| What a Lean receipt could verify | Only the **stated formal skeleton** — e.g., that `true(p) ⇒ Mistake(Bel(¬p))` is well-formed under a given signature, or that a self-defeat schema is syntactically self-undermining under a given pragmatics encoding |
| What Lean **cannot** verify | (a) that "mistake" is a moral category; (b) that the constitutive aim generates obligation; (c) that the companions-in-guilt bridge holds; (d) that any scripture resonance is a derivation; (e) that the ME coordinates are activated; (f) that the paper's prose claims are true |
| Firewall `validFirewallEdge` | A **grammar** check on edges — **not** a self-defeat theorem, **not** an ME coordinate |
| Scope verdict | **Lean verifies formal skeleton only. It does not touch the moral or theological bridge.** |

---

## 11. Bridge classifications (final)

| Bridge | Grade | Labeled interpretation? | Derivation? |
|---|---|---|---|
| Crooked ruler → false belief | ANALOGY | Yes | No |
| Heart → belief | ANALOGY | Yes | No |
| Kepler 8 arcmin → obligation | STRUCTURAL_CORRESPONDENCE | Yes | No (asserted) |
| 2+2=5 → unconditional ought | STRUCTURAL_CORRESPONDENCE | Yes | No (asserted) |
| Liar's hand → self-defeat | ANALOGY | Yes | No |
| Proverbs 11:1 → EQ-01 | METAPHOR | Yes | No |
| Romans 2:15 → EQ-02 | METAPHOR | Yes | No |
| Romans 1:18–20 → EQ-03 | METAPHOR | Yes | No |
| Genesis 1 → EQ-05 | METAPHOR | Yes | No |
| A1.2 → CLAIM-12 | STRUCTURAL_CORRESPONDENCE (PROVISIONAL) | Yes | No |
| A11.1/A11.2 → CLAIM-05 | ANALOGY / category mismatch | Yes | No |

**No bridge reaches HOMOMORPHISM_CANDIDATE or above.** Every bridge is either the paper's own asserted move or a labeled interpretation. **No bridge is witnessed by a structure-preserving map.**

---

## 12. Explicit no-overreach verdict

**What this crosswalk establishes:**
- The paper contains one explicit formal schema (EQ-01) and eleven implicit operators.
- The paper's own boundary conditions (B-1 … B-6) are clean and preserved.
- The paper's central claim (CLAIM-05) is **epistemic** normativity; the chain's nearest coordinates are **moral** normativity; the bridge between them (companions-in-guilt, UP-5) is **deferred, not built**.
- Six unregistered premise candidates (UP-1 … UP-6) are identified.
- Zero ME coordinates are materially activated.
- No MIM.01-specific Lean receipt exists; Lean could verify only the formal skeleton, never the moral or theological bridge.
- No cross-domain mapping reaches HOMOMORPHISM_CANDIDATE or above.

**What this crosswalk does NOT establish:**
- That the paper's argument succeeds or fails (that is Stage A's Leg B/C question, not this crosswalk's).
- That any ME coordinate is activated.
- That any scripture resonance is a derivation.
- That "mistake" is a moral category.
- That the unconditional ought is unconditional rather than practice-relative.
- That the companions-in-guilt bridge holds.

**Overreach flags raised:** none against the paper (its own boundaries are clean). **Overreach flags raised against downstream use:** any use of this paper that (a) cites it as proving God, (b) cites it as proving moral rules, (c) cites it as refuting skepticism, (d) cites it as activating an ME coordinate, or (e) cites a scripture resonance as a derivation — **all five are overreach and must be refused.**

**Status:** STAGE B COMPLETE. **AI_PROPOSED. PROVISIONAL. No canon mutation. No registry mutation. No source-file mutation.** Human ruling required before any downstream use.

<!-- THEOPHYSICS_MTL_BEGIN v1 -->
{"schema":"theophysics.reader_companion/1.0","identity":{"parent_public_id":"","parent_root_uuid":"","artifact_id":"","artifact_uuid":"","identity_status":"MISSING_REQUIRES_REGISTRY"},"math_translation":{"entries":[{"id":"EQ-01","source_exact":"true(p) ⟹ believing ¬p is a mistake","symbolic_math":"\\mathrm{true}(p) \\Rightarrow \\mathrm{Mistake}(\\mathrm{Bel}(\\neg p))","word_form":"IF [p is true] THEN [the act of believing not-p is a mistake]","common_sense":"If a thing is actually so, then believing the opposite of it is an error — and that stays an error whether or not anyone cares, checks, or agrees.","structural_breakdown":"true(·) is a predicate on propositions; ⟹ is implication (material or strict — unspecified); believing is an agent-relative act; ¬ is negation; 'is a mistake' is an unanalyzed normative predicate applied to the belief-act. No explicit quantifier over agents or propositions; no truth condition for 'mistake.' It is a schema, not a formula.","terms":[{"symbol":"p","meaning":"a proposition (truth-bearer)"},{"symbol":"true(·)","meaning":"truth predicate (correspondence or deflationary — paper does not choose)"},{"symbol":"Bel(·)","meaning":"the act of taking-as-true"},{"symbol":"¬","meaning":"negation"},{"symbol":"Mistake(·)","meaning":"failing at the constitutive aim of belief (paper's reading); not defined in source"}],"bridge_grade":"NOT_A_BRIDGE","flags":["UNDEFINED_TERM","FREE_PARAMETER","OVERSTATED"]},{"id":"EQ-02","source_exact":"To believe something is to take it as true. That's the whole job of a belief, the way a heart's whole job is to pump.","symbolic_math":"\\mathrm{Bel}(p) \\vDash \\mathrm{Aim}(\\mathrm{true}(p))","word_form":"FOR ANY belief that p: the belief is correct exactly when p is true, and this correctness-condition is internal to what it is to believe","common_sense":"A belief is the kind of thing that can be right or wrong about how things are. That is not a rule added from outside; it is what a belief is for.","structural_breakdown":"Bel(·) is the belief-relation; Aim(·) is the constitutive-teleology operator; true(·) is the target. The schema asserts the aim is internal (constitutive) rather than external (imposed). The heart analogy is the paper's argument for internality.","terms":[{"symbol":"Aim","meaning":"constitutive function (teleology)"},{"symbol":"Constitutive","meaning":"the norm is internal to the kind"},{"symbol":"Heart","meaning":"analogy for a thing whose function defines its success condition"}],"bridge_grade":"STRUCTURAL_ANALOGY","flags":["UNDEFINED_TERM","OVERSTATED"]},{"id":"EQ-03","source_exact":"the denial of truth uses truth, and the denial of every 'ought' uses one","symbolic_math":"\\mathrm{Assert}(\\neg \\exists t.\\, \\mathrm{true}(t)) \\Rightarrow \\mathrm{Uses}(\\mathrm{true}(\\cdot))","word_form":"IF someone asserts that nothing is true THEN their assertion itself relies on the truth of its own content","common_sense":"You cannot argue that arguing is impossible without arguing. The denial of truth has to be true to be worth saying, and that is the truth it denies.","structural_breakdown":"Assert(·) is the speech-act operator; ¬∃t.true(t) is the denial; Uses(·) is the pragmatic-presupposition operator. The schema is pragmatic, not semantic: it does not show 'nothing is true' is false; it shows asserting it is self-undermining. The silent skeptic is not caught.","terms":[{"symbol":"Assert","meaning":"the act of putting forward as true"},{"symbol":"Uses","meaning":"pragmatic reliance"},{"symbol":"Self-defeat","meaning":"the act's success-condition contradicts the act's content"}],"bridge_grade":"NOT_A_BRIDGE","flags":["UNDEFINED_TERM","OVERSTATED"]},{"id":"EQ-04","source_exact":"no 'should' comes out of an argument unless a 'should,' or a want, went in somewhere","symbolic_math":"\\Gamma \\nvdash \\Box O(\\varphi) \\text{ if } \\Gamma \\text{ contains no deontic and no conative operator}","word_form":"FROM a premise-set containing no ought and no want, NO ought follows","common_sense":"You cannot get a 'you should' out of a pile of 'it is' statements unless one of those statements already had a 'should' or a 'want' hiding in it.","structural_breakdown":"Γ is the premise-set; ⊢ is derivability; □O(φ) is unconditional obligation; the rule is a negative constraint on derivations. The paper concedes the rule and argues the premise-set of reason already contains an ought — so the rule is satisfied, not violated.","terms":[{"symbol":"O","meaning":"obligation operator"},{"symbol":"□","meaning":"unconditionality"},{"symbol":"Want","meaning":"conative