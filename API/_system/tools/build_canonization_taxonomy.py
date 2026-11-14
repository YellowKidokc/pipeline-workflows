"""Compile the 12_CANONIZATION folder READMEs into one machine-readable classification taxonomy.

The READMEs are the source of truth. This only reads them; it never edits the vault.
Output: _system/config/canonization_taxonomy.json  (regenerate after any README changes; do not hand-edit).

Each category gets: code, folder, library, title, status, definition, goes_here, does_not_go_here
(item + route_to codes). Both README styles are parsed: bullet lists ("- x → `code`") and inline
sentences ("x (`code`), y (`code`)"). Routes that name a code missing from the taxonomy are reported.

    python build_canonization_taxonomy.py            build + report
    python build_canonization_taxonomy.py --check    report only, write nothing
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

VAULT = Path(r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\12_CANONIZATION")
OUT = Path(__file__).resolve().parents[1] / "config" / "canonization_taxonomy.json"
LIBRARIES = {"0": "00_INBOX", "1": "01_PRODUCTION", "2": "02_CANONIZATION", "3": "03_CANON"}


def field(text: str, name: str) -> str:
    m = re.search(rf'^{name}:\s*"?([^"\n]+)', text, re.M)
    return m.group(1).strip() if m else ""


def exclusions(section: str) -> list[dict]:
    items = []
    bullets = [line.strip() for line in section.splitlines() if line.strip().startswith("-")]
    if bullets:
        for line in bullets:
            m = re.match(r"-\s*(.*?)\s*→\s*(.*)", line)
            if m:
                items.append({"item": m.group(1), "route_to": re.findall(r"`([^`]+)`", m.group(2)) or [m.group(2)]})
            else:
                items.append({"item": line[1:].strip(), "route_to": []})
        return items
    sentence = section.strip().splitlines()[0].strip().rstrip(".") if section.strip() else ""
    for part in re.split(r",\s*(?:or\s+)?|\s+or\s+", sentence):
        codes = re.findall(r"`([^`]+)`", part)
        item = re.sub(r"\(\s*`[^`]+`\s*\)", "", part).strip(" ,.")
        if item:
            items.append({"item": item, "route_to": codes})
    return items


def parse(folder: Path) -> dict:
    text = (folder / "README.md").read_text(encoding="utf-8-sig")
    body = re.sub(r"(?s)^---.*?---\n", "", text)
    m = re.search(r"(?s)##\s*Goes here / Does not go here\s*(.*)", body)
    definition = re.sub(r"^#.*\n", "", (body[: m.start()] if m else body).strip()).strip()
    goes, excl = "", []
    if m:
        sec = m.group(1)
        g = re.search(r"\*\*Goes here:\*\*\s*(.*)", sec)
        goes = g.group(1).strip() if g else ""
        n = re.search(r"(?s)\*\*Does not go here:\*\*\s*(.*)", sec)
        excl = exclusions(n.group(1)) if n else []
    return {"code": folder.name.split("_")[0], "folder": folder.name, "library": LIBRARIES[folder.name[1]],
            "title": field(text, "title").replace(" — README", "").strip() or folder.name,
            "status": field(text, "status"), "definition": definition, "goes_here": goes,
            "does_not_go_here": excl}


def main() -> int:
    folders = sorted(p for p in VAULT.iterdir() if p.is_dir() and re.match(r"0\d[A-Z]?_", p.name))
    missing = [p.name for p in folders if not (p / "README.md").is_file()]
    cats = [parse(p) for p in folders if (p / "README.md").is_file()]
    codes = {c["code"] for c in cats}
    stale = sorted({(c["code"], r) for c in cats for e in c["does_not_go_here"] for r in e["route_to"]
                    if re.match(r"^\d\d[A-Z]?(_|$)", r) and r.split("_")[0].split("/")[0] not in codes})
    print(f"{len(cats)} categories from {VAULT}")
    print(f"missing README: {missing or 'none'}")
    print(f"no goes_here: {[c['folder'] for c in cats if not c['goes_here']] or 'none'}")
    print(f"routes to codes not in the taxonomy: {stale or 'none'}")
    if "--check" in sys.argv:
        return 0
    OUT.write_text(json.dumps({"source": str(VAULT), "generated": date.today().isoformat(),
                               "note": "Compiled from the 12_CANONIZATION folder READMEs, which are the source of "
                                       "truth. Regenerate with _system/tools/build_canonization_taxonomy.py; do not "
                                       "hand-edit.",
                               "stale_routes": [list(s) for s in stale], "categories": cats},
                              indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
