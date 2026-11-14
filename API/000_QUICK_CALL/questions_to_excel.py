"""Pull every question out of a folder of Markdown files into one Excel workbook, grouped by meaning.

Every phrasing is kept (with file, line and heading so you can get back to it); phrasings that ask the
same thing share a Group number, so you can sort, pick the best wording, and set an order.

Sheets:
  Questions  - one row per phrasing: Group, Order (blank, for you), Question, Q-ID, file, line, heading, link
  Groups     - one row per group: the representative wording, how many phrasings, which files
  Sources    - one row per file with its question count

Usage: python questions_to_excel.py <folder> [out.xlsx] [--threshold 0.35]
"""
import math
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

args = [a for a in sys.argv[1:] if not a.startswith("--")]
THRESHOLD = float(sys.argv[sys.argv.index("--threshold") + 1]) if "--threshold" in sys.argv else 0.35
if "--threshold" in sys.argv:
    args.remove(sys.argv[sys.argv.index("--threshold") + 1])
FOLDER = Path(args[0])
OUT = Path(args[1]) if len(args) > 1 else FOLDER / "ALL_QUESTIONS.xlsx"

STOP = set("""the a an of and or to in is as for on with by it be not are was were do does did you your
your i we our they them their that this these those what why how who which when where if then than
there here just so can could would should will shall has have had any all some no yes me my he his
she her its about into from at up out""".split())
SCRIPTURE = re.compile(r"(\d )?[A-Z][a-z]+ \d+:\d+|(thy|thou|hath|ye)")
QID = re.compile(r"`?(Q-[A-Z0-9-]+|Q\d{2})`?")


def clean(s):
    s = re.sub(r"\[\[([^\]|]+\|)?([^\]]+)\]\]", r"\2", s)       # [[link|text]]
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)               # [text](url)
    s = re.sub(r"[*_`>#|]+", " ", s)
    s = re.sub(r"^\s*([-+]|\d+[.)])\s+", "", s)
    s = re.sub(r"tag::\w+::[0-9a-f-]+::", "", s)                     # Obsidian tag ids
    s = re.sub(r"^[^\w\"'“]+", "", s)                             # status emoji etc.
    s = re.sub(r"^(Question|Step|Q|O|C|CLAIM)\s*[-\w]*\d+\]?\s*(--+|—|:|\.)?\s*", "", s)   # "Question 17 --", "Q3 --"
    s = re.sub(r"^(Q-[A-Z0-9-]+)\s+", "", s)
    s = re.sub(r"^(Objection prevented|The objection|The question( is)?|Ask( a simple question)?|id\W+\w+\W+text)\W*", "", s, flags=re.I)
    return re.sub(r"\s+", " ", s).strip(" -—:\"'“”")


def extract(path):
    rows, heading = [], ""
    for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if line.startswith("#"):
            heading = clean(line)
        if "?" not in line:
            continue
        qid = (QID.search(line) or [None, ""])[1] if QID.search(line) else ""
        cells = line.split("|") if line.strip().startswith("|") else [line]
        for cell in cells:
            for sent in re.findall(r"[^.?!\n]*\?", cell):
                q = clean(sent)
                if SCRIPTURE.search(sent):
                    continue
                if 12 <= len(q) <= 300 and len(q.split()) >= 3 and not q.lower().startswith("http"):
                    rows.append({"question": q + ("" if q.endswith("?") else "?"), "qid": qid,
                                 "file": str(path.relative_to(FOLDER)), "path": str(path),
                                 "line": n, "heading": heading})
    return rows


def tokens(s):
    return [w[:-1] if w.endswith("s") and len(w) > 4 else w
            for w in re.findall(r"[a-z]{3,}", s.lower()) if w not in STOP]


def group(rows):
    docs = [Counter(tokens(r["question"])) for r in rows]
    df = Counter(w for d in docs for w in d)
    n = len(docs)
    vecs = []
    for d in docs:
        v = {w: c * math.log((n + 1) / (df[w] + 1)) for w, c in d.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1
        vecs.append({w: x / norm for w, x in v.items()})
    groups = []  # [centroid, members]
    for i in sorted(range(n), key=lambda i: len(rows[i]["question"])):   # shortest phrasing seeds a group
        best, best_sim = None, THRESHOLD
        for g in groups:
            sim = sum(x * g[0].get(w, 0) for w, x in vecs[i].items())
            if sim > best_sim:
                best, best_sim = g, sim
        if best is None:
            groups.append([dict(vecs[i]), [i]])
        else:
            best[1].append(i)
            k, c = len(best[1]), best[0]
            for w in set(c) | set(vecs[i]):
                c[w] = (c.get(w, 0) * (k - 1) + vecs[i].get(w, 0)) / k
    groups.sort(key=lambda g: -len(g[1]))
    for gid, g in enumerate(groups, 1):
        for i in g[1]:
            rows[i]["group"] = gid
    return rows


def style(ws, widths):
    head = PatternFill("solid", fgColor="1F3864")
    for c in ws[1]:
        c.font, c.fill = Font(bold=True, color="FFFFFF"), head
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


def main():
    files = [p for p in sorted(FOLDER.rglob("*.md")) if ".parts" not in str(p) and "_all_versions" not in str(p)
             and not p.name.startswith("ALL_20_FULL")]   # concatenation of the per-folder GOD_IS files
    rows = [r for f in files for r in extract(f)]
    rows = group(rows)
    by_group = defaultdict(list)
    for r in rows:
        by_group[r["group"]].append(r)

    wb = Workbook()
    ws = wb.active
    ws.title = "Questions"
    ws.append(["Group", "Order", "Phrasings in group", "Question", "Q-ID", "File", "Line", "Heading", "Open"])
    band = [PatternFill("solid", fgColor="FFFFFF"), PatternFill("solid", fgColor="EEF3FA")]
    for gid in sorted(by_group):
        for r in sorted(by_group[gid], key=lambda r: (r["file"], r["line"])):
            ws.append([gid, None, len(by_group[gid]), r["question"], r["qid"], r["file"], r["line"], r["heading"], "open"])
            link = ws.cell(ws.max_row, 9)
            link.hyperlink, link.font = "file:///" + r["path"].replace("\\", "/"), Font(color="0563C1", underline="single")
            for c in ws[ws.max_row][:8]:
                c.fill = band[gid % 2]
            ws.cell(ws.max_row, 4).alignment = Alignment(wrap_text=True, vertical="top")
    style(ws, [8, 8, 10, 80, 22, 40, 7, 40, 7])

    gs = wb.create_sheet("Groups")
    gs.append(["Group", "Order", "Phrasings", "Representative question", "Q-IDs", "Files", "Other phrasings (first 5)"])
    for gid in sorted(by_group):
        g = by_group[gid]
        rep = min(g, key=lambda r: len(r["question"]))["question"]
        others = list(dict.fromkeys(r["question"] for r in g if r["question"] != rep))[:5]
        gs.append([gid, None, len(g), rep, ", ".join(sorted({r["qid"] for r in g if r["qid"]})),
                   ", ".join(sorted({r["file"] for r in g})), "\n".join(others)])
        for col in (4, 6, 7):
            gs.cell(gs.max_row, col).alignment = Alignment(wrap_text=True, vertical="top")
    style(gs, [8, 8, 10, 60, 22, 45, 80])

    ss = wb.create_sheet("Sources")
    ss.append(["File", "Questions"])
    for f, n in Counter(r["file"] for r in rows).most_common():
        ss.append([f, n])
    style(ss, [80, 10])

    wb.save(OUT)
    print(f"{len(files)} files -> {len(rows)} phrasings in {len(by_group)} groups -> {OUT}")


if __name__ == "__main__":
    main()
