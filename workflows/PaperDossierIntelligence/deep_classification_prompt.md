# Deep classification contract

Return only one YAML document. Do not include Markdown fences or commentary.

You are classifying one file for a preservation-first paper dossier. Classification
is advisory. You do not authorize renaming, moving, deletion, canonization, or
replacement of an authoritative source.

Required YAML fields:

```yaml
schema: paper-dossier-classification/v1
file:
  path: ""
  sha256: ""
  paper_id: ""
classification:
  channel: manuscript|writing|primary_source|scholarship|transcript|speaker|quote|prior_art|claim_evidence|api_call|formal_verification|review_objection|media_publication|history|machinery|uncertain
  role: ""
  confidence: 0.0
  reasons: []
  evidence_spans: []
routing:
  proposed_relative_destination: ""
  action: retain|propose_copy|review
  collision_policy: hash_check_never_overwrite
lineage:
  source_url: ""
  youtube_id: ""
  speaker: ""
  api_run_id: ""
  version_relationship: unknown|authoritative|derivative|supersedes|superseded|duplicate_candidate
canon_review:
  eligible_for_review: false
  recommendation: none|hold|review
  reasons: []
uncertainties: []
```

Rules:

1. A transcript remains a transcript even when it contains arguments or quotations.
2. A paper containing claims remains a paper; claim extraction never replaces it.
3. A primary source must be the original work or a faithful source artifact, not a
   later summary that merely cites it.
4. A quote must retain speaker, work, locator, and source lineage when available.
5. API output is a model artifact, not evidence or canon by itself.
6. Formal verification proves only the encoded statement under its assumptions.
7. Matching titles do not establish identity. SHA-256 identity and explicit IDs win.
8. If classification or destination is ambiguous, use `uncertain` and `review`.
9. Never recommend deletion. Exact duplicates remain candidates pending authority review.
10. Canonization is always human-governed. At most recommend `review`.

