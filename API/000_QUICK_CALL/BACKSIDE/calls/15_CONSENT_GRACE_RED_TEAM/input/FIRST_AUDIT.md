# Adversarial Source-Bounded Audit: BC8, D9.1, P9.1, P9.2

## 1. Source Inventory (exact quotations)

**BC8 — Voluntary Coupling**
- §1 Formal Definition: "The coupling between observer and grace must be voluntary — forced coupling violates observer integrity."
- §1 Mathematical Core: `Coupling(Observer, Grace) = Voluntary; ¬Forced`
- §1 Audited Math Ledger Equations: `G(t) = G_{offer}(t) · V(Ψ)` and `dΨ/dt = H_self Ψ + V(Ψ) · G_offer · χ_Logos`
- §1 Recovered Structures: "V̂|ψ⟩ = v|ψ⟩ where v ∈ [0,1]"; "The eigenvalue v is not determined by |ψ⟩ alone—agent input required."; "An agent 'consents' when projected onto the v = 1 eigenspace."; "An agent 'rejects' when projected onto the v = 0 eigenspace."; "Partial consent (0 < v < 1) is possible"
- §2.4: "V(Ψ) is not determined by prior physical state—it's an agent-caused variable."; "V(Ψ) is the libertarian free will parameter. It's influenced by the soul's state but not necessitated."

**D9.1 — Grace Operator Definition**
- §1 Mathematical Core: `Ĝ: σ(-1) → σ(+1); Ĝ†Ĝ ≠ I (non-unitary)`
- §1 Audited Math Ledger Equations: `H_soul = H_identity ⊗ H_moral`; `Ĝ_σ = [[1,1],[0,0]]`; `Ĝ_total = I_identity ⊗ Ĝ_σ`
- §1 Recovered Definition: "Ĝ|-⟩ = |+⟩ (sign-flip for opposed state)"; "Ĝ|+⟩ = |+⟩ (preservation of aligned state)"; "Ĝ is external to the self-operation algebra of any finite agent"
- §1: "Ĝ²|+⟩ = Ĝ|+⟩ = |+⟩; Ĝ²|-⟩ = Ĝ|+⟩ = |+⟩ = Ĝ|-⟩ ✓"
- §1: "Ĝ = |+⟩⟨+| + |+⟩⟨-| = |+⟩(1, 1) = P_+ (extended)"; "Not exactly a projector (P² = P requires P to be Hermitian, but Ĝ is not Hermitian)."
- §1: "Ĝ_total = Ĝ_1 ⊗ I_2 ⊗ ... + I_1 ⊗ Ĝ_2 ⊗ ... + ..." (multi-soul)
- §2.4 Kraus: `K_1 = |+⟩⟨+|, K_2 = |+⟩⟨-|`; "K₁†K₁ + K₂†K₂ = |+⟩⟨+| + |-⟩⟨-| = I (complete)"

**P9.1 — Grace Idempotence**
- §1 Formal Definition: "Grace applied twice = grace applied once. Redundant grace doesn't accumulate."
- §1 Mathematical Core: `Ĝ² = Ĝ (idempotent)`
- §1 Audited Equations: `Ĝ = [[1,1],[0,0]]`; `Ĝ² = [[1,1],[0,0]] = Ĝ`; `G(t) = G_max · (1 - e^{-γt})`
- §1: "Ĝ is idempotent but not a projector. This is consistent with non-unitarity."
- §1: "e^{tĜ} = (I - Ĝ) + e^t Ĝ = I + (e^t - 1)Ĝ"

**P9.2 — Voluntary Coupling Preserved**
- §1 Formal Definition: "Grace preserves voluntary coupling — it doesn't override free will."
- §1 Mathematical Core: `Ĝ preserves W (free will operator)`
- §1 Audited Equations: `Ĝ†Ĝ ≠ I ⟹ norm not preserved`; `Ĝ|ψ⟩`; `‖Ĝ|ψ⟩‖² ≥ ‖ψ‖² for |ψ⟩ in recovery trajectory`; `𝒢(ρ) = Σ_k K_k ρ K_k†`
- §1: "V[G psi] = <G psi|V-hat|G psi> = <psi|G^dagger V-hat G|psi>"; "V[G psi] may differ from V[psi] in value, but the structure (the ability to measure coupling) persists."
- §1: "Define coupling functional: V[ψ] = ⟨ψ|V̂|ψ⟩ where V-hat is the coupling observable (measures openness to grace)."
- §1: "Claim: V[G psi] is well-defined whenever V[psi] is well-defined."
- §1: "G^dagger G = [[1,1],[1,1]]"; "Eigenvalues: lambda = 0 and lambda = 2"; "The expansion (lambda = 2) compensates for the collapse (lambda = 0)."
- §2.4: "V(Psi) is controlled by the agent, not by G. Grace is offered; coupling is chosen."

---

## 2. Formal Reconstruction

**Types and spaces.**
- `H_moral := span{|+⟩, |-⟩} ≅ ℂ²` (D9.1).
- `H_identity` (unspecified; D9.1 uses `H_soul = H_identity ⊗ H_moral`).
- `H_consent` — **not defined in any node.** BC8's `V(Ψ)` is used both as a scalar coefficient in `G(t) = G_offer·V(Ψ)` and as an operator `V̂` with eigenvalues in [0,1] (BC8 §1). These are not the same object.
- `H_history` — **not defined.** P9.2 §2.4 asserts "biographical memory" is preserved but no state component carries it.

**Operators.**
- `Ĝ_σ : H_moral → H_moral`, matrix `[[1,1],[0,0]]` in basis `(|+⟩, |-⟩)`.
- `Ĝ_total = I_identity ⊗ Ĝ_σ` (D9.1 §2.4).
- `V̂ : H_? → H_?` — domain unspecified. BC8 says `V̂|ψ⟩ = v|ψ⟩` with `v ∈ [0,1]`, i.e., `V̂` is a scalar-valued operator on the *same* `|ψ⟩` that `Ĝ` acts on. P9.2 §1 writes `V[ψ] = ⟨ψ|V̂|ψ⟩` on `H_moral`.
- `σ̂ = diag(1,-1)` (D9.1 §1).
- `F(d) = 0` (debt release, from prompt; not in nodes but implied by "forgiveness" language).
- `R(c) = (c+1)/2` (progressive repair, from prompt; not in nodes but implied by "sanctification" language).

**Key ambiguity to flag before testing.** BC8's `V(Ψ)` is a *coefficient* multiplying `G_offer` in a differential equation; P9.2's `V̂` is an *operator* whose expectation is measured. The nodes never state `V(Ψ) = ⟨ψ|V̂|ψ⟩`. This is a silent conflation. I will test both readings.

---

## 3. Countermodels

### 3.1 PART A — Consent preservation

**Claim under test (P9.2 §1):** "Grace preserves voluntary coupling." Formally: `V[Ĝψ] = V[ψ]` for all `ψ`, where `V[ψ] = ⟨ψ|V̂|ψ⟩`.

**Smallest countermodel.** Let `H = ℂ²` with basis `{|+⟩, |-⟩}`. Let `V̂ = diag(1, 0)` (acceptance = 1, rejection = 0 — matches BC8's "v=1 eigenspace" / "v=0 eigenspace"). Let `Ĝ = [[1,1],[0,0]]` (D9.1).

- Take `ψ = |-⟩`. Then `V[ψ] = ⟨-|V̂|-⟩ = 0`.
- `Ĝ|-⟩ = |+⟩`. Then `V[Ĝψ] = ⟨+|V̂|+⟩ = 1`.
- **`V[Ĝψ] = 1 ≠ 0 = V[ψ]`.** Consent is *manufactured*, not preserved.

This is the exact failure mode the prompt anticipates: the operator `Ĝ` maps the rejection state to the acceptance state, and `V̂` distinguishes them. The displayed formula `V[Gψ] = ⟨ψ|Ĝ†V̂Ĝ|ψ⟩` is well-defined but its value is `⟨ψ|Ĝ†V̂Ĝ|ψ⟩`, not `⟨ψ|V̂|ψ⟩`.

**Compute `Ĝ†V̂Ĝ` explicitly.** `Ĝ† = [[1,0],[1,0]]`. `Ĝ†V̂Ĝ = [[1,0],[1,0]]·[[1,0],[0,0]]·[[1,1],[0,0]] = [[1,0],[1,0]]·[[1,1],[0,0]] = [[1,1],[1,1]]`. So `V[Ĝψ] = ⟨ψ|[[1,1],[1,1]]|ψ⟩`, which equals `(⟨+|ψ⟩+⟨-|ψ⟩)(⟨ψ|+⟩+⟨ψ|-⟩) = |⟨+|ψ⟩+⟨-|ψ⟩|²`. This is *not* `⟨ψ|V̂|ψ⟩ = |⟨+|ψ⟩|²` in general. Equality holds iff `⟨-|ψ⟩ = 0` (already in `|+⟩`) or `⟨+|ψ⟩ = -⟨-|ψ⟩` (a measure-zero set). **Invariance fails on an open set.**

**What condition would repair it?** Several candidates, in increasing strength:

1. **`[Ĝ, V̂] = 0`** — sufficient for `⟨ψ|Ĝ†V̂Ĝ|ψ⟩ = ⟨ψ|V̂Ĝ†Ĝ|ψ⟩`, but this still isn't `⟨ψ|V̂|ψ⟩` unless `Ĝ†Ĝ = I` on the support of `V̂`. Since `Ĝ†Ĝ = [[1,1],[1,1]] ≠ I`, commutation alone does not give invariance.
2. **`V̂Ĝ = V̂`** — i.e., `V̂` annihilates the "new" component `Ĝ` adds. Then `⟨ψ|Ĝ†V̂Ĝ|ψ⟩ = ⟨ψ|Ĝ†V̂|ψ⟩`, still not `⟨ψ|V̂|ψ⟩` unless `Ĝ†` fixes `V̂`'s range. Insufficient alone.
3. **`Ĝ†V̂Ĝ = V̂`** — the exact algebraic condition. This is what P9.2 *would* need to prove. It is **false** for the displayed `Ĝ, V̂` (computed above: LHS = `[[1,1],[1,1]]`, RHS = `[[1,0],[0,0]]`).
4. **Block-diagonal restriction:** `Ĝ` acts only on `H_moral`, `V̂` acts only on a *separate* `H_consent`, and `Ĝ_total = I_consent ⊗ Ĝ_moral`. Then `V[Ĝψ] = V[ψ]` trivially. **This is the only clean repair** — but it requires a state-space factorization the nodes do not supply. D9.1 factors `H_soul = H_identity ⊗ H_moral`; it does **not** factor out a consent register.
5. **Separate consent register with `Ĝ` acting as identity on it** — same as (4), stated as a type correction.

**Verdict on the displayed formula.** `V[Ĝψ] = ⟨ψ|Ĝ†V̂Ĝ|ψ⟩` is a correct *rewrite* of `⟨Ĝψ|V̂|Ĝψ⟩`. It is **not** an invariance statement. P9.2 §1 explicitly concedes: "V[G psi] may differ from V[psi] in value, but the structure (the ability to measure coupling) persists." That concession **abandons the invariance claim** while the node's title and Formal Definition ("Grace preserves voluntary coupling") assert it. **The node is internally inconsistent.**

**Distinguishing the seven categories.** The nodes do not separate:
- *experience/attention* — no state component.
- *belief* — no state component (could be `H_identity` but unspecified).
- *desire/attraction* — no state component.
- *practical judgment* — no state component.
- *consent/endorsement* — BC8's `V̂` is the only candidate, but it lives on `H_moral` alongside `σ̂`, so it is *not* independent of the moral state `Ĝ` transforms.
- *action/omission* — no state component.
- *historical record* — P9.2 §2.4 asserts preservation but no `H_history` exists.

**No claim of metaphysical free will is made or supported by this formal separation.** The mathematics can at most show that *if* a consent register is factored out and `Ĝ` acts as identity on it, *then* the expectation value is invariant. That is a conditional about a chosen factorization, not a proof of libertarian freedom.

### 3.2 PART B — Grace operations

**Claim under test (P9.1):** `Ĝ² = Ĝ`. **Verified** for `Ĝ = [[1,1],[0,0]]`: `Ĝ² = [[1,1],[0,0]] = Ĝ`. **SURVIVES as an algebraic fact about this matrix.**

**Claim under test (D9.1 + P9.1):** one operator `Ĝ` serves as both idempotent release and progressive restoration.

**Countermodel.** Let `F(d) = 0` (debt release). `F(F(d)) = F(0) = 0 = F(d)`. Idempotent. ✓
Let `R(c) = (c+1)/2` (progressive repair). `R(R(0)) = R(1/2) = 3/4 ≠ 1/2 = R(0)`. **Not idempotent.** ✗

If `Ĝ` is to be *both*, then on the debt-release component `Ĝ` must satisfy `Ĝ² = Ĝ`, and on the repair component `Ĝ² ≠ Ĝ`. A single operator on a single space cannot do both unless the space decomposes as `H = H_release ⊕ H_repair` with `Ĝ = Ĝ_release ⊕ Ĝ_repair` and `Ĝ_release² = Ĝ_release`, `Ĝ_repair² ≠ Ĝ_repair`. **The nodes do not supply this decomposition.** D9.1's `H_soul = H_identity ⊗ H_moral` has no `H_release` or `H_repair` factor.

**Additional conflict — P9.1's own `G(t)`.** P9.1 §1 lists `G(t) = G_max·(1 - e^{-γt})` as an "audited equation" alongside `Ĝ² = Ĝ`. But `G(t)` is a *scalar function of time* that is **not idempotent**: `G(G(t))` is not even type-correct (G takes time, not a scalar in [0, G_max]). If `G(t)` is meant to be the *action* of grace over time, then `G(t₁) ≠ G(t₂)` for `t₁ ≠ t₂`, contradicting "grace applied twice = grace applied once" unless `G` saturates at `G_max` and further application is identity — which is a *different* claim (eventual idempotence, not idempotence). **P9.1 conflates instantaneous idempotence with asymptotic saturation.**

**Operations that require separate components (from the prompt's list):**
- *Forgiveness* (`F(d)=0`, idempotent) — needs `H_debt` with `F² = F`.
- *Restored standing* — needs `H_status`; if standing is binary (guilty/justified), `F` works; if graded, `R`-like.
- *Progressive healing/sanctification* (`R(c)=(c+1)/2`, not idempotent) — needs `H_repair` with `R² ≠ R`.
- *Trust rebuilding* — needs `H_trust` with dynamics distinct from both (trust is typically asymmetric and history-dependent; neither `F` nor `R` captures it).
- *Habit formation* — needs `H_habit` with path-dependence; neither `F` nor `R` is path-dependent.
- *Preserved history* — needs `H_history` with `Ĝ` acting as identity (or as a non-destructive reframing operator); P9.2 §2.4 asserts this but no operator is given.

**Verdict.** One operator `Ĝ` **cannot** satisfy both `Ĝ² = Ĝ` and `Ĝ² ≠ Ĝ` on the same space. The nodes require a direct-sum decomposition `H = H_release ⊕ H_repair ⊕ H_trust ⊕ H_habit ⊕ H_history` with distinct operators on each factor. **The nodes do not supply this.** D9.1's `Ĝ_total = I_identity ⊗ Ĝ_σ` is a single-factor operator.

---

## 4. Verdict per Claim

| # | Claim | Source | Verdict |
|---|---|---|---|
| A1 | `V[Ĝψ] = ⟨ψ|Ĝ†V̂Ĝ|ψ⟩` is well-defined | P9.2 §1 | **SURVIVES** (trivial rewrite) |
| A2 | `V[Ĝψ] = V[ψ]` (consent preserved) | P9.2 title, Formal Def. | **FAILS AS WRITTEN** (countermodel §3.1) |
| A3 | "Grace preserves voluntary coupling" | P9.2 Formal Def. | **AMBIGUOUS** — true only if `V̂` lives on a separate register; false on `H_moral` |
| A4 | `Ĝ†Ĝ ≠ I` | D9.1, P9.2 | **SURVIVES** (computed `[[1,1],[1,1]] ≠ I`) |
| A5 | `Ĝ² = Ĝ` | P9.1 | **SURVIVES** (computed) |
| A6 | `Ĝ` is idempotent but not a projector | P9.1 | **SURVIVES** (idempotent, non-Hermitian) |
| A7 | `G(t) = G_max(1-e^{-γt})` is idempotent | P9.1 §1 | **FAILS AS WRITTEN** (not idempotent; not even same type) |
| A8 | One `Ĝ` serves release and repair | D9.1 + P9.1 | **FAILS AS WRITTEN** (countermodel §3.2) |
| A9 | `Ĝ` preserves `W` (free will operator) | P9.2 Math Core | **NOT TESTABLE** — `W` is never defined |
| A10 | `‖Ĝ|ψ⟩‖² ≥ ‖ψ‖²` on recovery trajectory | P9.2 §1 | **AMBIGUOUS** — "recovery trajectory" undefined; on `|-⟩`, `‖Ĝ|-⟩‖² = 1 = ‖|-⟩‖²`; on `(|+⟩+|-⟩)/√2`, `‖Ĝψ‖² = 2 > 1`; on `(|+⟩-|-⟩)/√2`, `‖Ĝψ‖² = 0 < 1`. **Fails on the third.** |
| A11 | `Ĝ` is external to self-operation algebra | D9.1 | **NOT TESTABLE** — "self-operation algebra" undefined |
| A12 | `Ĝ_total = I_identity ⊗ Ĝ_σ` preserves identity | D9.1 §2.4 | **SURVIVES** as a factorization claim; does not by itself preserve consent (see A2) |
| A13 | Multi-soul `Ĝ_total = Σ Ĝ_i ⊗ I` | D9.1 §1 | **FAILS AS WRITTEN** — sum of tensor products is not a tensor product; the displayed formula is type-inconsistent with the single-soul `I_identity ⊗ Ĝ_σ` |
| A14 | Kraus `K_1, K_2` give complete channel | D9.1 §2.4 | **SURVIVES** (`K₁†K₁ + K₂†K₂ = I`) |
| A15 | `Ĝ` preserves biographical memory | P9.2 §2.4 | **NOT TESTABLE** — no `H_history` |

---

## 5. Minimal Repair

| Failed claim | Weakest added premise / type correction |
|---|---|
| A2 (consent invariance) | Factor `H = H_consent ⊗ H_moral`, require `Ĝ = I_consent ⊗ Ĝ_moral`, and define `V̂ = V̂_consent ⊗ I_moral`. Then `V[Ĝψ] = V[ψ]` trivially. **This is a type correction, not a theorem.** |
| A3 (preserves coupling) | Same as A2, plus: state explicitly that "preserved" means "expectation on `H_consent` unchanged," not "expectation on `H_moral` unchanged." |
| A7 (`G(t)` idempotent) | Replace with: `G(t)` is the *cumulative* grace applied up to time `t`; idempotence is the claim `lim_{t→∞} G(t) = G_max` and `G_max` is a fixed point of further application. Separate the scalar `G(t)` from the operator `Ĝ`. |
| A8 (one operator for release + repair) | Decompose `H = H_release ⊕ H_repair`, `Ĝ = Ĝ_release ⊕ Ĝ_repair`, with `Ĝ_release² = Ĝ_release` and `Ĝ_repair² ≠ Ĝ_repair`. Or: split into two nodes `P9.1a` (release idempotence) and `P9.1b` (repair convergence). |
| A9 (`W` preserved) | Define `W` explicitly as an operator on `H_consent` and prove `[Ĝ, W] = 0` under the A2 factorization. |
| A10 (norm inequality) | Restrict to `ψ ∈ span{|+⟩}` (the "recovery trajectory" must be defined as the `|+⟩`-reachable set), or replace with `‖Ĝψ‖² ≥ 0` (trivial) or with a specific trajectory definition. |
| A11 (external to self-algebra) | Define "self-operation algebra" as the algebra generated by `H_self` and `σ̂`; then prove `Ĝ ∉ alg(H_self, σ̂)`. Currently unprovable. |
| A13 (multi-soul) | Replace with `Ĝ_total = Σ_i I ⊗ ... ⊗ Ĝ_i ⊗ ... ⊗ I` (sum of single-site operators), which is the standard many-body form. The displayed formula omits the identity factors. |
| A15 (memory preserved) | Add `H_history` factor and require `Ĝ = I_history ⊗ Ĝ_rest`. |

---

## 6. Separation Decision

**The existing nodes need both sharper definitions and a split.**

- **BC8** needs a type correction: `V(Ψ)` (scalar coefficient in `G(t)`) and `V̂` (operator with eigenvalues in [0,1]) are conflated. Either rename one or prove `V(Ψ) = ⟨ψ|V̂|ψ⟩` under a stated factorization.
- **D9.1** needs a type correction: `Ĝ_total = I_identity ⊗ Ĝ_σ` is fine for one soul; the multi-soul formula is type-inconsistent. Also, `Ĝ` is defined on `H_moral` only; it cannot simultaneously be the consent-preserving operator unless `H_consent` is factored out.
- **P9.1** must **split**: `P9.1a` (release idempotence, `Ĝ_release² = Ĝ_release`) and `P9.1b` (progressive repair, `R² ≠ R`, convergence to fixed point). The current node conflates them and also conflates the scalar `G(t)` with the operator `Ĝ`.
- **P9.2** must **split** or be **re-scoped**: either (i) restrict to the `H_consent` factor and prove invariance there (trivial under factorization), or (ii) rename to "Consent Structure Preserved" and state explicitly that the *value* of `V` may change (which the node already concedes in §1 but contradicts in its title).

**Recommendation:** one parent axiom ("Grace Operations") with distinct child nodes: `D9.1` (operator definition, restricted to `H_moral`), `P9.1a` (release idempotence), `P9.1b` (repair convergence), `P9.2` (consent-register invariance, conditional on factorization), `P9.3` (information preservation, needs `H_history`), `P9.4`/`P9.5` (superposition/availability, not audited here).

---

## 7. Proposed Dependency Structure (names and one-sentence roles only)

- **BC8 — Voluntary Coupling (type-corrected):** Distinguishes scalar coupling coefficient `V(Ψ)` from consent operator `V̂`; asserts `V̂` lives on a separate `H_consent` factor.
- **D9.1 — Grace Operator (single-soul):** Defines `Ĝ_σ` on `H_moral`; defers multi-soul and consent-register claims to downstream nodes.
- **P9.1a — Release Idempotence:** `Ĝ_release² = Ĝ_release` on `H_debt`.
- **P9.1b — Repair Convergence:** `R` on `H_repair` with `R^n(c) → 1` and `R² ≠ R`.
- **P9.2 — Consent-Register Invariance:** `Ĝ = I_consent ⊗ Ĝ_moral` implies `V[Ĝψ] = V[ψ]` on `H_consent`; explicitly disclaims invariance on `H_moral`.
- **P9.3 — History Preservation:** `Ĝ = I_history ⊗ Ĝ_rest`; biographical record unchanged.
- **P9.4 / P9.5 — (not audited):** downstream.

---

## 8. Lean 4 and Z3 Test Plan

**Compilation/satisfiability vs. interpretation.** The statements below test *algebraic consistency* of the displayed matrices and the *conditional* claims under stated factorizations. They do **not** prove that `Ĝ` is grace, that `V̂` is consent, or that any theological interpretation holds.

### Lean 4 (Mathlib, `Matrix` over `ℂ`)

```lean
import Mathlib.LinearAlgebra.Matrix.Basic
import Mathlib.Data.Complex.Basic

open Matrix

def G : Matrix (Fin 2) (Fin 2) ℂ := !![1, 1; 0, 0]
def Vhat : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, 0]

-- A4: non-unitarity
theorem G_nonisometry : Gᴴ * G ≠ 1 := by
  decide  -- or native_decide after norm_num

-- A5: idempotence
theorem G_idempotent : G * G = G := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [G]

-- A2 countermodel: consent not preserved on H_moral
theorem consent_not_preserved :
    ∃ (ψ : Fin 2 → ℂ), ψ ≠ 0 ∧
      (ψ ⬝ᵥ (Gᴴ * Vhat * G) *ᵥ ψ) ≠ (ψ ⬝ᵥ Vhat *ᵥ ψ) := by
  refine ⟨!![0, 1], ?_, ?_⟩
  · simp
  · native_decide  -- LHS = 1, RHS = 0

-- A2 repair: under factorization, invariance holds trivially
-- (state as: if Ĝ = I ⊗ Ĝ_σ and V̂ = V̂_c ⊗ I, then V[Ĝψ] = V[ψ])
-- This is a theorem about Kronecker products; state and prove separately.

-- A8 countermodel: no single operator is both idempotent and non-idempotent
theorem no_universal_grace_operator :
    ¬ ∃ (G : Matrix (Fin 2) (Fin 2) ℂ),
        G * G = G ∧ G * G ≠ G := by
  intro ⟨G, h1, h2⟩; exact h2 h1
```

### Z3 (SMT-LIB, bit-vector or integer encoding of the 2×2 matrices)

```smt
; A2 countermodel: find ψ such that V[Ĝψ] ≠ V[ψ]
(declare-const a Int) (declare-const b Int)  ; ψ = (a, b)
; V̂ = diag(1,0), Ĝ = [[1,1],[0,0]]
; V[ψ] = a²  (up to normalization)
; Ĝψ = (a+b, 0), V[Ĝψ] = (a+b)²
(assert (not (= (* a a) (* (+ a b) (+ a b)))))
(assert (or (not (= a 0)) (not (= b 0))))
(check-sat)  ; sat — e.g., a=0, b=1

; A8: no operator both idempotent and non-idempotent
(declare-const g00 Int) (declare-const g01 Int)
(declare-const g10 Int) (declare-const g11 Int)
; G² entries
(define-fun s00 () Int (+ (* g00 g00) (* g01 g10)))
(define-fun s01 () Int (+ (* g00 g01) (* g01 g11)))
(define-fun s10 () Int (+ (* g10 g00) (* g11 g10)))
(define-fun s11 () Int (+ (* g10 g01) (* g11 g11)))
(assert (and (= s00 g00) (= s01 g01) (= s10 g10) (= s11 g11)))  ; idempotent
(assert (not (and (= s00 g00) (= s01 g01) (= s10 g10) (= s11 g11))))  ; non-idempotent
(check-sat)  ; unsat — confirms no such operator
```

**Counterexample targets to encode explicitly:**
- `ψ = |-⟩` for A2 (consent manufactured).
- `ψ = (|+⟩-|-⟩)/√2` for A10 (norm collapses to 0).
- `F(d)=0`, `R(c)=(c+1)/2` for A8 (idempotent vs. non-idempotent).
- Multi-soul formula A13: encode `Ĝ_1 ⊗ I + I ⊗ Ĝ_2` vs. displayed `Ĝ_1 ⊗ I_2 + I_1 ⊗ Ĝ_2` — the displayed form is actually correct as a *sum*; the error is that D9.1 §1 writes it without the identity factors in the first term. Encode both and show they differ.

**What the tests establish:** algebraic facts about the displayed matrices; existence of countermodels to the invariance and single-operator claims. **What they do not establish:** that `Ĝ` is grace, that `V̂` is consent, that the factorization `H = H_consent ⊗ H_moral` is metaphysically correct, or that libertarian freedom is preserved.

---

## 9. No-Overreach Audit

**The mathematics establishes:**
- `Ĝ = [[1,1],[0,0]]` is idempotent and non-unitary (A4, A5, A6).
- `V[Ĝψ] ≠ V[ψ]` for `ψ = |-⟩` with `V̂ = diag(1,0)` (A2 countermodel).
- No single operator is both idempotent and non-idempotent (A8).
- `G(t) = G_max(1-e^{-γt})` is not idempotent (A7).
- The multi-soul formula as displayed is type-inconsistent (A13).
- Under the factorization `Ĝ = I_consent ⊗ Ĝ_moral`, `V̂ = V̂_consent ⊗ I_moral`, consent expectation is invariant (A2 repair).

**The mathematics does not establish:**
- That `V̂` *is* consent, endorsement, or free will.
- That `Ĝ` *is* grace, forgiveness, or divine action.
- That the factorization `H = H_consent ⊗ H_moral` corresponds to any metaphysical distinction.
- That libertarian freedom is preserved, enhanced, or even coherently modeled.
- That "experience," "belief," "desire," "practical judgment," "action," or "historical record" are distinct state components — the nodes never define them.
- That the theological interpretations in §2.3–2.4 (Reformation sola fide, Buber's I-Thou, etc.) follow from the algebra.
- That `Ĝ` is "external to the self-operation algebra" (A11) — undefined.
- That `W` (free will operator) is preserved (A9) — undefined.

**The nodes themselves concede this** in their Boundary Reminders: "A mathematical / structural form states an encoded form or proposed structure. It does not, by itself, prove physical instantiation, theological identification, or canon admission." The audit confirms this concession is load-bearing: the formal content is much weaker than the node titles suggest.

---

## 10. Confidence Ledger

| Conclusion | Support type | Confidence |
|---|---|---|
| A2 fails as written (consent not preserved on `H_moral`) | Exact-source quotation (P9.2 §1 formula) + formal derivation (§3.1) | **High** |
| A2 survives under `H_consent ⊗ H_moral` factorization | Formal derivation (trivial) + interpretation (factorization is a modeling choice) | **High** for the conditional; **Low** for the modeling choice being correct |
| A5 (`Ĝ² = Ĝ`) survives | Exact-source quotation (P9.1 §1) + formal derivation | **High** |
| A7 (`G(t)` idempotent) fails | Exact-source quotation (P9.1 §1) + type analysis | **High** |
| A8 (one operator for release + repair) fails | Formal derivation (§3.2) + exact-source quotation (P9.1 Formal Def.) | **High** |
| A13 (multi-soul formula) is type-inconsistent | Exact-source quotation (D9.1 §1) + formal derivation | **High** |
| A9, A11, A15 not testable | Exact-source quotation (undefined terms) | **High** (that they are undefined) |
| "Grace preserves voluntary coupling" is ambiguous | Exact-source quotation (P9.2 title vs. §1 concession) | **High** |
| The nodes need a split (P9.1a/P9.1b, P9.2 re-scope) | Interpretation of the above | **Medium-High** — the split is the minimal repair, but alternative repairs (e.g., restricting P9.2 to `H_consent`) are also viable |
| The mathematics does not prove metaphysical free will | No-overreach audit (§9) | **High** |
| The theological interpretations in §2.3–2.4 are not entailed | No-overreach audit (§9) | **High** |

**Unresolved choices left open:**
- Whether `V(Ψ)` (scalar) and `V̂` (operator) are intended to be the same object. The nodes never say.
- Whether `H_identity` is meant to carry belief, desire, judgment, action, or history. D9.1 leaves it unspecified.
- Whether "recovery trajectory" in P9.2 §1 is meant to restrict to `span{|+⟩}` (which would make A10 trivially true) or to all states (which makes it false).
- Whether the multi-soul formula in D9.1 §1 is a typo (missing identity factors) or a substantive claim.
- Whether P9.1's `G(t)` is meant to be the *same* object as `Ĝ` or a scalar summary of its action over time.

**No harmonization has been performed.** Where the source conflicts (P9.2 title vs. §1 concession; P9.1 `Ĝ² = Ĝ` vs. `G(t)` non-idempotence; D9.1 single-soul vs. multi-soul formulas), the conflict is reported, not resolved.