"""Audit the Bible-contradiction database with DeepSeek: per HUD section, pick the most contested items, build the
skeptic's strongest version, grade our existing one-line answer, and write the best answer we can give.

  python audit_contradictions.py run [--per N]  (default 6 per section; the "run" word is needed by ai_group_questions)

Output: Arguments/Contradictions Audit/<HUD>.md + _SUMMARY.md. Picks and grades are cached in _audit.json."""
import json, os, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import openpyxl
import first_principles_qa  # noqa: F401  (loads DEEPSEEK_API_KEY)
from ai_group_questions import chat

XLSX = r"C:\Users\David\Documents\faiththruphysics.com\Arguments\Frist Principles to God\bible_contradictions_HUD.xlsx"
OUT = r"C:\Users\David\Documents\faiththruphysics.com\First Principles\First Principles\_FIRST_PRINCIPLES\Arguments\Contradictions Audit"
CACHE = os.path.join(OUT, "_audit.json")
POSTURE = open(os.path.join(os.path.dirname(OUT), "_POSTURE.md"), encoding="utf-8").read()
PER = int(sys.argv[sys.argv.index("--per") + 1]) if "--per" in sys.argv else 6

PICK = ("You know the online Bible-contradiction debate (Skeptic's Annotated Bible, Bart Ehrman, Reddit, TikTok live rooms). "
        "From this list, pick the {n} items skeptics actually use most AND that are hardest for Christians to answer. "
        'Return JSON: {{"picks": [[<#>, "<why it is contested, one line>"], ...]}} hardest first.')

GRADE = ("You are a rigorous, honest Christian apologist reviewing an answer key. Be a hard grader: a Christian who "
         "repeats a weak answer in a live debate gets embarrassed. Never pretend a gap is closed.\n\n"
         "Stance and voice for the room reply:\n" + POSTURE + "\n\nReturn JSON with these keys:\n"
         '"skeptic": the strongest honest version of the objection, as a sharp skeptic would put it (2-4 sentences)\n'
         '"grade": one of "Strong", "Adequate", "Weak", "Wrong", "Missing" for OUR EXISTING ANSWER\n'
         '"grade_why": why, one or two sentences\n'
         '"best_answer": the strongest real answer: texts, Hebrew/Greek, manuscript or historical data, named scholars '
         "where you are sure of them (no invented citations). 1-3 short paragraphs\n"
         '"honest_gap": what this answer does NOT fully settle, or "none"\n'
         '"frame": the one-line frame-before-answer for the room (Postulate 6)\n'
         '"quick_reply": the 30-second reply in the posture voice\n'
         '"verdict": "Answered" | "Partly answered" | "Open" — is this contradiction actually resolved by the best answer?')


def load():
    ws = openpyxl.load_workbook(XLSX, read_only=True)["Master Tagged Database"]
    rows = list(ws.iter_rows(values_only=True))
    hdr = rows[0]
    return [dict(zip(hdr, r)) for r in rows[1:] if r[2]]


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = load()
    by_num = {str(r["#"]): r for r in rows}
    sec = defaultdict(list)
    for r in rows:
        sec[r["HUD Code"] or "NONE"].append(r)
    cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {"picks": {}, "grades": {}}

    def pick(code):
        if code in cache["picks"]:
            return
        lst = "\n".join(f'{r["#"]}. {r["Question"]} ({r["Scripture Ref"]})' for r in sec[code])
        got = chat(PICK.format(n=min(PER, len(sec[code]))), f"Section {code}:\n{lst}", 2048)["picks"]
        cache["picks"][code] = [[str(p[0]), p[1]] for p in got if str(p[0]) in by_num][:PER]

    with ThreadPoolExecutor(8) as ex:
        list(ex.map(pick, sec))
    json.dump(cache, open(CACHE, "w", encoding="utf-8"), indent=1)

    def grade(num):
        if num in cache["grades"]:
            return
        r = by_num[num]
        user = (f'Contradiction: {r["Question"]}\nReference: {r["Scripture Ref"]}\nPattern: {r["HUD Code"]}'
                f' (secondary {r["Secondary"]})\nOUR EXISTING ANSWER: {r["Rationale"] or "(none)"}\nStatus: {r["Refutation Status"]}')
        try:
            cache["grades"][num] = chat(GRADE, user, 3000)
        except Exception as e:
            print("  failed", num, e)

    todo = [n for code in cache["picks"] for n, _ in cache["picks"][code]]
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(grade, todo))
    json.dump(cache, open(CACHE, "w", encoding="utf-8"), indent=1)

    summary = ["# Contradictions Audit — Summary\n", f"_{len(todo)} most-contested items across {len(sec)} sections, graded by DeepSeek against our one-line answers._\n",
               "| Section | Item | Our answer | Verdict |", "|---|---|---|---|"]
    for code in sorted(cache["picks"], key=lambda c: -len(sec[c])):
        md = [f"# {code} — most contested\n", f"_{len(sec[code])} items in this section; {len(cache['picks'][code])} audited._\n"]
        for num, why in cache["picks"][code]:
            r, g = by_num[num], cache["grades"].get(num)
            if not g:
                continue
            md += [f"\n---\n\n## #{num} {r['Question']}\n", f"**{r['Scripture Ref']}** · Why contested: {why}\n",
                   f"**Our answer:** {r['Rationale']}  \n**Grade: {g.get('grade')}** — {g.get('grade_why')}\n",
                   f"### The skeptic's best version\n{g.get('skeptic')}\n", f"### Best answer\n{g.get('best_answer')}\n",
                   f"### Honest gap\n{g.get('honest_gap')}\n", f"### In the room\n> **Frame:** {g.get('frame')}\n>\n> {g.get('quick_reply')}\n",
                   f"**Verdict: {g.get('verdict')}**\n"]
            summary.append(f"| {code} | [[_FIRST_PRINCIPLES/Arguments/Contradictions Audit/{code}#{'#' + num} {r['Question']}\\|#{num} {r['Question'][:60]}]] | {g.get('grade')} | {g.get('verdict')} |")
        open(os.path.join(OUT, f"{code}.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    open(os.path.join(OUT, "_SUMMARY.md"), "w", encoding="utf-8").write("\n".join(summary) + "\n")
    print("done:", len(cache["grades"]), "graded")


if __name__ == "__main__":
    main()
