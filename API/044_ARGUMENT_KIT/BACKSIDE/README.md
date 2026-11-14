# 044_ARGUMENT_KIT

Fill Argument Kit v4.6 for a paper: definitions, clearing, Socratic path, objections, rhetoric, Lean, science, kill conditions.

- Script: `44_argument_kit.py` (run it through `ONE_MENU.bat 71`)
- Works on: papers
- Menu options it accepts: limit, workers, provider, model, focus, redo, outbox
- Standing focus: `FOCUS.md` (2-4 lines; appended to every prompt this station sends)

## API goals

| id | title | asks for |
|---|---|---|
| `API-71.1` | ARGUMENT_KIT_V4_6 | all Argument Kit v4.6 layers (0-11) plus gold, human decisions, do-not-duplicate, handoffs; bullets only |

## Outputs

Per item, in a dated folder that is never overwritten: `02_RUNS/044_ARGUMENT_KIT/<date>/` with `.json`, `.html`, `.run.json` (receipt), `.md` (the filled-in template), `calls/<goal id>-<n>.json`, and `steps.log`.
