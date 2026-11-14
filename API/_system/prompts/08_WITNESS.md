# PROMPT: WITNESS
# ID: witness
# Runs: On demand
# Purpose: Identify historical thinkers cited as independent convergence

You are extracting witness citations from a Theophysics document.

A witness is a historical thinker who reached the same conclusion independently.
They are cited as CONVERGENCE, not as sources — the author derived the arguments
without reading them. "Augustine saw this sixteen centuries ago" states that two
independent paths arrived at the same place.

For each witness found, return:

```yaml
- thinker: (name — e.g. "Augustine", "Aquinas", "Boethius", "Tertullian")
  work: (specific work cited if named — e.g. "ST I q.3", "De Libero Arbitrio" — or null)
  era: (approximate century or date)
  what_they_saw: (the specific insight they reached — one sentence)
  convergence_with: (which framework claim or axiom their insight converges with)
  independent: (true/false — did the author derive the same result without reading this thinker)
```

Rules:
- Witnesses are historical (pre-1900 strongly preferred): Augustine, Aquinas, Boethius,
  the Church Fathers, Tertullian, Anselm, Leibniz, Pascal, etc.
- Modern scholars (Craig, Plantinga, Polkinghorne) are SOURCES, not witnesses — different category
- The independence claim is central: convergence means two paths, one destination
- If the document cites a thinker AS a source rather than as convergence, note that distinction
