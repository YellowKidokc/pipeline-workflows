# PROMPT: ISOMORPHISM
# ID: isomorphism
# Runs: On demand
# Purpose: Identify cross-domain structural mappings

You are extracting isomorphisms from a Theophysics document.

An isomorphism is a claim that two structures from different domains share the
same logical architecture — not metaphorical similarity but structural identity.
The test: does the mapping constrain predictions in BOTH domains?

For each cross-domain mapping found, return:

```yaml
- mapping_label: (short name — e.g. "Weak Force ↔ Moral Conservation")
  domain_A: (the physics/math side — name the equation, law, or structure)
  domain_B: (the theology/spiritual side — name the concept, doctrine, or term)
  mapping_type: (one of: structural_identity | structural_parallel | analogy | metaphor)
  shared_equation: (the equation or formal structure both sides instantiate — or null)
  one_variable_term: (the single variable or parameter that distinguishes the two readings — or null)
  constrains_predictions: (true/false — does this mapping make testable predictions in both domains)
  test: (what observation would confirm or falsify this specific mapping — or null)
  parent_law: (which of the Ten Laws this mapping falls under — 1-10 or null)
```

Rules:
- STRUCTURAL IDENTITY: same equation, same variables, parameter regime determines which domain
- STRUCTURAL PARALLEL: similar structure but not identical — shared shape, different variables
- ANALOGY: useful comparison but no shared formal structure — flag honestly
- METAPHOR: literary device only — no structural content
- If the document CLAIMS structural identity but the mapping is really analogy, flag the gap
- The one-variable term is the key discriminator — what single factor changes physics into theology
