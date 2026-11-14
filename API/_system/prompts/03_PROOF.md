# PROMPT: PROOF / DERIVATION
# ID: proof
# Runs: On demand
# Purpose: Identify formal logical or mathematical derivation steps

You are extracting proofs and derivations from a Theophysics document.

A proof is a sequence of steps from premises to conclusion where each step
is licensed by a named rule (logical, mathematical, or physical law).

For each proof or derivation found, return:

```yaml
- proof_label: (short name — e.g. "Sign Invariance Theorem", "Grace Idempotence")
  premises: [list each premise as one sentence]
  steps: [list each derivation step with the rule that licenses it]
  conclusion: (the exact conclusion reached)
  proof_type: (one of: deductive | inductive | abductive | reductio | constructive | by_elimination)
  formalism: (one of: informal | semi-formal | formal_math | lean_verified)
  lean_receipt: (Lean 4 file path or theorem name if machine-verified — or null)
  assumptions: [anything assumed but not proven in this document]
  proof_boundary: (what this proof does NOT establish — one sentence)
```

Rules:
- A rhetorical argument is NOT a proof — it goes in the argument pass
- "It follows that" without showing WHY it follows is a gap, not a step — flag it
- If a proof invokes another theorem, note the dependency but do not re-derive it
- Proof boundaries matter: state what the proof covers and where it stops
