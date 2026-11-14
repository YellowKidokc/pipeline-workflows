"""Turn a 104 run into a readable FIT REPORT: how a folder WOULD sit in the 12_CANONIZATION system.

Read-only. Moves nothing, copies nothing. Writes FIT_REPORT.md next to the run's classifications.jsonl.

    python fit_report.py                 latest run in OUTBOX
    python fit_report.py <run folder>
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

FRONT = Path(__file__).resolve().parents[1]
TAXONOMY = next(p for p in Path(__file__).resolve().parents if (p / "_system").is_dir()) / "_system" / "config" \
    / "canonization_taxonomy.json"
LIB_TITLES = {"00_INBOX": "00 Inbox (unsure)", "01_PRODUCTION": "01 Production Library — what communicates",
              "02_CANONIZATION": "02 Canonization Library — what asserts, tests, or challenges",
              "03_CANON": "03 Canon Library — admitted by David's ruling"}


def main() -> int:
    run = Path(sys.argv[1]) if len(sys.argv) > 1 else sorted(p for p in (FRONT / "OUTBOX").iterdir() if p.is_dir())[-1]
    rows = [json.loads(line) for line in (run / "classifications.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()]
    cats = {c["code"]: c for c in json.loads(TAXONOMY.read_text(encoding="utf-8"))["categories"]}
    root = Path(rows[0]["file"]).parent
    for r in rows:
        while not str(Path(r["file"])).startswith(str(root)):
            root = root.parent
    by_code = defaultdict(list)
    for r in rows:
        by_code[r["primary_code"]].append(r)
    objects = [o for r in rows for o in r.get("candidate_objects", [])]
    obj_types = Counter(o["type"] for o in objects)
    verbatim = sum(1 for o in objects if o.get("verbatim"))
    model_rows = [r for r in rows if r.get("tier") == "model"]
    confident = sum(1 for r in model_rows if r.get("confidence", 0) >= 0.7)
    unsure = by_code.get("00", [])
    flagged = [r for r in rows if r.get("flags")]

    L = [f"# FIT REPORT — how `{root.name}` would sit in the 12_CANONIZATION system", "",
         "**Read-only trial.** Nothing was moved, copied, or edited. This shows where each file WOULD go and what",
         "candidate objects are inside it. Every object is `CANDIDATE_DRAFT — NOT ADMITTED`; nothing can reach 03 "
         "without David's ruling.", "",
         "## At a glance", "",
         f"- **{len(rows)} files** — {len(rows) - len(model_rows)} sorted by simple rules (code, data, media, "
         f"receipts), {len(model_rows)} read by the model.",
         f"- **Clean fit:** {confident} of {len(model_rows)} model-read files placed with confidence ≥ 0.7.",
         f"- **Unsure (00 Inbox):** {len(unsure)} files. **Flagged for a look:** {len(flagged)}.",
         f"- **Candidate objects found inside the files:** {len(objects)} "
         f"({', '.join(f'{n} {t.lower()}' for t, n in obj_types.most_common())}); "
         f"{verbatim} of them quoted word-for-word from the source.", "",
         "## The folder as it would look", "", "```"]
    for lib in ("00_INBOX", "01_PRODUCTION", "02_CANONIZATION"):
        codes = sorted(c for c in by_code if cats[c]["library"] == lib)
        if not codes:
            continue
        L.append(LIB_TITLES[lib])
        for c in codes:
            L.append(f"  {cats[c]['folder']:<52} {len(by_code[c]):>4} files")
    L += ["```", "", "## Inside the files: the candidate objects (what 02 would receive)", "",
          "| Type | Would go to | Count |", "|---|---|---|"]
    folder_of = {"CLAIM": "02A", "EVIDENCE": "02B", "PROOF": "02C", "PROCESS": "02D", "AXIOM_DEFINITION": "02I",
                 "BRIDGE": "02E", "PREDICTION": "02F", "OBJECTION": "02G", "RULING": "02H"}
    for t, n in obj_types.most_common():
        code = folder_of.get(t, "?")
        L.append(f"| {t} | {cats[code]['folder'] if code in cats else '?'} | {n} |")

    L += ["", "## Each category, with examples", ""]
    for c in sorted(by_code, key=lambda k: (-len(by_code[k]), k)):
        group = by_code[c]
        L += [f"### {cats[c]['folder']} — {len(group)} files", f"*{cats[c]['goes_here']}*", ""]
        for r in sorted(group, key=lambda r: -r.get("confidence", 0))[:5]:
            L.append(f"- `{Path(r['file']).relative_to(root)}` — {r.get('reason', '')[:140]}")
        if len(group) > 5:
            L.append(f"- … and {len(group) - 5} more")
        L.append("")

    L += ["## Where the system strains (worth knowing before adopting it)", ""]
    if unsure:
        L.append(f"**Did not fit anywhere confidently ({len(unsure)}):**")
        L += [f"- `{Path(r['file']).relative_to(root)}` — {', '.join(r.get('flags', [])) or r.get('reason', '')[:120]}"
              for r in unsure[:25]]
        L.append("")
    low = sorted((r for r in model_rows if r.get("confidence", 1) < 0.6 and r["primary_code"] != "00"),
                 key=lambda r: r["confidence"])
    if low:
        L.append(f"**Placed, but with low confidence ({len(low)}):**")
        L += [f"- `{Path(r['file']).relative_to(root)}` → {r['primary_code']} ({r['confidence']:.2f}) — "
              f"{r.get('reason', '')[:110]}" for r in low[:25]]
        L.append("")
    split = Counter(Path(r["file"]).relative_to(root).parts[0] for r in rows if len(Path(r["file"]).relative_to(root).parts) > 1)
    spread = []
    for top in split:
        codes = Counter(r["primary_code"] for r in rows if Path(r["file"]).relative_to(root).parts[0] == top)
        if len(codes) > 1:
            spread.append((top, codes))
    if spread:
        L.append("**Current folders whose files would scatter across several categories:**")
        for top, codes in sorted(spread, key=lambda x: -sum(x[1].values()))[:12]:
            L.append(f"- `{top}/` → " + ", ".join(f"{c} ×{n}" for c, n in codes.most_common()))
        L.append("")
    L += ["## Bottom line", "",
          "This report is evidence for a decision, not a decision. Adopting the system would mean keeping each paper in",
          "01 and pulling its claims out into 02 as separate candidate objects. Nothing above has been done."]
    out = run / "FIT_REPORT.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
