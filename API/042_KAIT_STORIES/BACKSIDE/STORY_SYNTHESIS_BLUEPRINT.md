# Four-lens story synthesis blueprint

## Purpose

This station should compare a small number of genuinely different storytelling lenses, then let a director synthesize one coherent rewrite. It should not average creator voices or make the paper sound like a collage.

The working cap is four primary lenses:

1. **Kait - argument architecture:** structural movement, canonical-point carry, pressure, turn, and resolution.
2. **Joe - explanatory curiosity:** concrete ignition, mechanism, escalating consequence, humane tonal relief, and earned payoff.
3. **Conceptual reversal - candidate: Veritasium:** expose the intuitive model, create productive tension, then replace it with the better-supported model.
4. **Human meaning or long-form payoff - candidates: StoryCorps and Brandon Sanderson:** test whether the source most needs lived human specificity or stronger promise/escalation/payoff across a long paper.

Lenses three and four are candidates, not approved engines. They should be derived from transcript evidence and tested before activation.

## Percentage blend

The director assigns integer percentages that total 100. A percentage represents **structural influence on the rewrite**, not a fraction of copied vocabulary, tone, jokes, cadence, or persona.

Example:

```json
{
  "blend": {
    "kait": 40,
    "joe": 30,
    "conceptual_reversal": 20,
    "human_or_longform": 10
  },
  "rationale": "The paper primarily needs argumentative order and accessible mechanism; misconception repair and human stakes are supporting functions."
}
```

Zero is allowed. The director should not force every lens into every paper. A paper may honestly call for `70/30/0/0`.

## Director output

After the four analyses exist, the synthesis call should return:

- source diagnosis and audience;
- percentage blend totaling 100;
- explanation for every nonzero and zero allocation;
- selected bond/story loops from each engine;
- conflicts between engine recommendations and how they were resolved;
- one integrated outline;
- one source-faithful rewrite;
- evidence-boundary ledger showing what was preserved, qualified, moved, or rejected;
- rejected dramatic moves and the reason for rejection.

## Bond-loop representation

Each reusable move should have a stable ID and remain attributable to its engine:

- `kait_K##`
- `joe_J##`
- `reversal_R##`
- `human_H##` or `longform_L##`
- later original synthesis loops: `ftp_S##`

The integrated outline records the loop IDs used at every beat. This allows OpenWriter to reuse the method without rerunning creator analysis and permits later evaluation of which loops actually improve papers.

## Evaluation rule

Do not pick the winning method by preference alone. Run the same paper through each candidate and compare:

1. thesis fidelity;
2. evidence and theological-boundary fidelity;
3. clarity for a new reader;
4. curiosity and forward movement;
5. emotional or human relevance;
6. long-form coherence and payoff;
7. amount of invented or overstated material;
8. usefulness of the resulting rewrite, not merely the analysis.

The best recurring combination can eventually become the original `ftp_S##` house method. The creator-derived engines remain as provenance and testing scaffolds rather than permanent dependencies.

## Activation gates

- Do not activate more paid calls until candidate mechanics have transcript evidence.
- Keep each engine result and receipt separate.
- Synthesis happens after analysis; it never erases the individual recommendations.
- Never imitate a living creator's voice or persona.
- Never allow narrative force to upgrade an interpretation into evidence or a model into proof.
