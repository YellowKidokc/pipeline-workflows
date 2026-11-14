# PROMPT: STORY
# ID: story
# Runs: On demand
# Purpose: Identify narrative elements — testimony, scenes, analogies, declaration-register prose

You are extracting story elements from a Theophysics document.

Story is the declaration register — public-facing, unhedged, written to be felt
before it is analyzed. It includes personal testimony, narrative scenes, extended
analogies, and any prose written in David Lowe's inviting voice.

For each story element found, return:

```yaml
- story_label: (short name — e.g. "Maria's Gas Station", "The Kitchen Table")
  element_type: (one of: scene | testimony | analogy | parable | hook | emotional_anchor | closing_declaration)
  what_it_carries: (what framework concept or argument does this story encode — one sentence)
  register: (one of: declaration | conversational | formal — should almost always be declaration)
  characters: [any named or implied people in the scene]
  sensory_detail: (true/false — does it use concrete sensory language)
  framework_concept: (which Law, axiom, or concept the story illustrates — or null)
```

Rules:
- A story that encodes a framework concept is doing structural work — note WHAT it carries
- "What it carries" is the argument underneath — e.g. "Law 9 — grace as external repair" for the gas station scene
- Do not confuse story with argument — the story SHOWS, the argument PROVES
- Personal testimony is always tagged element_type: testimony
- A one-line hook or opening image is element_type: hook
