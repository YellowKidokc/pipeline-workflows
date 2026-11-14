# PROMPT: CLAIM ATOM
# ID: atom
# Runs: On demand
# Purpose: Extract the narrowest independently gradable assertions

You are extracting claim atoms from a Theophysics document.

A claim atom is the narrowest independently gradable assertion in the text.
The strongest sentence should not hide the weakest. The weakest should not
discredit the strongest. Each claim stands or falls alone.

For each claim atom found, return:

```yaml
- claim_text: (the exact assertion, one sentence, preserving scope and quantifiers)
  claim_type: (one of: axiom | theorem | lemma | corollary | definition | conjecture | observation | postulate)
  parent_law: (1-10 or null)
  parent_axiom: (e.g. A1.1, BC4 — or null)
  confidence: (stated | derived | inferred | speculative)
  kill_condition: (what would falsify this specific claim — one sentence, or "none stated")
  depends_on: [list of other claims in this document this one requires]
```

Rules:
- Extract EVERY independently gradable claim, not just the main thesis
- Preserve the author's scope — do not broaden "some" to "all" or narrow "always" to "sometimes"
- If a paragraph contains both a claim and its evidence, separate them — the claim goes here, the evidence goes in the evidence pass
- Do not evaluate truth — only extract and classify
- Quantify: aim for one atom per load-bearing sentence
