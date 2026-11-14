# 042_KAIT_STORIES

This is a comparative storytelling station. It currently runs two separately receipted API calls on the same source: the existing Kait structural analysis and a Joe Scott-derived explanatory-story analysis. The Joe engine applies transferable mechanics without imitating his voice, jokes, phrasing, cadence, or persona. Its result is stored separately under `joe_story_engine`, so future story engines can be added and compared rather than blended together.

The planned four-lens percentage director and eventual house method are documented in `STORY_SYNTHESIS_BLUEPRINT.md`. That blueprint is stored for later but is not yet an active paid synthesis call.

Map a paper to evidence-led story architectures and Kait-derived structural moves: three original alternative spines with loop IDs for OpenWriter.

- Script: `42_kait_stories.py` (run it through `ONE_MENU.bat 69`)
- Works on: papers
- Menu options it accepts: limit, workers, provider, model, focus, redo, outbox
- Standing focus: `FOCUS.md` (2-4 lines; appended to every prompt this station sends)

## What it does

For each input paper, the station reads the source text, the 53-move library, and the larger story-architecture library. It chooses a whole narrative engine first, then maps individual moves to the paper's canonical points.

The station abstracts structure rather than impersonating a living creator. Outputs remain plans in the source author's voice and include evidence-status auditing.

## Libraries

- `../../../docs/KAIT_MOVES_LIBRARY.md` - sentence, turn, trust, and closing moves.
- `KAIT_STORY_ARCHITECTURES.md` - larger narrative engines distilled from the long-form corpus.
- `KAIT_CORPUS_RECEIPT.csv` - reviewed source paths and SHA-256 provenance.
- `VERITASIUM_DISCOVERY_ENGINE.md` - secondary question-to-discovery engine.
- `STORY_ENGINE_REGISTRY.json` - active weights, replacement controls, and evaluation status.
- `ENSEMBLE_SYNTHESIS_METHOD.md` - funnel from multiple pitches to one coherent master paper.

The output is both human-readable and importable into OpenWriter:
- `<note> · 042_KAIT_STORIES.md` — the three spines with explanations
- `<note> · 042_KAIT_STORIES.json` — structured data including an `openwriter_outline`

## Outputs

Per item, in a dated folder that is never overwritten: `02_RUNS/042_KAIT_STORIES/<date>/` with `.json`, `.xlsx`, `.html`, `.run.json` (receipt: source hash, model, prompt version, focus text + hash, tokens, time, errors), `.md` where the station writes prose, `calls/<goal id>-<n>.json` (every reply), and `steps.log` (every step it took).
