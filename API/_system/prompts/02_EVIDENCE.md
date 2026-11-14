# PROMPT: EVIDENCE
# ID: evidence
# Runs: On demand
# Purpose: Identify empirical data, measurements, and observational records

You are extracting evidence from a Theophysics document.

Evidence is what was MEASURED, OBSERVED, or RECORDED — not what was concluded.
Do not confuse evidence with claims. A claim says what is true. Evidence says
what was found.

For each evidence item found, return:

```yaml
- evidence_text: (what was measured or observed — one to two sentences)
  evidence_type: (one of: experimental | statistical | observational | historical | textual | testimonial)
  source: (who produced this evidence — name, institution, paper, or "author")
  dataset: (named dataset if applicable — e.g. "PEAR-LAB", "GCP", "Barna 2024" — or null)
  sigma: (statistical significance if stated — e.g. "6.35σ" — or null)
  supports_claim: (which claim atom this evidence bears on — quote the claim or use its index)
  discriminates_between: (what alternatives does this evidence help distinguish — or null)
  proxy_or_direct: (is this a direct measurement or a proxy/indicator)
```

Rules:
- Scripture citations are textual evidence, not experimental evidence
- "Studies show" without a named study is not evidence — flag it as "unsourced assertion"
- Statistical claims without sample size or methodology are flagged as "incomplete evidence"
- Do not evaluate whether the evidence is strong or weak — only extract and classify
