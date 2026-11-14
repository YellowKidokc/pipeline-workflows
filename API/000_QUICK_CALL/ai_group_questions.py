"""AI pass over ALL_QUESTIONS.xlsx: build an ordered master list of distinct questions, then map every phrasing to one.

Pass 1 (one call): all unique phrasings -> ordered master list (stage, master question) from first principles to Christ.
Pass 2 (batched, parallel): each phrasing -> master id, or 0 if it isn't a real question (fragment, rhetorical aside).
Adds to the workbook: a "Master" sheet in order, and Master # / Stage / Master question columns on "Questions".
Results are cached as JSON next to the workbook, so reruns don't re-call the API.

Usage: python ai_group_questions.py <ALL_QUESTIONS.xlsx> [--retry-zeros] [--extend]"""
import json, os, sys, urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

import first_principles_qa  # noqa: F401  (loads DEEPSEEK_API_KEY from the Windows user environment)

XLSX = [a for a in sys.argv[1:] if not a.startswith("--")][0]
CACHE = os.path.splitext(XLSX)[0] + "_ai.json"

MASTER_PROMPT = """You are organizing an apologetics project: a chain of questions that walks a skeptic from first
principles to God and then to Christ. You get every question phrasing found in the author's files (many say the
same thing in different words; some are fragments or rhetorical asides).

Produce the MASTER LIST: the distinct questions the project actually asks, merged so each idea appears once, in the
order a conversation should take them - from what anyone already grants (truth, good and bad, existence) through
God, the problem, the cost, Christ, and response. Keep objections (evil, hell, the Bible, other religions...) as their
own questions, placed where they naturally arise. Aim for 80-140 questions. Use clear plain wording; prefer the
author's own best phrasing. Group them in stages with short names.

Return JSON: {"master": [{"id": 1, "stage": "<stage name>", "question": "<question>"}, ...]} with ids 1..N in order."""

EXTEND_PROMPT = """You are revising the ordered master question list of an apologetics chain (first principles -> God ->
Christ -> response). You get the current list and the phrasings that did not fit any of its questions.
Return ONLY the master questions to ADD: one for every real idea among the unplaced phrasings that the list lacks
(e.g. Jesus and the resurrection, the Bible's reliability, hell and judgment, other religions, science and faith,
consciousness and mind, predestination). Merge duplicates; skip fragments, quotes, and technical/meta text.
For each, give "after": the id of the current question it should follow in conversation order (0 = at the start),
and a stage (an existing stage name, or a new short one). Keep wording plain.
Return JSON: {"add": [{"after": <id>, "stage": "<stage>", "question": "<question>"}, ...]}"""

ASSIGN_PROMPT = """You map question phrasings to a master list. For each phrasing, give the id of the master question it
asks (same meaning, even if worded differently). Use 0 if it is not a real question for the chain (a fragment,
a quote, a rhetorical aside, technical/meta text). Return JSON: {"map": {"<phrasing number>": <master id>, ...}}
covering every phrasing number given.

MASTER LIST:
"""


def chat(system, user, max_tokens=8192):
    url = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/") + "/chat/completions"
    body = {"model": "deepseek-chat", "temperature": 0, "max_tokens": max_tokens,
            "response_format": {"type": "json_object"},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    req = urllib.request.Request(url, json.dumps(body).encode(), {
        "Content-Type": "application/json", "Authorization": "Bearer " + os.environ["DEEPSEEK_API_KEY"]})
    with urllib.request.urlopen(req, timeout=900) as r:
        return json.loads(json.loads(r.read())["choices"][0]["message"]["content"])


def main():
    wb = load_workbook(XLSX)
    ws = wb["Questions"]
    header = [c.value for c in ws[1]]
    qcol = header.index("Question") + 1
    phrasings = list(dict.fromkeys(ws.cell(r, qcol).value for r in range(2, ws.max_row + 1)))
    cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}

    if "master" not in cache:
        print(f"pass 1: {len(phrasings)} unique phrasings -> master list")
        cache["master"] = chat(MASTER_PROMPT, "\n".join(phrasings))["master"]
        json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if "--extend" in sys.argv:                      # pass 1b: add master questions for what the first list missed
        unplaced = [p for p in phrasings if p in cache.get("map", {}) and not cache["map"][p]]
        cur = "\n".join(f'{m["id"]}. [{m["stage"]}] {m["question"]}' for m in cache["master"])
        print(f"pass 1b: extending master list from {len(unplaced)} unplaced phrasings")
        add = chat(EXTEND_PROMPT, "CURRENT MASTER LIST:\n" + cur + "\n\nUNPLACED PHRASINGS:\n" + "\n".join(unplaced))["add"]
        after = defaultdict(list)
        for x in add:
            after[int(x.get("after") or 0)].append(x)
        merged = after[0][:]
        for m in cache["master"]:
            merged += [m] + after[m["id"]]
        cache["master"] = [{"id": i, "stage": m["stage"], "question": m["question"]} for i, m in enumerate(merged, 1)]
        print(f"added {len(add)} master questions")
        cache["map"] = {}                           # ids changed: remap everything
        json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    master = cache["master"]
    by_id = {m["id"]: m for m in master}
    print(f"master list: {len(master)} questions")

    mapping = cache.setdefault("map", {})
    if "--retry-zeros" in sys.argv:                 # re-ask the ones marked 0: big batches drop items
        mapping = cache["map"] = {k: v for k, v in mapping.items() if v}
    todo = [p for p in phrasings if p not in mapping]
    master_txt = "\n".join(f'{m["id"]}. {m["question"]}' for m in master)
    batches = [todo[i:i + 40] for i in range(0, len(todo), 40)]

    def assign(batch):
        got = chat(ASSIGN_PROMPT + master_txt, "\n".join(f"{i}. {p}" for i, p in enumerate(batch, 1)), 4096)["map"]
        return {p: int(got.get(str(i), 0) or 0) for i, p in enumerate(batch, 1)}

    if batches:
        print(f"pass 2: {len(todo)} phrasings in {len(batches)} batches")
        with ThreadPoolExecutor(8) as ex:
            for res in ex.map(assign, batches):
                mapping.update(res)
        json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # Questions sheet: add / refresh the three AI columns
    for name in ("Master #", "Stage", "Master question"):
        if name not in header:
            header.append(name)
            ws.cell(1, len(header), name).font = Font(bold=True, color="FFFFFF")
            ws.cell(1, len(header)).fill = PatternFill("solid", fgColor="7B2C2C")
    mcol, scol, tcol = (header.index(n) + 1 for n in ("Master #", "Stage", "Master question"))
    members = defaultdict(list)
    for r in range(2, ws.max_row + 1):
        mid = mapping.get(ws.cell(r, qcol).value, 0)
        m = by_id.get(mid)
        ws.cell(r, mcol, mid or None)
        ws.cell(r, scol, m["stage"] if m else "(not a chain question)")
        ws.cell(r, tcol, m["question"] if m else None)
        if m:
            members[mid].append(r)
    for col, w in ((mcol, 9), (scol, 24), (tcol, 60)):
        ws.column_dimensions[ws.cell(1, col).column_letter].width = w
    ws.auto_filter.ref = ws.dimensions

    # Master sheet, in conversation order
    if "Master" in wb.sheetnames:
        del wb["Master"]
    ms = wb.create_sheet("Master", 0)
    ms.append(["Master #", "Your order", "Stage", "Master question", "Phrasings", "Files", "All phrasings"])
    fcol = header.index("File") + 1
    fills = [PatternFill("solid", fgColor="FFFFFF"), PatternFill("solid", fgColor="F3EEE4")]
    stage_i, last = 0, None
    for m in master:
        rows = members.get(m["id"], [])
        texts = list(dict.fromkeys(ws.cell(r, qcol).value for r in rows))
        files = sorted({ws.cell(r, fcol).value for r in rows})
        ms.append([m["id"], None, m["stage"], m["question"], len(rows), "\n".join(files), "\n".join(texts)])
        if m["stage"] != last:
            stage_i, last = stage_i + 1, m["stage"]
        for c in ms[ms.max_row]:
            c.fill = fills[stage_i % 2]
            c.alignment = Alignment(wrap_text=True, vertical="top")
    for c in ms[1]:
        c.font, c.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="7B2C2C")
    for col, w in zip("ABCDEFG", (9, 10, 24, 60, 10, 45, 90)):
        ms.column_dimensions[col].width = w
    ms.freeze_panes = "A2"
    ms.auto_filter.ref = ms.dimensions
    wb.active = 0
    wb.save(XLSX)

    unplaced = sum(1 for p in phrasings if not mapping.get(p))
    empty = [m["question"] for m in master if not members.get(m["id"])]
    print(f"saved -> {XLSX}\n{len(phrasings) - unplaced} phrasings placed, {unplaced} marked not-a-chain-question, "
          f"{len(empty)} master questions with no phrasing")


if __name__ == "__main__":
    main()
