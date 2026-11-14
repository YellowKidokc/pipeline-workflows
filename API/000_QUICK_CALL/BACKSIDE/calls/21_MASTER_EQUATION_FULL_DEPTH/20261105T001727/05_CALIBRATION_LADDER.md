# STAGE: THREE-LEVEL CALIBRATION CLAIMS — FULL SPECIFICATION

**Audit posture:** hostile-but-fair. I will not accept the framework's own tier labels as evidence of tier placement. Each claim is placed by *what would actually have to be measured*, not by what the framework calls it. Where the framework's own documents conflict on a claim's status, I report the conflict rather than harmonize.

**Provenance discipline:** Every claim below is quoted or paraphrased from a named source file. Where I supply a protocol, baseline, or falsifier that the sources do *not* supply, I mark it **[AUDITOR-CONSTRUCTED]** — this is my specification, not the framework's, and it is not evidence for the framework.

---

## PRELIMINARY: WHAT THE SOURCES ACTUALLY CONTAIN (before I place anything)

Three source conflicts must be surfaced first, because they determine which claims are even *available* for calibration:

**Conflict 1 — The Master Equation has two incompatible canonical forms.**
- MA-00 (Source 1) gives: χ = ∭(G·M·E·S·T·K·R·Q·F·C) dx dy dt, with M_eff = (1+M)/2 and S_eff = e^(−ηS_prod), and a separate "Living Logos Cost" LLC = χ(t)(d/dt Σ)² − S_prod·χ(t).
- LLC v2 (Source 2) explicitly supersedes: L_LLC^v2 = K(x,t)·{Σ_{i=1..8}[χ_i(t)(1−W_i)²·Ḟ_i² − V_i(F_i,W_i)] + χ_10(t) − Γ_9(t)}, with **K moved outside the sum as substrate**, **Justice/Mercy absorbed into Q**, and **v1 recovered only as the W=0 limit**.
- Per the stated precedence rule (LLC v2 supersedes earlier LLC equations), **the MA-00 ten-variable product is not the current canonical object.** Any hard test must target the v2 Lagrangian, not the MA-00 product. The lossless packet (Source 3) preserves the *superseded* MA-00 form and is therefore **not a valid basis for a hard test** — it is a claim map of an obsolete equation.

**Conflict 2 — The lossless packet's own falsifier F1 is already partially triggered.**
Packet F1: "the variables cannot be defined consistently across the canonical equation corpus → equation weakens from governing structure to unstable symbolic framework." The K-vacancy question (LLC v2 "OPEN QUESTIONS," Q5) is an *admitted unresolved* variable-definition problem: "If K is the substrate wrapper, what occupies Law 6 / index-5 inside the sum?" The source itself flags this as awaiting "Three-AI sign-off before coding." **This is a live, acknowledged instability in the variable set.** It does not by itself satisfy F1 (the source proposes 5b as a resolution), but it means no hard test can be run against a *frozen* variable set until Q5 is closed.

**Conflict 3 — "Isomorphism" is asserted, not demonstrated.**
MA-00: "Not by analogy. By isomorphism." and "the mathematical structure must survive identically — same topology, same falloff, same boundary conditions, same conservation laws." No source file supplies a single worked isomorphism proof (a bijective morphism preserving operations, per Paper A §5.2). The claim is *stated* as the framework's core test but *no test has been executed in the supplied corpus.* This is the single most important fact for Stage placement: the framework's strongest claim is currently **uninstantiated**.

With those conflicts on the table, here are the three calibration claims.

---

## (A) HARD-TEST CLAIM — Formal/Numerical Verification Now

### A.1 Exact claim
> **A-CLAIM:** The LLC v2 Lagrangian, with all free-will couplings set to zero (W_i = 0 ∀i), all coherence weights set to a constant (χ_i = χ_0), native potentials replaced by the global −S·χ term, and χ_10 = Γ_9 = 0, reduces *algebraically and identically* to the v1 form L_LLC^v1 = K_0·χ(t)·[(Σ Ḟ_i)² − S].

**Source:** LLC v2, "REDUCTION TO v1 (CORRESPONDENCE PRINCIPLE)" — "v1 IS the W=0, single-potential, no-substrate-coupling limit of v2. No retraction needed."

### A.2 Why this belongs at the hard level
This is the *only* claim in the corpus that is (i) fully specified symbolically, (ii) closed under substitution, and (iii) checkable by a symbolic algebra system with no empirical input, no proxy, and no judgment call. It is a **correspondence-principle identity**, the same class of claim as "the relativistic kinetic energy reduces to ½mv² at low v." It is falsifiable by a single counterexample in a computer algebra system. It does **not** require the framework's metaphysics, does **not** require any measurement, and does **not** depend on the unresolved Q5 (because the reduction is defined *before* the K-vacancy is filled — K is pulled out as a constant in both forms).

**Critical caveat [AUDITOR-CONSTRUCTED]:** This claim is *narrow*. It tests internal algebraic consistency of the framework's own two versions. It is **not** a test of whether the framework describes reality. A PASS here establishes only that the framework is not self-contradictory at its reduction limit. The framework's own §11.4 rubric would call this "Tier 3–4 Math/Science" at best, not Tier 5.

### A.3 Protocol [AUDITOR-CONSTRUCTED]
1. Transcribe L_LLC^v2 and L_LLC^v1 into SymPy (or Mathematica) as symbolic expressions with declared symbol types (real scalars; F_i, W_i, χ_i, K, S as real functions of t).
2. Apply the substitution set {W_i → 0, χ_i → χ_0, V_i(F_i,W_i) → −S·χ, χ_10 → 0, Γ_9 → 0, K(x,t) → K_0}.
3. Symbolically simplify and test structural equality against L_LLC^v1.
4. **Independently** re-derive by hand and compare to the CAS output (guards against CAS simplification artifacts).
5. Record the exact expression tree before and after; a PASS requires term-by-term identity, not merely equal numerical value at sampled points.

### A.4 Data/artifacts needed
- The two equation strings (supplied: LLC v2 file; MA-00 file).
- A CAS (SymPy is sufficient and free).
- The **frozen** variable definitions — which requires Q5 to be closed first, *or* an explicit statement that the reduction is Q5-independent (I believe it is, but this must be verified, not assumed).

### A.5 Baseline and rival models
- **Baseline:** the reduction as *asserted* in LLC v2 prose (the null hypothesis is "the assertion is correct").
- **Rival 1:** the reduction fails because (1−W)² does not vanish cleanly when the potential term is also collapsed — i.e., the cross-terms between the kinetic and potential pieces do not cancel as claimed.
- **Rival 2:** the reduction holds only if the sum index runs over the same 8 variables in both forms, but v1's "Σ Ḟ_i" is ambiguous about whether it sums 8 or 10 terms (MA-00 has 10 variables; v2 has 8 + 2 endpoints). **This ambiguity is a real risk and must be resolved before the test is meaningful.**

### A.6 Predicted result
PASS (identity holds) is the framework's prediction. My prior: **~70% PASS, ~30% FAIL-or-AMBIGUOUS**, because the index-count ambiguity (8 vs 10) is a genuine under-specification that a careful CAS transcription will expose. I am not confident enough to call it; this is exactly why it should be run.

### A.7 Falsifier
A single term in the simplified v2 expression that has no counterpart in v1 (or vice versa) after substitution → **A-CLAIM FAILS.** The framework's own "no retraction needed" claim is then false and must be retracted or the reduction re-derived.

### A.8 Uncertainty
Low *conceptual* uncertainty (the claim is crisp); moderate *execution* uncertainty (index ambiguity, CAS transcription). Confidence in the *claim's truth*: ~70%. Confidence in the *test's decisiveness*: high, **conditional on Q5 being closed or the Q5-independence being proven.**

### A.9 Permitted verdict language
- PASS: "The v2→v1 reduction is algebraically verified under the stated substitution set. This establishes internal consistency of the framework's reduction limit. It does **not** establish that either form describes physical reality."
- FAIL: "The asserted reduction does not hold; LLC v2's 'no retraction needed' claim is falsified and must be withdrawn."
- **Forbidden:** "The Master Equation is validated," "the framework is proven," "isomorphism confirmed." None of these follow from an algebraic identity.

### A.10 Minimum viable experiment
One afternoon, one SymPy script, one hand-check. Cost: near zero. This is the cheapest possible test and it should be run *before* any of the framework's grander claims are discussed.

---

## (B) MIDDLE CLAIM — Operationalized Proxies and Empirical Model Comparison

### B.1 Exact claim
> **B-CLAIM:** The Lowe Methodology's dual-layer architecture (LOWE FACTS narrative + collapsible CLEAR-8 audit blocks) produces **lower rates of unflagged structural fallacy** in completed papers than a matched monolithic-prose control, *and* **lower reader friction** (time-to-thesis, comprehension accuracy) than a fully-inline audit format.

**Source:** Paper A §3.1 P1 (Error Catching) and P3 (Reader + Reviewer Symbiosis); §10.2 KC-1 (Uncaught Fallacy Test) and KC-3 (Viscosity Abandonment Test).

### B.2 Why this belongs at the middle level
This claim is **empirical but not laboratory-physical**. It requires:
- a **proxy** for "unflagged structural fallacy" (seeded-fallacy detection rate),
- a **proxy** for "reader friction" (time-to-thesis, comprehension quiz score),
- a **model comparison** (dual-layer vs. monolithic vs. inline-audit),
- and **human subjects** (authors and readers).

It cannot be settled by algebra (unlike A) and cannot be settled by pure abduction (unlike C). It is a **behavioral/psychometric claim** requiring operationalization. The framework itself acknowledges this: §4.2 "What is NOT available that would strengthen the claim: A multi-author blind controlled trial comparing error-detection rates of readers using LOWE FACTS + [!audit]- vs. standard peer-reviewed PDFs." **The framework names the exact missing experiment.** That is unusually honest and it is the correct level.

### B.3 Protocol [AUDITOR-CONSTRUCTED, informed by framework's own KC-1/KC-3]
**Design:** three-arm, blinded, within-subject where feasible.
- **Arm 1 (Dual-layer):** LOWE FACTS + collapsible audit blocks.
- **Arm 2 (Monolithic):** same content, all audit material inline, no collapsibles.
- **Arm 3 (Bare narrative):** LOWE FACTS only, audit blocks removed.

**Seeded-fallacy task (tests KC-1):** Construct N test papers (suggest N ≥ 12) each containing exactly one seeded structural fallacy drawn from a pre-registered taxonomy (equivocation, false base rate, analogy-as-proof, circular premise, unfalsifiable claim). Authors in each arm complete the paper through their assigned format. **Blinded raters** (not the authors) score whether the seeded fallacy was flagged. Primary outcome: **detection rate per arm.** KC-1 threshold: "≥1 seeded structural fallacy passes all gates undetected" → if the dual-layer arm's detection rate is not significantly higher than Arm 3, KC-1 is met and the methodology's error-catching claim fails.

**Reader-friction task (tests P3):** Independent readers (suggest N ≥ 30 per arm) read a fixed completed paper in each format. Outcomes: (i) time-to-correct-thesis-statement, (ii) comprehension quiz accuracy, (iii) self-reported cognitive load (NASA-TLX or equivalent). P3 predicts Arm 1 beats Arm 2 on all three and matches Arm 3 on comprehension while beating it on auditability.

**Viscosity-abandonment task (tests KC-3):** Track gate-omission rate across ≥10 consecutive papers by the same author. KC-3 threshold: >30% omission → methodology's practicality claim fails.

### B.4 Data/artifacts needed
- Pre-registered fallacy taxonomy and seeded papers (must be built; not in corpus).
- IRB or equivalent ethics review for human subjects.
- Blinded raters with inter-rater reliability reported (κ).
- A power analysis (the framework supplies none; **[AUDITOR-CONSTRUCTED]** — suggest power ≥ 0.8 for a medium effect, which for a 3-arm design at α=0.05 implies roughly 60–80 authors total, a non-trivial but feasible study).
- The framework's own KC-1/KC-3 thresholds as pre-registered endpoints.

### B.5 Baseline and rival models
- **Baseline (null):** format has no effect on fallacy detection or comprehension; differences are noise.
- **Rival 1 (author-talent confound):** detection rate is driven by author domain skill, not format. *Control:* randomize authors across arms; measure baseline skill; include as covariate. (The framework itself flags this in §7.2 "Alternative Causal Explanations Not Ruled Out.")
- **Rival 2 (rigor-theater confound):** the dual-layer format *looks* more rigorous and inflates rater confidence without improving actual detection. *Control:* raters score against a ground-truth key, not against perceived rigor; blind raters to arm.
- **Rival 3 (novelty effect):** any new format outperforms familiar ones transiently. *Control:* include a washout period and a second measurement wave.

### B.6 Predicted result
Framework predicts Arm 1 > Arm 2 and Arm 1 > Arm 3 on detection; Arm 1 ≈ Arm 3 on comprehension, Arm 1 > Arm 2 on comprehension. My prior: **detection effect likely real but modest (perhaps 10–20 percentage points over Arm 3); comprehension effect uncertain and possibly null or negative** (collapsibles may *reduce* engagement with audit material for non-specialist readers). I would not be surprised by a partial FAIL on the comprehension arm.

### B.7 Falsifier
- KC-1 met (dual-layer detection not significantly > bare narrative) → error-catching claim fails.
- KC-3 met (>30% gate omission across 10 papers) → practicality claim fails.
- Arm 1 comprehension *worse* than Arm 3 → the "reader + reviewer symbiosis" claim (P3) fails on its reader half.

### B.8 Uncertainty
Moderate-to-high. Effect sizes unknown; the framework supplies no pilot data. Confidence that *some* detection benefit exists: ~60%. Confidence that the full P3 symbiosis claim survives: ~40%. This is a genuinely open empirical question and the framework is right to flag it as the missing experiment.

### B.9 Permitted verdict language
- "Empirically supported at [effect size, CI] in [population], under [design]."
- "KC-1 met / not met."
- **Forbidden:** "proven," "validated," "the methodology works" (unqualified). The framework's own §11.1 "88% confidence" is a *self-grade* and is not admissible as evidence here — per the audit protocol, self-grades are not independent validation.

### B.10 Minimum viable experiment
A single-site, 3-arm, N≈60-author seeded-fallacy study with blinded raters and a pre-registered KC-1 endpoint. Cost: moderate (IRB + rater time + participant compensation). This is the **minimum** that could move the claim from "asserted" to "empirically supported."

---

## (C) BOUNDARY CLAIM — Barely Directly Testable; Abductive/Theological Assessment

### C.1 Exact claim
> **C-CLAIM:** The ten-variable structure of χ, read purely as physics, "describes a rescue architecture" such that "entropy will be overcome, collapse will be reversed, coherence will be restored" — and this is "not by analogy. By isomorphism" with the theological narrative of salvation.

**Source:** MA-00, "The Salvation Equation" and "Isomorphism Falsification Criterion."

### C.2 Why this belongs at the boundary level
This claim is **not directly testable** for three independent reasons, each of which the sources themselves supply:

1. **The target is a narrative structure, not a measurable quantity.** "Salvation" is not operationalized anywhere in the corpus as a measurable variable. There is no unit, no instrument, no dataset. Contrast with A (algebraic identity) and B (detection rate) — both have defined outcomes. C does not.

2. **The isomorphism is asserted but never instantiated.** MA-00 demands "same topology, same falloff, same boundary conditions, same conservation laws" — but **no source file contains a single worked isomorphism proof.** The claim is a *program*, not a *result*. Until at least one variable pair (e.g., G↔Grace) is shown to preserve a specific operator (e.g., 1/r² falloff) under a specific mapping, the "isomorphism" is a promissory note.

3. **The Time Wall makes the system deliberately incomplete.** MA-00: "If the Time equation could be closed, the system would become fully deterministic... The incompleteness of T is structurally identical to Gödel's incompleteness." This is a **self-imposed unfalsifiability clause** for the T variable — the framework explicitly says completing T would destroy the architecture. That is a legitimate design choice *if* flagged as such, but it means the T-component of C is **not falsifiable by construction.** Per Paper A's own §1.3 property 15 (Falsifiability Demarcation), this component is non-scientific in the Popperian sense and must be assessed abductively/theologically, not empirically.

**This is the correct level for C, and the framework's own methodology (Paper A §3 routing rule 3) mandates it:** non-deductive inference caps the verdict at "Empirically/Abductively Supported," never "proven."

### C.3 Protocol [AUDITOR-CONSTRUCTED — abductive/theological, not experimental]
Because C is not directly testable, the protocol is **inference to best explanation** with explicit rival comparison, not measurement:

1. **Instantiate one isomorphism.** Pick the single most tractable pair — G↔Grace is the framework's own example ("if grace doesn't curve spacetime the way mass-energy does... the whole framework fails"). Write the explicit mapping f: {Grace dynamics} → {gravity dynamics}, state which operator is preserved (e.g., inverse-square falloff, geodesic deviation), and check whether the theological source text actually constrains the mapped quantity in the way the physics operator requires. **This is a textual/formal exercise, not an experiment.**
2. **Compare explanatory scope.** Does the isomorphism explain more of the theological corpus than (a) pure metaphor, (b) pure analogy, (c) a rival structural account (e.g., process theology, or a non-theistic systems account)? Use abductive criteria: scope, simplicity, consilience, fertility (novel predictions).
3. **Test the one falsifiable sub-claim.** MA-00's "Isomorphism Falsification Criterion" is itself falsifiable at the *meta* level: if no variable pair can be shown to preserve any operator, the isomorphism claim fails. This is checkable by attempting step 1 and reporting failure.
4. **Theological adjudication.** Submit the result to the framework's own theological objection vector (Paper A §10.1 attack 12) and to an outside theologian. This is *not* empirical validation; it is coherence-checking against a tradition.

### C.4 Data/artifacts needed
- The primary theological texts (Scripture, per MA-00's citations) and the primary physics texts (for the operators being mapped).
- A worked isomorphism table (does not exist in corpus; must be built).
- An outside-field theologian and an outside-field physicist as adversarial reviewers (Paper A's `07_DEFENSE_RECORD`).
- **Explicit acknowledgment that no measurement is possible** — the artifact is an *argument*, not a dataset.

### C.5 Baseline and rival models
- **Baseline (metaphor):** the physics-theology link is poetic analogy with zero predictive constraint. (This is the framework's own "Analogy" category, Paper A §5.2.)
- **Rival 1 (category error):** the link is illegitimate because physics operators and theological predicates are not the same kind of object (Paper A §10.1 attack 2 — the framework concedes this would be fatal *if* no operator is preserved).
- **Rival 2 (rival structural theology):** a different theological system (e.g., process theology) provides a *better* abductive fit to the same physics structure. If so, the framework's isomorphism is not uniquely supported.
- **Rival 3 (Gödel escape hatch):** the Time Wall is doing illegitimate work — it immunizes T from testing while claiming structural depth. This must be addressed, not waved away.

### C.6 Predicted result
The framework predicts the isomorphism holds and generates novel predictions (MA-00: "the equation *saves*"). My prior: **the G↔Grace instantiation will likely succeed as a *formal analogy* (shared inverse-square structure) but will likely fail as a *predictive isomorphism*** (no novel, falsifiable prediction in the theological domain that differs from what the theology already asserts). If so, the correct verdict is "Analogy, not Isomorphism" — which is exactly what Paper A's `/PROBE` gate is supposed to force. **The framework's own gate, applied honestly, probably downgrades its own strongest claim.** That is the test.

### C.7 Falsifier
- No variable pair can be shown to preserve any operator under an explicit mapping → **C-CLAIM FAILS** (isomorphism claim collapses to analogy).
- A rival structural theology fits the same physics structure better → C-CLAIM is **underdetermined**, not supported.
- The Time Wall is shown to be an ad hoc immunization rather than a structural necessity → the T-component is **unfalsifiable by construction** and must be reclassified as theological, not physical.

### C.8 Uncertainty
High. This is the framework's most ambitious and least specified claim. Confidence that *some* formal analogy exists: ~75%. Confidence that a *predictive isomorphism* (novel falsifiable prediction) exists: ~20%. Confidence that the full "salvation equation" claim survives abductive comparison with rivals: ~15–25%. These are honest priors, not measurements.

### C.9 Permitted verdict language
- "Abductively supported as the best available explanation among [rivals], at [stated confidence], pending [specific instantiation]."
- "Formal analogy established; predictive isomorphism not established."
- "Underdetermined relative to rival [X]."
- **Forbidden:** "proven," "isomorphic" (unqualified), "the equation saves," "validated by physics." The framework's own MA-00 language ("Not by analogy. By isomorphism.") is **not permitted** until a worked isomorphism exists — it is currently an assertion, and the audit protocol forbids treating an assertion as a result.

### C.10 Minimum viable experiment
There is **no experiment.** The minimum viable *artifact* is a single worked isomorphism table for one variable pair (G↔Grace), with explicit operator, explicit mapping, explicit preserved constraint, and explicit novel prediction — submitted to one outside physicist and one outside theologian. If that table cannot be built, C-CLAIM fails at the instantiation step and the framework must downgrade its own language from "isomorphism" to "analogy." **This is the cheapest possible test of the framework's strongest claim, and it has not been done in any supplied source.**

---

## STAGE VERDICT: DOES THE METHODOLOGY CHANGE ITS EPISTEMIC STANDARD ACROSS LEVELS?

**This is the actual question of the stage, and it must be answered separately from whether the three claims are true.**

**Finding 1 — The methodology *prescribes* level-appropriate standards, and the prescription is correct.**
Paper A §3 routing rule 3 explicitly caps non-deductive inference at "Empirically/Abductively Supported," never "proven." §5.2 distinguishes Analogy from Isomorphism. §9 `/PROBE` forces classification. §11.4 has separate rigor rubrics for Math/Science vs. Philosophy/Theology. **On paper, the methodology does change its standard across levels, and it does so in the right direction.** This is a genuine strength and I will not undersell it.

**Finding 2 — The methodology *fails to apply its own standard* to its flagship claim.**
MA-00 says "Not by analogy. By isomorphism." — a Tier-5-strength assertion — while supplying **zero worked isomorphisms.** Under Paper A's own §3 rule 3 and §9 `/PROBE`, this claim is capped at "Abductively Supported" until instantiated. **The framework violates its own routing rule at its most important claim.** This is not a minor inconsistency; it is the exact failure mode the methodology was built to prevent (analogy-smuggling), occurring in the methodology's own master document.

**Finding 3 — The lossless packet is honest about this; the master equation is not.**
The packet's F1/F2 falsifiers correctly identify variable-instability and operator-preservation failure as the framework's stress points, and it labels canonical status "provisional." MA-00 does not. **The packet is more epistemically disciplined than the source it summarizes.** This is worth noting because it shows the methodology *can* be applied correctly — it just wasn't, in MA-00.

**Finding 4 — The three-level structure is real, but the framework's self-assigned levels are miscalibrated.**
- A-CLAIM (v2→v1 reduction) is genuinely hard-testable and should be run **now** — it is cheap and decisive.
- B-CLAIM (methodology efficacy) is genuinely middle-level and the framework correctly names the missing experiment — but has not run it, and its "88% confidence" self-grade is inadmissible.
- C-CLAIM (salvation equation) is genuinely boundary-level and the framework **incorrectly presents it as the strongest claim** ("the framework's strongest claim and its most falsifiable"). It is the *least* falsifiable claim in the corpus. The framework has inverted its own epistemic hierarchy: it leads with its weakest-evidence claim and buries its strongest-evidence claim (the algebraic reduction) in a subordinate file.

**Stage verdict on the methodology's level-switching:** **NARROW PASS on prescription, FAIL on application.** The methodology *knows* how to change standards across levels and *says so correctly*. It does not *do so* in its own master documents, where the boundary claim is asserted at hard-claim strength and the hard claim is under-tested. The methodology is a good ruler that its author is not yet using on himself.

**What would move this to a full PASS:** (i) run A-CLAIM and report the result honestly, including failure; (ii) build the single G↔Grace isomorphism table and let `/PROBE` classify it — accepting "Analogy" if that is the honest verdict; (iii) downgrade MA-00's "Not by analogy. By isomorphism." to "Proposed isomorphism, pending instantiation" until (ii) is done; (iv) replace the "88% confidence" self-grade with the B-CLAIM experiment or with an explicit "no independent estimate available."

**What would make it FAIL:** if A-CLAIM fails and the framework retains "no retraction needed"; if the G↔Grace table cannot be built and the framework retains "isomorphism"; if the B-CLAIM experiment is run and KC-1 is met but the methodology is retained unchanged.

---

## PROVENANCE SUMMARY (every important finding traced)

| Finding | Source | Status |
|---|---|---|
| v2 supersedes MA-00 product | LLC v2 header + precedence rule | Source fact |
| K-vacancy unresolved (Q5) | LLC v2 "OPEN QUESTIONS" | Source fact (admitted) |
| "Not by analogy. By isomorphism." | MA-00 "Salvation Equation" | Source assertion, uninstantiated |
| No worked isomorphism in corpus | Absence across all three sources | Auditor observation (negative) |
| Time Wall = self-imposed unfalsifiability | MA-00 "The Time Wall" | Source fact (admitted) |
| B-CLAIM missing experiment named | Paper A §4.2 | Source fact |
| KC-1/KC-3 thresholds | Paper A §10.2 | Source fact |
| "88% confidence" | Paper A §11.1 | Self-grade — **inadmissible as evidence** |
| Packet more disciplined than MA-00 | Packet F1/F2 vs. MA-00 | Auditor comparison |
| Level-inversion (weakest claim presented as strongest) | MA-00 vs. LLC v2 file placement | Auditor inference |
| All protocols, baselines, power analyses, priors | — | **[AUDITOR-CONSTRUCTED]** — not framework evidence |

**No measurements, citations, compilation receipts, or formal results have been invented. The A-CLAIM test has not been run; I predict its outcome but do not report it as a result. The B-CLAIM experiment has not been run; I specify it but do not report data. The C-CLAIM isomorphism table does not exist in the corpus; I specify what it would require but do not supply it as if it were the framework's.**
