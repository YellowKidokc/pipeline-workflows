"""Match every TikTok objection to a master question, and show where the chain is covered and where it isn't.

Inputs : all_objections.csv (from aggregate_tiktok_objections.py) and ALL_QUESTIONS_ai.json (master list, from ai_group_questions.py)
Output : OBJECTIONS_VS_QUESTIONS.xlsx next to the master json
  Coverage   - each master question in chain order: how many real objections hit it, strength, sides, top quotes
  Gaps       - objections that match no master question, grouped by category / sub-type (questions you don't have yet)
  Objections - every objection with its matched master question
DeepSeek answers are cached in OBJECTIONS_match.json, so reruns are free.

Usage: python match_objections.py <all_objections.csv> <ALL_QUESTIONS_ai.json>"""
import csv, json, os, sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

from ai_group_questions import chat

CSV, MASTER = sys.argv[1], sys.argv[2]
OUTDIR = os.path.dirname(MASTER)
CACHE = os.path.join(OUTDIR, "OBJECTIONS_match.json")
OUT = os.path.join(OUTDIR, "OBJECTIONS_VS_QUESTIONS.xlsx")

PROMPT = """You match skeptics' objections (from TikTok) to the master question list of an apologetics chain.
For each numbered objection, give the id of the master question that asks THE SAME THING - a reader seeing both
would say "yes, that's this objection." Be strict: a loosely related topic is NOT a match; use 0 instead.
Unmatched objections are valuable (they show missing questions), so never force a match.
Return JSON: {"map": {"<n>": [<id>, "<first 5 words of that master question, or empty if 0>"], ...}} for every number.

MASTER LIST:
"""


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
    master = json.load(open(MASTER, encoding="utf-8"))["master"]
    by_id = {m["id"]: m for m in master}
    cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}
    key = lambda r: r["source_file"] + "|" + r["quote"][:80]
    todo = [r for r in rows if key(r) not in cache]
    master_txt = "\n".join(f'{m["id"]}. {m["question"]}' for m in master)

    def run(batch):
        user = "\n".join(f'{i}. [{r["category"]} / {r["sub_type"]}] {r["steelman"]}' for i, r in enumerate(batch, 1))
        try:
            got = chat(PROMPT + master_txt, user, 4096)["map"]
        except Exception as e:                       # bad JSON / timeout: leave the batch for the next pass
            print("  batch failed:", e)
            return {}
        out = {}
        for i, r in enumerate(batch, 1):
            v = got.get(str(i))
            if v is None:
                continue
            mid, words = (v + [""])[:2] if isinstance(v, list) else (v, "")
            mid = int(mid or 0)
            # the echoed words catch off-by-one ids: drop the match if they don't fit the id's question
            if mid and words and words.lower().split()[0] not in by_id.get(mid, {}).get("question", "").lower():
                mid = 0
            out[key(r)] = mid
        return out

    for attempt in range(3):                         # batches sometimes drop items: re-ask the missing ones
        todo = [r for r in rows if key(r) not in cache]
        if not todo:
            break
        batches = [todo[i:i + 20] for i in range(0, len(todo), 20)]
        print(f"pass {attempt + 1}: {len(todo)} objections in {len(batches)} batches")
        with ThreadPoolExecutor(8) as ex:
            for res in ex.map(run, batches):
                cache.update(res)
        json.dump(cache, open(CACHE, "w", encoding="utf-8"), indent=0)

    for r in rows:
        r["mid"] = cache.get(key(r), 0)
        r["strength"] = int(r["strength"] or 0)
    hits = defaultdict(list)
    for r in rows:
        hits[r["mid"]].append(r)

    wb = Workbook()
    head = PatternFill("solid", fgColor="1F3864")
    wrap = Alignment(wrap_text=True, vertical="top")

    def sheet(ws, cols, widths):
        ws.append(cols)
        for c in ws[1]:
            c.font, c.fill = Font(bold=True, color="FFFFFF"), head
        for i, w in enumerate(widths):
            ws.column_dimensions[chr(65 + i)].width = w
        ws.freeze_panes = "A2"

    # Coverage
    ws = wb.active
    ws.title = "Coverage"
    sheet(ws, ["Master #", "Stage", "Master question", "Objections", "Avg strength", "Strong (4-5)",
               "Atheist", "Christian", "Status", "Strongest objections (steelman)"], [9, 22, 55, 11, 11, 11, 9, 10, 16, 100])
    fills = {"HOT": "F8CBAD", "ASKED": "FFF2CC", "QUIET": "E2EFDA"}
    for m in master:
        h = hits.get(m["id"], [])
        strong = sum(r["strength"] >= 4 for r in h)
        status = "HOT" if strong >= 5 or len(h) >= 40 else "ASKED" if h else "QUIET"
        top = sorted(h, key=lambda r: -r["strength"])[:3]
        ws.append([m["id"], m["stage"], m["question"], len(h),
                   round(sum(r["strength"] for r in h) / len(h), 1) if h else None, strong,
                   sum(r["side"] == "atheist" for r in h), sum(r["side"] == "christian" for r in h), status,
                   "\n".join(f'[{r["strength"]}] {r["steelman"]}' for r in top)])
        for c in ws[ws.max_row]:
            c.alignment = wrap
        ws.cell(ws.max_row, 9).fill = PatternFill("solid", fgColor=fills[status])
    ws.auto_filter.ref = ws.dimensions

    # Gaps
    gs = wb.create_sheet("Gaps")
    sheet(gs, ["Category", "Sub-type", "Count", "Max strength", "Strongest steelman", "Example quote"], [24, 45, 8, 12, 90, 60])
    gaps = defaultdict(list)
    for r in hits.get(0, []):
        gaps[(r["category"], r["sub_type"])].append(r)
    for (cat, sub), g in sorted(gaps.items(), key=lambda kv: (-max(r["strength"] for r in kv[1]), -len(kv[1]))):
        top = max(g, key=lambda r: r["strength"])
        gs.append([cat, sub, len(g), top["strength"], top["steelman"], top["quote"]])
        for c in gs[gs.max_row]:
            c.alignment = wrap
    gs.auto_filter.ref = gs.dimensions

    # Gap summary: which kinds of objection the chain has no question for
    ss = wb.create_sheet("Gap summary", 1)
    sheet(ss, ["Category", "Unmatched objections", "Strong (4-5)", "Matched", "% unmatched", "Strongest unmatched sub-types"],
          [26, 14, 12, 10, 12, 110])
    cats = defaultdict(lambda: [0, 0, 0, []])
    for r in rows:
        c = cats[r["category"]]
        if r["mid"]:
            c[2] += 1
        else:
            c[0] += 1
            c[1] += r["strength"] >= 4
            c[3].append(r)
    for cat, (n, strong, matched, g) in sorted(cats.items(), key=lambda kv: -kv[1][0]):
        subs = list(dict.fromkeys(r["sub_type"] for r in sorted(g, key=lambda r: -r["strength"])))[:8]
        ss.append([cat, n, strong, matched, f"{100 * n / (n + matched):.0f}%", "; ".join(subs)])
        for c in ss[ss.max_row]:
            c.alignment = wrap

    # Objections
    os_ = wb.create_sheet("Objections")
    sheet(os_, ["Master #", "Master question", "Strength", "Category", "Sub-type", "Side", "Channel", "Quote", "Steelman", "Source file"],
          [9, 45, 9, 22, 35, 9, 20, 60, 80, 40])
    for r in sorted(rows, key=lambda r: (r["mid"] or 9999, -r["strength"])):
        m = by_id.get(r["mid"])
        os_.append([r["mid"] or None, m["question"] if m else "(no match)", r["strength"], r["category"], r["sub_type"],
                    r["side"], r["channel"], r["quote"], r["steelman"], r["source_file"]])
    os_.auto_filter.ref = os_.dimensions

    wb.save(OUT)
    st = Counter("HOT" if sum(r["strength"] >= 4 for r in hits.get(m["id"], [])) >= 5 or len(hits.get(m["id"], [])) >= 40
                 else "ASKED" if hits.get(m["id"]) else "QUIET" for m in master)
    print(f"{len(rows)} objections: {len(rows) - len(hits.get(0, []))} matched, {len(hits.get(0, []))} gaps "
          f"in {len(gaps)} sub-types | masters: {dict(st)} -> {OUT}")


if __name__ == "__main__":
    main()
