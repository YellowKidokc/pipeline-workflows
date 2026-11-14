"""Classify a folder into David's NEW vault (Desktop\\THEOPHYSICS_VAULT) — v2, after the first run's reviews.

PROPOSES ONLY. Nothing moves. Uses compact_digest.py's digests (run that first on the same folder).

v2 contract (from the 2026-11-06 reviews of v1):
  ONE PHYSICAL HOME   chosen by ID from the physical sections only (00 30 40-candidate 50 60 80 90 99).
                      10_ACTIVE_EFFORTS, 20_KNOWLEDGE_ATLAS, 70_PEOPLE_AND_WORLDVIEWS are VIEWS: tags, never a home.
  IDS, NOT PATHS      the model picks numbered IDs; an unknown ID is rejected to 99/04 with a visible flag;
                      no answer is a visible classifier failure (99/04). Zero invented paths are possible.
  LOW CONFIDENCE      conf < 0.6 -> 99/02_LOW_CONFIDENCE_CLASSIFICATION; the model's pick is kept as the alternative.
  NO CANON            40_CANONIZATION/03_CANON_LIBRARY and 02_CANONIZATION_LIBRARY are not offered (ruling required).
  REGISTRIES          classified by what they GOVERN, not by the word "registry".
  NO COLLISIONS       a destination keeps the file's relative path under the chosen folder, so two sources can
                      never share a target; the plan is checked for duplicate targets before it is written.
  TWINS               name-twins of a representative: byte-identical -> 90/22_DUPLICATE_OCCURRENCES;
                      different content -> 99/18_VERSION_FAMILIES. They never follow the representative blindly.
  PATH GUARD          every destination passes path_guard.check (lost-UNC-prefix negative control).

Writes OUTBOX/_newvault/<folder>_<stamp>/: NEW_VAULT_PREVIEW.html, placements.jsonl, move_plan.json (all "PD"),
receipts.jsonl, CONTRACT_CHECK.md.

    python newvault_classify.py <folder> [--dry-run]
"""
from __future__ import annotations

import hashlib
import html
import json
import os
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SYSTEM_DIR = next(p for p in HERE.parents if (p / "_system").is_dir()) / "_system"
sys.path.insert(0, str(SYSTEM_DIR))
sys.path.insert(0, str(HERE))
from engine import llm  # noqa: E402
from path_guard import check as guard  # noqa: E402

FRONT = HERE.parent
VAULT = Path(r"\\192.168.2.50\h_hp\Desktop\THEOPHYSICS_VAULT")
VERSION = "newvault-v2"
BATCH = 30
CONF_FLOOR = 0.6
LOW_CONF = "99_REVIEW_AND_QUARANTINE/01_CLASSIFICATION_ISSUES/02_LOW_CONFIDENCE_CLASSIFICATION"
NEEDS_HUMAN = "99_REVIEW_AND_QUARANTINE/04_NEEDS_REVIEW/04_NEEDS_HUMAN_DECISION"
DUPLICATES = "90_ARCHIVE_AND_RECOVERY/22_STRAYS_AND_DUPLICATES/22_DUPLICATE_OCCURRENCES"
VERSIONS = "99_REVIEW_AND_QUARANTINE/15_DUPLICATES_AND_COLLISIONS/18_VERSION_FAMILIES"
UNREADABLE = "99_REVIEW_AND_QUARANTINE/21_MISSING_BROKEN_EMPTY/26_UNREADABLE_FILES"
VIEW_TOPS = ("10_ACTIVE_EFFORTS", "20_KNOWLEDGE_ATLAS", "70_PEOPLE_AND_WORLDVIEWS")
NOT_OFFERED = ("40_CANONIZATION/02_CANONIZATION_LIBRARY", "40_CANONIZATION/03_CANON_LIBRARY")
RULES = {
    ".json": "60_MEDIA_AND_DATA/06_DATA_FILES/08_STRUCTURED_DATA/JSON", ".jsonl": "60_MEDIA_AND_DATA/06_DATA_FILES/08_STRUCTURED_DATA/JSONL",
    ".csv": "60_MEDIA_AND_DATA/06_DATA_FILES/08_STRUCTURED_DATA/CSV", ".yaml": "60_MEDIA_AND_DATA/06_DATA_FILES/08_STRUCTURED_DATA/YAML",
    ".yml": "60_MEDIA_AND_DATA/06_DATA_FILES/08_STRUCTURED_DATA/YAML", ".xml": "60_MEDIA_AND_DATA/06_DATA_FILES/08_STRUCTURED_DATA/XML",
    ".xlsx": "60_MEDIA_AND_DATA/06_DATA_FILES/06_SPREADSHEETS", ".xls": "60_MEDIA_AND_DATA/06_DATA_FILES/06_SPREADSHEETS",
    ".sqlite": "60_MEDIA_AND_DATA/06_DATA_FILES/07_DATABASES/SQLITE", ".db": "60_MEDIA_AND_DATA/06_DATA_FILES/07_DATABASES/SQLITE",
    ".pdf": "60_MEDIA_AND_DATA/01_MEDIA_FILES/05_PDFS", ".png": "60_MEDIA_AND_DATA/01_MEDIA_FILES/01_IMAGES/ORIGINALS",
    ".jpg": "60_MEDIA_AND_DATA/01_MEDIA_FILES/01_IMAGES/ORIGINALS", ".jpeg": "60_MEDIA_AND_DATA/01_MEDIA_FILES/01_IMAGES/ORIGINALS",
    ".gif": "60_MEDIA_AND_DATA/01_MEDIA_FILES/01_IMAGES/ORIGINALS", ".webp": "60_MEDIA_AND_DATA/01_MEDIA_FILES/01_IMAGES/ORIGINALS",
    ".svg": "60_MEDIA_AND_DATA/01_MEDIA_FILES/01_IMAGES/DIAGRAMS", ".mp3": "60_MEDIA_AND_DATA/01_MEDIA_FILES/02_AUDIO/FINAL_AUDIO",
    ".wav": "60_MEDIA_AND_DATA/01_MEDIA_FILES/02_AUDIO/ORIGINAL_RECORDINGS", ".m4a": "60_MEDIA_AND_DATA/01_MEDIA_FILES/02_AUDIO/ORIGINAL_RECORDINGS",
    ".mp4": "60_MEDIA_AND_DATA/01_MEDIA_FILES/03_VIDEO/FINAL_VIDEO", ".srt": "60_MEDIA_AND_DATA/01_MEDIA_FILES/04_TRANSCRIPTS/RAW",
    ".vtt": "60_MEDIA_AND_DATA/01_MEDIA_FILES/04_TRANSCRIPTS/RAW", ".py": "80_SYSTEM_TOOLS_AND_AUTOMATION/15_TOOLS_BY_LANGUAGE/15_PYTHON_TOOLS",
    ".ps1": "80_SYSTEM_TOOLS_AND_AUTOMATION/15_TOOLS_BY_LANGUAGE/17_POWERSHELL_TOOLS", ".bat": "80_SYSTEM_TOOLS_AND_AUTOMATION/15_TOOLS_BY_LANGUAGE/18_BATCH_LAUNCHERS",
    ".cmd": "80_SYSTEM_TOOLS_AND_AUTOMATION/15_TOOLS_BY_LANGUAGE/18_BATCH_LAUNCHERS", ".rs": "80_SYSTEM_TOOLS_AND_AUTOMATION/15_TOOLS_BY_LANGUAGE/16_RUST_TOOLS",
    ".js": "80_SYSTEM_TOOLS_AND_AUTOMATION/15_TOOLS_BY_LANGUAGE/19_WEB_TOOLS",
}


def tree_paths() -> list[str]:
    out = []
    for root, dirs, _ in os.walk(VAULT):           # os.walk: Path.rglob returns nothing on this UNC path
        for d in dirs:
            out.append(os.path.relpath(os.path.join(root, d), VAULT).replace("\\", "/"))
    return sorted(out)


SYSTEM = """You file documents into David Lowe's research vault (Theophysics / Faith Through Physics).
Each document gets exactly ONE physical home, chosen by ID from the PHYSICAL HOMES list, plus optional VIEW tags.
You may ONLY answer with IDs from the lists. Never write a path.

Physical homes: 00 orientation/navigation, 30 outside sources and research notes, 40_CANONIZATION/01_CANDIDATE
(claims, evidence, proofs, predictions being tested — never admitted canon), 50 finished/reader-facing production,
60 media and data, 80 tools, prompts, pipelines, 90 superseded or import leftovers, 99 genuinely needs a person.
Views (10 active efforts, 20 knowledge atlas, 70 people and worldviews) are TAGS for subjects, projects, people.

Registries and indexes: decide by WHAT THEY GOVERN, never by the word "registry":
  concept, subject, or idea registry -> a 20_KNOWLEDGE_ATLAS VIEW tag; physical home 00 navigation
  navigation or index registry -> 00_ORIENTATION_AND_INBOX/60_NAVIGATION
  canon admission or claim registry -> 40_CANONIZATION/01_CANDIDATE
  program, API, action, or configuration registry -> 80_SYSTEM_TOOLS_AND_AUTOMATION
  dataset registry -> 60_MEDIA_AND_DATA

Read every part of the digest: path, frontmatter, title, headings, opening, middle, closing, signals. The opening is
often background; the function may appear later. Confidence must be honest: below 0.6 means a person should decide.

Return only JSON:
{"placements": [{"file": "<exact file value>", "home_id": "P012", "alt_home_id": "P034", "view_ids": ["V005"],
  "role": "argument|evidence|proof|prediction|definition|index|story|explainer|notes|tool|data|source|receipt|other",
  "lifecycle": "draft|active|finished|superseded|reference", "canon_status": "none|candidate",
  "evidence": "a short phrase copied from the digest that decided it", "conf": 0.0,
  "uncertainty": "what would change the answer, or empty"}]}
One entry per digest, in order.
"""


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    folder = Path(sys.argv[1])
    dig_dir = FRONT / "OUTBOX" / "_digests" / folder.name
    digests = [json.loads(x) for x in (dig_dir / "digests.jsonl").read_text(encoding="utf-8").splitlines() if x]
    twins = [json.loads(x) for x in (dig_dir / "twins.jsonl").read_text(encoding="utf-8").splitlines() if x]
    tree = tree_paths()
    if not tree:
        print(f"STOP: no folders found under {VAULT}")
        return 1
    homes = [t for t in tree if not t.startswith(VIEW_TOPS) and not t.startswith(NOT_OFFERED)]
    views = [t for t in tree if t.startswith(VIEW_TOPS)]
    home_ids = {f"P{i:03d}": p for i, p in enumerate(homes, 1)}
    view_ids = {f"V{i:03d}": p for i, p in enumerate(views, 1)}
    all_files = [p for p in folder.rglob("*") if p.is_file() and p.name != ".fisnote"]
    prose_rel = {d["file"] for d in digests} | {t["dropped"] for t in twins}
    placements: dict[str, dict] = {}
    for p in all_files:
        rel = str(p.relative_to(folder))
        if rel in prose_rel:
            continue
        home = RULES.get(p.suffix.lower(), UNREADABLE)
        placements[rel] = {"file": rel, "home": home, "alt": "", "views": [], "conf": 0.9 if home != UNREADABLE else 0.3,
                           "why": f"{p.suffix.lower() or 'no extension'} file (rule)", "tier": "rule", "flags": []}
    batches = [digests[i:i + BATCH] for i in range(0, len(digests), BATCH)]
    print(f"{folder.name}: {len(all_files)} files | rule {len(placements)} | model {len(digests)} in {len(batches)} calls "
          f"| twins {len(twins)} | homes {len(homes)} / views {len(views)} (offered by ID)")
    if "--dry-run" in sys.argv:
        return 0

    system = (SYSTEM + "\nPHYSICAL HOMES:\n" + "\n".join(f"{k} {v}" for k, v in home_ids.items())
              + "\n\nVIEWS:\n" + "\n".join(f"{k} {v}" for k, v in view_ids.items()))
    receipts = []

    def run(batch):
        return llm.call_json([{"role": "system", "content": system},
                              {"role": "user", "content": json.dumps(batch, ensure_ascii=False)}],
                             temperature=0.1, max_tokens=8000, task="104:newvault-v2", station="104_CANON_CLASSIFY")

    with ThreadPoolExecutor(max_workers=6) as pool:
        for batch, (answer, result) in zip(batches, pool.map(run, batches)):
            receipts.append(llm.receipt(result, files=len(batch)))
            got = {a.get("file"): a for a in (answer or {}).get("placements", [])} if isinstance(answer, dict) else {}
            for d in batch:
                a, flags = got.get(d["file"]), []
                if a is None:
                    home, alt, conf = NEEDS_HUMAN, "", 0.0
                    flags.append("classifier_failure: no answer" if result.ok else f"classifier_failure: {result.error}")
                else:
                    hid, conf = str(a.get("home_id", "")), float(a.get("conf", 0) or 0)
                    alt = home_ids.get(str(a.get("alt_home_id", "")), "")
                    if hid not in home_ids:
                        home = NEEDS_HUMAN
                        flags.append(f"invalid_destination_id: {hid or '(empty)'}")
                    elif conf < CONF_FLOOR:
                        home, alt = LOW_CONF, home_ids[hid]
                        flags.append("low_confidence")
                    else:
                        home = home_ids[hid]
                bad_views = [v for v in (a or {}).get("view_ids", []) if v not in view_ids]
                if bad_views:
                    flags.append(f"invalid_view_ids: {','.join(map(str, bad_views))}")
                placements[d["file"]] = {
                    "file": d["file"], "title": d["title"], "home": home, "alt": alt, "conf": conf,
                    "views": [view_ids[v] for v in (a or {}).get("view_ids", []) if v in view_ids],
                    "role": (a or {}).get("role", ""), "lifecycle": (a or {}).get("lifecycle", ""),
                    "canon_status": (a or {}).get("canon_status", ""), "why": (a or {}).get("evidence", ""),
                    "uncertainty": (a or {}).get("uncertainty", ""), "tier": "model", "flags": flags}
            print(f"  call ok={result.ok} tokens={result.tokens}", flush=True)

    for t in twins:                                   # twins never follow blindly
        rep = placements.get(t["same_as"])
        same = sha(folder / t["dropped"]) == sha(folder / t["same_as"])
        placements[t["dropped"]] = {
            "file": t["dropped"], "home": DUPLICATES if same else VERSIONS, "alt": rep["home"] if rep else "",
            "conf": 0.95 if same else 0.5, "views": [], "tier": "twin", "flags": [],
            "why": f"{'byte-identical copy' if same else 'different version'} of {t['same_as']}"}

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = FRONT / "OUTBOX" / "_newvault" / f"{folder.name}_{stamp}"
    out.mkdir(parents=True, exist_ok=True)
    rows = sorted(placements.values(), key=lambda r: (r["home"], r["file"]))
    items, guard_failures = [], []
    for r in rows:
        dest = VAULT / r["home"] / r["file"]          # keep the relative path: two sources can never collide
        try:
            guard(str(dest), network_intended=True)
        except ValueError as exc:
            guard_failures.append(str(exc))
            continue
        items.append({"source_path": str(folder / r["file"]), "proposed_destination": str(dest), "status": "PD",
                      "reason": r["why"], "confidence": r["conf"], "flags": r["flags"]})
    dupes = [d for d, n in Counter(i["proposed_destination"].lower() for i in items).items() if n > 1]
    plan = {"schema": "vault-transfer-plan/1", "created_at": datetime.now(timezone.utc).isoformat(),
            "source_root": str(folder), "proposed_by": f"104 {VERSION}",
            "how_to_approve": "Change PD to APPROVED, then run apply_move_plan.py (dry run first).", "items": items}
    (out / "placements.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    (out / "receipts.jsonl").write_text("".join(json.dumps(r) + "\n" for r in receipts), encoding="utf-8")
    if not dupes and not guard_failures:
        (out / "move_plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
    flags = Counter(f.split(":")[0] for r in rows for f in r["flags"])
    in_views = sum(1 for r in rows if r["home"].startswith(VIEW_TOPS))
    in_canon = sum(1 for r in rows if r["home"].startswith(NOT_OFFERED))
    contract = [f"# Contract check — {VERSION}", "",
                f"- invented paths possible: **no** (IDs only); invalid IDs returned: **{flags.get('invalid_destination_id', 0)}**",
                f"- silent failures: **0** by construction; visible classifier failures: **{flags.get('classifier_failure', 0)}**",
                f"- low confidence routed to review: **{flags.get('low_confidence', 0)}**",
                f"- physical homes inside a VIEW section (10/20/70): **{in_views}** (must be 0)",
                f"- homes in canon libraries: **{in_canon}** (must be 0)",
                f"- duplicate destinations in the plan: **{len(dupes)}** (must be 0)",
                f"- path-guard rejections: **{len(guard_failures)}** (must be 0)",
                f"- move_plan.json written: **{'yes' if not dupes and not guard_failures else 'NO - contract failed'}**"]
    (out / "CONTRACT_CHECK.md").write_text("\n".join(contract) + "\n", encoding="utf-8")
    write_html(out, folder, rows, receipts)
    print("\n".join(contract[2:]))
    print(f"wrote {out}")
    return 0


def write_html(out: Path, folder: Path, rows: list[dict], receipts: list[dict]) -> None:
    by_home = defaultdict(list)
    for r in rows:
        by_home[r["home"]].append(r)
    tops = Counter(r["home"].split("/")[0] for r in rows)
    views = Counter(v.split("/")[0] + "/" + v.split("/")[1] if "/" in v else v for r in rows for v in r.get("views", []))
    tiers = Counter(r["tier"] for r in rows)
    tokens = sum(r.get("tokens", 0) for r in receipts)
    review = sum(1 for r in rows if r["home"].startswith("99_"))
    e = html.escape
    p = [f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>New Vault Preview v2 · {e(folder.name)}</title><style>
:root{{--plane:#f5f5f2;--surface:#fcfcfb;--ink:#0b0b0b;--muted:#77756f;--grid:#e1e0d9;--accent:#8257e6;--warn:#b45309}}
@media(prefers-color-scheme:dark){{:root{{--plane:#0e0e0d;--surface:#171716;--ink:#ecebe7;--muted:#8d8b84;--grid:#2a2a27;--warn:#f59e0b}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--plane);color:var(--ink);font:15px/1.5 system-ui,Segoe UI,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:28px 16px 80px}}h1{{font:600 30px/1.2 Georgia,serif;margin:0}}
.sub{{color:var(--muted);font-size:13px;margin:6px 0 20px}}.strip{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:18px}}
.kpi{{background:var(--surface);border:1px solid var(--grid);border-radius:10px;padding:14px}}.kpi b{{display:block;font:600 24px Georgia,serif}}.kpi span{{color:var(--muted);font-size:12.5px}}
details{{background:var(--surface);border:1px solid var(--grid);border-radius:10px;margin:0 0 8px;padding:10px 14px}}
summary{{cursor:pointer;font-weight:600}}summary small{{color:var(--muted);font-weight:400;margin-left:6px}}
table{{width:100%;border-collapse:collapse;margin-top:8px;font-size:13px}}td,th{{padding:5px 8px;border-top:1px solid var(--grid);text-align:left;vertical-align:top}}
th{{color:var(--muted);font-weight:500}}.m{{color:var(--muted);font-size:12px}}.flag{{color:var(--warn)}}
h2{{font:600 20px Georgia,serif;margin:26px 0 10px}}.bar{{height:8px;background:var(--accent);border-radius:4px}}td.path{{word-break:break-all}}</style></head><body><main>
<h1>New vault preview v2 · {e(folder.name)}</h1>
<div class="sub">One physical home per file; 10 / 20 / 70 are views (tags), never homes · proposal only, nothing has moved · {datetime.now():%b %d, %Y %H:%M}</div>
<div class="strip"><div class="kpi"><b>{len(rows)}</b><span>files</span></div><div class="kpi"><b>{tiers.get('model', 0)}</b><span>read by the model</span></div>
<div class="kpi"><b>{tiers.get('twin', 0)}</b><span>twins (duplicate or version family)</span></div><div class="kpi"><b>{tiers.get('rule', 0)}</b><span>by file type</span></div>
<div class="kpi"><b>{review}</b><span>sent to a person (99)</span></div><div class="kpi"><b>{tokens:,}</b><span>tokens</span></div></div>
<h2>Physical homes by section</h2>"""]
    for top, n in tops.most_common():
        p.append(f'<div style="display:grid;grid-template-columns:300px 1fr 50px;gap:10px;align-items:center;margin:4px 0"><span>{e(top)}</span>'
                 f'<div class="bar" style="width:{100 * n / max(tops.values()):.0f}%"></div><span>{n}</span></div>')
    if views:
        p.append("<h2>View tags (links, not locations)</h2>")
        for v, n in views.most_common(25):
            p.append(f'<div style="display:grid;grid-template-columns:420px 1fr 50px;gap:10px;align-items:center;margin:3px 0"><span>{e(v)}</span>'
                     f'<div class="bar" style="opacity:.55;width:{100 * n / max(views.values()):.0f}%"></div><span>{n}</span></div>')
    p.append("<h2>Every physical home</h2>")
    for home in sorted(by_home, key=lambda h: (-len(by_home[h]), h)):
        items = by_home[home]
        p.append(f"<details><summary>{e(home)}<small>{len(items)} files</small></summary><table>"
                 "<tr><th>File (current path)</th><th>Why / evidence</th><th>Alt. home</th><th>Conf.</th></tr>")
        for r in items:
            fl = "".join(f'<div class="flag">⚠ {e(f)}</div>' for f in r.get("flags", []))
            meta = " · ".join(x for x in (r.get("role", ""), r.get("lifecycle", ""), r.get("canon_status", "")) if x)
            vw = "".join(f'<div class="m">view: {e(v)}</div>' for v in r.get("views", []))
            un = f'<div class="m">uncertain: {e(r["uncertainty"])}</div>' if r.get("uncertainty") else ""
            p.append(f'<tr><td class="path">{e(r["file"])}<div class="m">{r["tier"]}{" · " + e(meta) if meta else ""}</div>{vw}</td>'
                     f'<td>{e(r.get("why", ""))}{un}{fl}</td><td class="m">{e(r.get("alt", ""))}</td><td class="m">{r["conf"]:.2f}</td></tr>')
        p.append("</table></details>")
    p.append("</main></body></html>")
    (out / "NEW_VAULT_PREVIEW.html").write_text("".join(p), encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
