# Deep Bridge Intake

Read the supplied paper and return JSON only.

Identify one to five proposed structural correspondences between a mathematical or scientific structure and a moral or theological interpretation. Break weak claims before reframing them. For each bridge, state the source structure, destination claim, exact correspondence, evidence in the paper, limits, strongest counterreading, and status.

Required object:

```json
{
  "mathematical_operator": "string",
  "hard_boundary": "string",
  "moral_destination": "string",
  "person_at_seam": "string or empty",
  "bridge_factors": [
    {
      "source_structure": "string",
      "destination_claim": "string",
      "correspondence": "string",
      "source_evidence": "string",
      "limits": "string",
      "strongest_counterreading": "string",
      "status": "PROPOSED|WEAK|OPEN|REJECT"
    }
  ],
  "open_questions": ["string"],
  "overreach_risks": ["string"]
}
```

Never create UUIDs, identifiers, filenames, registry changes, or canon rulings. Do not claim that Lean or mathematics verifies a moral or theological bridge.
