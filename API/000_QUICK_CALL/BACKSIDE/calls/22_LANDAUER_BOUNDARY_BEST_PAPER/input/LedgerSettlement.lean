import Mathlib.Data.Fintype.Card

/-!
# Ledger settlement: erase vs settle vs waive (Landauer Boundary crew, Opus 5.5)

Structural facts about these definitions ONLY. Nothing here proves anything about
God, morality, atonement, or physics. Interpretations live in the crew paper,
not in the proofs.

* `wipe`   : reset history and debt to standard values (many-to-one = Landauer class)
* `waive`  : clear the debt, keep history, keep NO receipt
* `settle` : clear the debt, keep history, keep a receipt of the prior debt
-/

namespace LandauerBoundary

structure Ledger (H D : Type) where
  history : H
  debt    : D
deriving DecidableEq

structure Settled (H D : Type) where
  history : H
  debt    : D
  receipt : D
deriving DecidableEq

variable {H D : Type}

def wipe (h₀ : H) (d₀ : D) (_ : Ledger H D) : Ledger H D := ⟨h₀, d₀⟩

def waive (d₀ : D) (l : Ledger H D) : Ledger H D := ⟨l.history, d₀⟩

def settle (d₀ : D) (l : Ledger H D) : Settled H D := ⟨l.history, d₀, l.debt⟩

/-- Wiping merges any two distinct ledgers: it is not injective (it forgets). -/
theorem wipe_not_injective (h₀ : H) (d₀ : D) (a b : Ledger H D) (hab : a ≠ b) :
    ¬ Function.Injective (wipe h₀ d₀) :=
  fun hinj => hab (hinj rfl)

/-- Waiving without a receipt merges ledgers that differed only in their debt. -/
theorem waive_loses_debt (d₀ : D) (h : H) (d₁ d₂ : D) (hne : d₁ ≠ d₂) :
    waive d₀ (⟨h, d₁⟩ : Ledger H D) = waive d₀ ⟨h, d₂⟩ ∧
      (⟨h, d₁⟩ : Ledger H D) ≠ ⟨h, d₂⟩ := by
  refine ⟨rfl, ?_⟩
  intro heq
  exact hne (congrArg Ledger.debt heq)

/-- Settling with a receipt is injective: the prior ledger is recoverable. -/
theorem settle_injective (d₀ : D) : Function.Injective (settle (H := H) d₀) := by
  intro a b h
  cases a with
  | mk ha da =>
    cases b with
    | mk hb db =>
      simp only [settle, Settled.mk.injEq] at h
      obtain ⟨h1, -, h3⟩ := h
      subst h1; subst h3; rfl

/-- Settlement never alters history. -/
theorem settle_preserves_history (d₀ : D) (l : Ledger H D) :
    (settle d₀ l).history = l.history := rfl

/-- Settlement clears the outstanding debt. -/
theorem settle_clears_debt (d₀ : D) (l : Ledger H D) :
    (settle d₀ l).debt = d₀ := rfl

/-- The receipt is the prior debt: an audit can reconstruct the original ledger. -/
theorem settle_audit (d₀ : D) (l : Ledger H D) :
    (⟨(settle d₀ l).history, (settle d₀ l).receipt⟩ : Ledger H D) = l := rfl

/-- Finite memory forces erasure: if more distinct receipts must be kept than the
memory has states, no storage map keeps them all distinguishable. (Pigeonhole.) -/
theorem finite_memory_forces_erasure {S M : Type} [Fintype S] [Fintype M]
    (hlt : Fintype.card M < Fintype.card S) (store : S → M) :
    ¬ Function.Injective store := by
  intro hinj
  exact absurd (Fintype.card_le_of_injective store hinj) (Nat.not_le.mpr hlt)

/-- Concrete form: n memory slots cannot hold n+1 distinct receipts. -/
theorem slots_cannot_hold (n : ℕ) (store : Fin (n + 1) → Fin n) :
    ¬ Function.Injective store :=
  finite_memory_forces_erasure (by simp) store

end LandauerBoundary
