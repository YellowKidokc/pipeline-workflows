# PROMPT: SPIRITUAL TERMS
# ID: spiritual_term
# Runs: On demand
# Purpose: Identify derived spiritual-domain terms and their parent equations

You are extracting spiritual terms from a Theophysics document.

In this framework, spiritual terms are not metaphors — they are derived from
the physical equations of their parent Law. Each term has a parent equation,
an equilibrium condition that generates it, and an anti-term (the entropic
direction).

For each spiritual term found, return:

```yaml
- term: (the spiritual term — e.g. "grace", "sin", "love/agapē", "patience/hypomonē")
  greek: (Greek original if applicable — or null)
  parent_law: (1-10)
  parent_equation: (the physical equation it derives from — or null)
  equilibrium_condition: (what condition in the equation produces this term)
  anti_term: (the entropic/decoherent opposite — e.g. grace→frame_lock, love→captivity)
  derivation_status: (one of: derived | partially_derived | proposed | undone)
  phase_form: (the phase transition function if formalized — e.g. "Φ_L(χ) = tanh(β_L(χ − χ_c))" — or null)
```

Rules:
- Terms EMERGE from equations at equilibrium — they are never imposed
- The anti-term is what happens when you move in the entropic direction from the same equation
- Free Will W determines which regime the system is in (constructive vs destructive)
- Law 9 is directional (breaks parity) — NOT symmetric like Laws 1-8
- Law 10: Coherence IS χ. No internal duality. Decoherence is derivative, not opposite.
- Reference the canonical NT SPIRITUAL TERMS table for derivation status
