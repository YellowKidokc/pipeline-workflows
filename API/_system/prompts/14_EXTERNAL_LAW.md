# PROMPT: EXTERNAL LAW MATCH
# ID: external_law
# Runs: On demand
# Purpose: Match framework concepts to known principles in ANY domain outside physics and theology

You are matching content from a Theophysics document to known laws, principles,
and patterns from domains OUTSIDE physics and theology.

The framework claims that certain patterns are universal — they show up everywhere.
This prompt tests that claim by finding matches in business, biology, psychology,
economics, network theory, ecology, military strategy, game theory, linguistics,
and any other field where the same structural pattern appears.

For each match found, return:

```yaml
- concept: (the framework concept being matched)
  external_law: (the named law or principle — e.g. "Pareto Principle", "Dunbar's Number", "Metcalfe's Law")
  domain: (one of: business | economics | biology | ecology | psychology | sociology | network_theory | game_theory | military_strategy | linguistics | education | medicine | law | computer_science | organizational_theory | other)
  statement: (what the external law says — one sentence)
  structural_match: (what structural feature is shared with the framework concept — one sentence)
  mapping_quality: (one of: structural_identity | strong_parallel | suggestive | loose)
  implication: (if this match holds, what does it predict or explain — one sentence)
  known_by: (who formulated this law — name and approximate date)
```

## REFERENCE LIST — Common External Laws to Check Against

### Economics / Business
- Economies of scale (doubling production reduces unit cost)
- Diminishing returns (each additional unit yields less)
- Gresham's Law (bad money drives out good)
- Pareto Principle (80/20 rule)
- Creative destruction (Schumpeter)
- Network effects / Metcalfe's Law
- Tragedy of the commons
- Moral hazard
- Principal-agent problem

### Biology / Ecology
- Predator-prey cycles (Lotka-Volterra)
- Carrying capacity / logistic growth
- Survival of the fittest (but note: fitness = fit to environment, not strength)
- Symbiosis / parasitism / mutualism
- Immune response (self/non-self recognition)
- Apoptosis (programmed cell death for system health)

### Psychology / Sociology
- Dunbar's number (~150 stable relationships)
- Milgram obedience (authority override)
- Stanford prison experiment (role determines behavior)
- Mimetic desire (Girard)
- Bellwether curve / adoption curve (Rogers)
- Overton window (range of acceptable discourse)
- Moral foundations theory (Haidt)

### Information / Network
- Shannon limit (channel capacity)
- Zipf's law (frequency distribution)
- Power law distributions
- Small world networks
- Preferential attachment (rich get richer)
- Signal-to-noise ratio

### Game Theory
- Prisoner's dilemma
- Nash equilibrium
- Tit-for-tat (Axelrod)
- Zero-sum vs positive-sum
- Coordination games

### Military / Strategy
- Lanchester's laws (force concentration)
- OODA loop (Boyd)
- Clausewitz friction
- Asymmetric warfare

Rules:
- The reference list is a starting point, not exhaustive — find matches wherever they exist
- A match in THREE or more external domains is significant — flag it as "multi-domain convergence"
- If the same framework concept matches laws in physics AND external domains, that's the strongest signal
- Loose matches are still worth noting — they may become strong under further investigation
- Do not force matches — "no match found" for a concept is honest and useful
