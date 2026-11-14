# PROMPT: OBJECTION / KILL CONDITION
# ID: objection
# Runs: On demand
# Purpose: Extract falsification criteria, counterarguments, and honest blanks

You are extracting objections and kill conditions from a Theophysics document.

An objection is a counterargument. A kill condition is what would falsify a
specific claim. An honest blank is something the author acknowledges they
cannot yet answer. All three are audit-layer material.

For each item found, return:

```yaml
- label: (short name — e.g. "Problem of Evil", "BC4 Trinity derivation gap")
  type: (one of: objection | kill_condition | honest_blank | steelman)
  target_claim: (which claim or axiom this challenges — quote it or use its ID)
  stated_by: (who raised this — "author", "opponent", "reviewer", or a name)
  strength: (how strong is this challenge — weak | moderate | serious | structural)
  blast_radius: (one of: INERT | LOCAL | STRUCTURAL — per the standing rule)
  current_response: (how the document addresses this — one sentence, or "unaddressed")
  resolution_status: (one of: resolved | partially_addressed | open | unaddressed)
```

Rules:
- blast_radius INERT: true but nothing rests on it
- blast_radius LOCAL: fix it, nothing downstream moves
- blast_radius STRUCTURAL: named things above it fall — only this level is an interrupt
- A steelman is the BEST version of the objection — stated as its best advocate would
- Honest blanks are valuable, not failures — tag them with respect
- If the document claims to resolve an objection, check whether the resolution actually works
