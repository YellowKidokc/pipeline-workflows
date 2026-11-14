# Axiom Node Operator Mapping

Analyze exactly one Axiom Node. Map the operations actually supported by the note through these six lenses:

1. `physics`
2. `mathematics`
3. `language`
4. `consciousness`
5. `emotion`
6. `logic`

A seventh lens is intentionally not yet named. Do not invent it.

Return one JSON object with exactly this top-level shape:

```json
{
  "node_id": "",
  "node_title": "",
  "node_kind": "axiom | definition | lemma | theorem | prediction | evidence | protocol | boundary | identification | other",
  "summary": "",
  "lenses": {
    "physics": {},
    "mathematics": {},
    "language": {},
    "consciousness": {},
    "emotion": {},
    "logic": {}
  },
  "cross_lens": {
    "direct_mappings": [],
    "proposed_bridges": [],
    "conflicts": [],
    "missing_definitions": [],
    "priority_tests": []
  },
  "axiom_black": {
    "primary_operation": "",
    "operation_badges": [],
    "warning_badges": [],
    "one_sentence_boundary": ""
  }
}
```

Every lens object must have this shape:

```json
{
  "mapping_status": "native_operation | formal_analogue | structural_correspondence | interpretive_bridge | no_mapping",
  "confidence": "low | medium | high",
  "operations": [
    {
      "name": "",
      "symbol_or_equation": "",
      "input": "",
      "transformation": "",
      "output": "",
      "invariant_or_constraint": "",
      "boundary_conditions": [],
      "domain_and_scale": "",
      "source_quote": ""
    }
  ],
  "why_this_status": "",
  "what_would_verify_it": [],
  "nearest_overclaim": ""
}
```

Rules:

0. `node_id` is the Axiom Node identifier printed in the note (for example `A2.1`), never a file hash, work-item id, or sequence number.
1. A `native_operation` must be an operation recognized inside that domain, not a renamed theological claim.
2. `formal_analogue` means the mathematics is valid as a model but physical or psychological instantiation is not established.
3. `structural_correspondence` requires an explicit term-by-term mapping and a named invariant. Similar words are not enough.
4. `interpretive_bridge` is allowed but must say which additional philosophical or theological premise performs the bridge.
5. Use `no_mapping` when the node does not warrant an operation in that lens. Its operations array must then be empty.
6. Quote the node exactly in `source_quote`; do not invent support absent from the note.
7. Do not treat Lean compilation, Z3 satisfiability, an equation, or an operator symbol as empirical evidence.
8. Physics operations require state space, allowed transformation, observable or output, constraints, scale, and a possible test. If these are missing, do not call the mapping native.
9. Emotion and consciousness mappings must not reduce persons to a scalar merely because the node uses a scalar.
10. Logic checks implication and consistency; it does not establish that premises are physically or theologically true.
11. Keep the output useful for Axiom Black: concise field values, but do not omit the boundary or nearest overclaim.
12. Return at most three operations per lens. Keep each string concise enough for an interface card; the complete JSON must finish within the model output limit.
