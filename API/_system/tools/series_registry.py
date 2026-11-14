"""The one series registry: \\\\192.168.2.50\\h_hp\\Desktop\\Series_Multimedia_Master.xlsx, sheet "Series Registry".

Rule (David, 2026-11-06): anything with more than one paper, or one really good paper, gets a registry entry, and
entries must never contradict each other. Naming rule from the workbook's own Instructions sheet: a unique 3-4 letter
search code + the full descriptive series name. A new code is a search label, not admission of a canonical series.

    from series_registry import load, resolve, check_new, add
    python series_registry.py check                  # report contradictions already in the registry
    python series_registry.py add <rows.json>        # validate, back up, append (refuses any contradiction)

Contradictions refused on add: duplicate code; code not 3-4 letters; duplicate full name; an alias already claimed by
another code; an alias equal to another series' code or name. Placeholder aliases ("Notebook source export",
"Notebook export: ...") are descriptions, not aliases, and are ignored.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "10_FIS" / "104_CANON_CLASSIFY" / "BACKSIDE"))
from path_guard import check  # noqa: E402

REGISTRY = Path(check(r"\\192.168.2.50\h_hp\Desktop\Series_Multimedia_Master.xlsx", network_intended=True))
SHEET = "Series Registry"
PLACEHOLDER = re.compile(r"^(notebook (source )?export\b.*)$", re.I)


def key(s) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).strip()


def aliases_of(cell) -> list[str]:
    return [a.strip() for a in str(cell or "").split(";") if a.strip() and not PLACEHOLDER.match(a.strip())]


def load() -> list[dict]:
    import openpyxl
    ws = openpyxl.load_workbook(REGISTRY, read_only=True, data_only=True)[SHEET]
    rows = list(ws.iter_rows(values_only=True))
    hdr = [str(h) for h in rows[0]]
    return [dict(zip(hdr, r)) for r in rows[1:] if r and r[0]]


def resolve(text: str, rows: list[dict] | None = None) -> dict | None:
    """Find the series a code, name, alias, or folder name refers to (exact key match only)."""
    k = key(text)
    for r in rows or load():
        names = [r["Code"], r["Full series name"], *aliases_of(r["Older aliases"])]
        if k and k in {key(n) for n in names}:
            return r
    return None


def contradictions(rows: list[dict]) -> list[str]:
    out, seen_code, seen_name, seen_alias = [], {}, {}, {}
    for r in rows:
        code, name = str(r["Code"]).strip().upper(), key(r["Full series name"])
        if not re.fullmatch(r"[A-Z0-9]{3,4}", code):
            out.append(f"code '{code}' is not 3-4 letters/digits")
        if code in seen_code:
            out.append(f"duplicate code {code}")
        if name and name in seen_name:
            out.append(f"duplicate series name '{r['Full series name']}' ({seen_name[name]} and {code})")
        seen_code[code], seen_name[name] = True, code
        for a in aliases_of(r["Older aliases"]):
            if key(a) in seen_alias and seen_alias[key(a)] != code:
                out.append(f"alias '{a}' claimed by {seen_alias[key(a)]} and {code}")
            seen_alias[key(a)] = code
    for r in rows:
        code = str(r["Code"]).strip().upper()
        for a in aliases_of(r["Older aliases"]):
            for other in rows:
                oc = str(other["Code"]).strip().upper()
                if oc != code and key(a) in (key(oc), key(other["Full series name"])):
                    out.append(f"alias '{a}' of {code} equals the code/name of {oc}")
    return sorted(set(out))


def add(new_rows: list[dict]) -> list[str]:
    import openpyxl
    existing = load()
    problems = [p for p in contradictions(existing + new_rows) if p not in contradictions(existing)]
    if problems:
        return problems
    backup = REGISTRY.with_name(f"{REGISTRY.stem}.backup_{datetime.now():%Y%m%d_%H%M%S}{REGISTRY.suffix}")
    shutil.copy2(REGISTRY, backup)
    wb = openpyxl.load_workbook(REGISTRY)
    ws = wb[SHEET]
    hdr = [c.value for c in ws[1]]
    for r in new_rows:
        ws.append([r.get(h, "") for h in hdr])
    wb.save(REGISTRY)
    return []


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "check":
        rows = load()
        c = contradictions(rows)
        print(f"{len(rows)} series | contradictions: {len(c)}")
        for x in c:
            print("  -", x)
    elif cmd == "add":
        new = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        res = add(new)
        print("REFUSED:\n  - " + "\n  - ".join(res) if res else f"added {len(new)} series (backup written next to the registry)")
