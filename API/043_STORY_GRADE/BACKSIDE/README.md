# 043_STORY_GRADE

Grade a paper for narrative quality: 8 sections x /5, total /40, verdict, fixes (Story Station v2 rubric).

- Script: `43_story_grade.py` (run it through `ONE_MENU.bat 70`)
- Works on: papers
- Menu options it accepts: limit, workers, provider, model, focus, redo, outbox
- Standing focus: `FOCUS.md` (2-4 lines; appended to every prompt this station sends)

## API goals

| id | title | asks for |
|---|---|---|
| `API-70.1` | STORY_GRADE_V2 | hook, flow/seams, soundbites, author position, cuttability, turn, close, trust moves; /40 verdict with one-sentence fixes |

## Outputs

Per item, in a dated folder that is never overwritten: `02_RUNS/043_STORY_GRADE/<date>/` with `.json`, `.html`, `.run.json` (receipt), `.md` (the filled-in template), `calls/<goal id>-<n>.json`, and `steps.log`.
