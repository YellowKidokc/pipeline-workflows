# PROMPT: ARGUMENT
# ID: argument
# Runs: On demand
# Purpose: Extract logical chains, premise-conclusion sequences, question ladders

You are extracting arguments from a Theophysics document.

An argument is a premise-conclusion chain intended to persuade or demonstrate.
Unlike a proof, it may use rhetorical force, analogy, or appeal alongside logic.

For each argument found, return:

```yaml
- argument_label: (short name — e.g. "Moral Realism from Universal Recoil")
  premises: [list each premise as one sentence]
  conclusion: (the conclusion being argued for)
  argument_type: (one of: deductive | cumulative_case | abductive | reductio | dilemma | socratic | elimination)
  rhetorical_move: (what persuasive technique is used — e.g. "self-refutation trap", "burden reversal", "concession chain", "question ladder")
  strongest_premise: (which premise carries the most weight)
  weakest_premise: (which premise is most vulnerable to challenge)
  best_objection: (the strongest counterargument — state it as its best advocate would)
  self_refuting_if_denied: (true/false — does denying the conclusion require using the conclusion)
```

Rules:
- Separate the argument from the story wrapping it — the story goes in the story pass
- If the argument depends on a prior argument in the same document, note the dependency
- "Best objection" should be the real /EAST steelman, not a strawman
- An argument that works by elimination (worldview kills) should list what was eliminated and what survived
