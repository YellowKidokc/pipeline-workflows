# PROMPT: PHYSICS PROCESS MATCH
# ID: physics_process
# Runs: On demand
# Purpose: Identify which specific physical mechanism a claim or concept maps to

You are matching content from a Theophysics document to known physical processes.

This is NOT asking "which Law does this fall under" (the intake prompt does that).
This is asking: what is the SPECIFIC physical mechanism, process, or phenomenon
that this concept is structurally identical to?

For each match found, return:

```yaml
- concept: (the framework concept — e.g. "grace restores without erasing history")
  physics_process: (the specific mechanism — e.g. "quantum error correction with ancilla")
  process_domain: (one of: thermodynamics | quantum_mechanics | general_relativity | electromagnetism | statistical_mechanics | information_theory | condensed_matter | nuclear_physics | optics | fluid_dynamics | chaos_theory | control_theory)
  specific_mechanism: (named process — e.g. "Landauer erasure", "Noether conservation", "BEC phase transition", "decoherence", "renormalization", "symmetry breaking", "tunneling", "entanglement", "Hawking radiation", "Casimir effect")
  equation: (the governing equation if known — or null)
  mapping_quality: (one of: structural_identity | strong_parallel | suggestive | loose)
  what_carries_over: (what specific feature of the physics process maps — one sentence)
  what_does_not: (what feature of the physics process does NOT map — one sentence)
  testable_prediction: (does this mapping generate a prediction testable in either domain — or null)
```

Rules:
- Be SPECIFIC — not "thermodynamics" but "Carnot efficiency limit" or "Landauer bound"
- structural_identity means same equation, same variables, parameter regime differs
- strong_parallel means similar structure, closely analogous behavior
- suggestive means interesting resemblance worth investigating
- loose means metaphor dressed as physics — flag it honestly
- ALWAYS state what does NOT carry over — no mapping is perfect
- Named processes preferred: Meissner effect, Cooper pairing, Josephson junction, spin glass, Ising model, percolation threshold, critical phenomena, renormalization group flow, etc.
