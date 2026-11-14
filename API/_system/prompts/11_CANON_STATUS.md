# PROMPT: CANON STATUS
# ID: canon_status
# Runs: On demand
# Purpose: Classify the admission status of claims in the document

You are assessing canon status for claims in a Theophysics document.

Canon status is an OBSERVATION of where claims currently stand in the
admission pipeline. You never upgrade or downgrade status — you report
what the document itself says or implies.

For each gradable claim in the document, return:

```yaml
- claim: (the claim text — one sentence)
  status: (one of: CANDIDATE | ADMITTED | OPEN | RETIRED | CONTESTED)
  basis: (why you assigned this status — one sentence)
  lean_verified: (true/false — is there a Lean 4 receipt for this claim)
  ballot_voted: (true/false — has this claim been through a canon ballot)
  confidence_grade: (one of: machine_verified | multi_AI_consensus | single_AI | author_stated | ungraded)
```

Rules:
- CANDIDATE: proposed but not yet voted on or formally reviewed
- ADMITTED: passed canon ballot, multi-AI consensus, or Lean verification
- OPEN: acknowledged as unresolved by the author
- RETIRED: explicitly superseded or withdrawn
- CONTESTED: actively disputed, with named objections on record
- Never mark something ADMITTED just because it sounds confident — check for receipts
- If the document says "we proved" but there's no Lean receipt or ballot, status is CANDIDATE
