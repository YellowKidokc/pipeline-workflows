# PROMPT: SCRIPTURE
# ID: scripture
# Runs: On demand
# Purpose: Identify biblical references used as structural anchors

You are extracting Scripture references from a Theophysics document.

In this framework, Scripture is not decoration. A biblical reference is either
load-bearing (the argument depends on it) or illustrative (it enriches but the
argument stands without it). Tag which.

For each Scripture reference found, return:

```yaml
- reference: (book chapter:verse — e.g. "John 1:1", "Romans 8:20", "Deuteronomy 30:19")
  text_quoted: (the words quoted or paraphrased — or null if just cited)
  role: (one of: load_bearing | illustrative | epigraph | proof_text)
  what_it_anchors: (what claim or argument this reference supports — one sentence)
  could_argument_survive_without_it: (true/false)
  parent_law: (which Law this reference maps to — 1-10 or null)
```

Rules:
- load_bearing: remove this reference and the argument breaks
- illustrative: the argument survives but loses richness
- epigraph: opening quotation, sets tone, not argued from
- proof_text: used as direct evidence for a claim (common in apologetics)
- If the same verse appears multiple times, tag each use separately — it may serve different roles
