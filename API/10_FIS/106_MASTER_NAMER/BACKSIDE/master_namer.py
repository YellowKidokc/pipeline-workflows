"""106_MASTER_NAMER: propose Linked Record names for every file in a series. Local only, no API, renames NOTHING.

  python master_namer.py "C:\\...\\MIM"                 propose names for the MIM series -> this station's OUTBOX
  python master_namer.py "C:\\...\\MIM" --outbox D:\\x   choose where the index goes
  python master_namer.py "C:\\...\\MIM" --series MIM    force the series code (default: read from folder names)

Format (Linked Record System 1.0-review.1, Codex, 2026-11-21):
  folder   NN_CODE_Readable                 06_CAS_The_Case
  file     IDENTITY__ROLE[_KIND][-letter].ext  MIM.06.ACTS__CAS.md   MIM.11.CONSIST__WRT_MAIN-b.md
  long     SERIES.NN_CODE / IDENTITY::ROLE  (index only)
Standing (draft/review/canon/superseded), tags, chi signature and paper key live in the record, never in the name.
Only David writes CANON. Duplicates are lettered and flagged; the script never picks a winner.

Output: NAME_INDEX.csv (one row per file), NAME_INDEX.html (labelled sections), SUMMARY.md, FLAGS.csv.
Every source folder is read-only. Portable: needs only Python 3.9+.
"""
import argparse, csv, html, json, os, re, sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

FRONT = Path(__file__).resolve().parents[1]
ROLES = {  # code: readable label (the 21 roles, presentation order)
    "INB": "Inbox", "REV": "AI_Crew_and_Review", "STR": "Structure_and_Navigation", "CAN": "Canonical_Selection",
    "SYN": "Paradigm_and_Synthesis", "CAS": "The_Case", "HIS": "Intellectual_History", "MTH": "Mathematics_and_Operators",
    "THE": "Theology_and_Scripture_Context", "TRM": "Terms_and_Definitions", "RES": "Research_and_Sources",
    "WRT": "Writing_and_Editions", "RDR": "Reader_Versions_and_Responses", "STQ": "Stories_and_Quotations",
    "ORB": "ORBITS_Analysis", "MED": "Media_and_Assets", "RCP": "Runs_and_Verification_Receipts", "PAU": "Private_Audit",
    "PUB": "Publication_and_Export", "GAP": "Gaps_and_Next_Checks", "SUP": "Superseded_Editions"}
ORDER = list(ROLES)
# Folder/file words -> role. First match wins, checked from the deepest folder up. Edit freely; it is only a proposal.
RULES = [
    ("RCP", r"^\.backside$|^\.data$"),   # machine records and bundles behind the front door
    ("SUP", r"superseded|retired|_older|archive|deprecated"), ("PAU", r"audit_private|private_audit|\bpau\b"),
    ("CAN", r"canon(ical)?_selection|\bcan_"), ("INB", r"\binbox\b|^\d*_?inbox"),
    ("REV", r"ai_review|review|crew|critique"), ("RCP", r"api_runs|api_battery|api_calls|receipt|runs?\b|_api"),
    ("ORB", r"orbits?"), ("GAP", r"\bgaps?\b|next_checks"), ("STQ", r"stor(y|ies)|quote"),
    ("MED", r"media|audio|video|image|picture|slides|assets?|attachments"), ("PUB", r"notebooklm|export|publish|release|html_out"),
    ("RDR", r"faq|everyday|audience|reader|response|plain"), ("TRM", r"terms?\b|definitions?|glossary|lexicon"),
    ("MTH", r"math|lean|equation|operator|formal"), ("THE", r"theolog|scripture|bible"),
    ("HIS", r"precursor|history|lineage|prior"), ("SYN", r"synthesis|paradigm"),
    ("CAS", r"hypothes|evidence|falsif|dependenc|objection|bridge|claims?|case"),
    ("RES", r"youtube|research|literature|dossier|sources?|transcript|annotations|notes"),
    ("STR", r"structure|template|standard|series_map|orientation|register|manifest|navigation|meta\b|read_me|readme"),
    ("WRT", r"articles?|drafts?|writing|editions?|manuscript")]
MEDIA_EXT = {".mp3", ".wav", ".m4a", ".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf", ".pptx"}
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".obsidian", ".trash", ".noteration"}
ID_RE = re.compile(r"^(?:id|paper_id|work_id|record_id|human_id|work_ref)\s*:\s*[\"']?([A-Z][A-Z0-9]+\.\d\d\.[A-Z0-9]+)", re.I | re.M)


def role_for(parts, name, ext):
    """Role from the SHALLOWEST folder that matches (research\\youtube\\<channel> is research, whatever the channel is
    called), then the filename, then the extension."""
    if name.upper().startswith("FAQ"): return "RDR", "faq"
    for chunk in list(parts) + [name]:
        c = chunk.lower().replace("-", "_").replace(" ", "_")
        for code, pat in RULES:
            if re.search(pat, c): return code, "folder" if chunk != name else "filename"
    if ext in MEDIA_EXT: return "MED", "extension"
    return "?", "none"

def kind_for(stem, ext, role, ident, parts):
    s = stem.upper()
    if ident and s.rstrip("0123456789") == ident.upper(): return "MAIN"
    if s.startswith("FAQ"): return "FAQ"
    joined = " ".join(parts).lower()
    if "youtube" in joined or "transcript" in joined: return "YT_" + short(stem, 3)
    for k in ("TTS", "POD", "DBT", "DDV", "SHORT", "LONG", "AUDIT", "MAP", "STORY", "QUOTE"):
        if re.search(rf"(^|[_\-. ]){k}([_\-. ]|$)", s): return k
    if ext in MEDIA_EXT: return ext.lstrip(".").upper() + "_" + short(stem, 3)
    return short(stem, 4)

def short(text, words):
    w = [x for x in re.split(r"[^A-Za-z0-9]+", text) if x]
    return "_".join(w[:words])[:40] or "item"

def declared_id(path):
    if path.suffix.lower() != ".md": return None
    try:
        with open(path, encoding="utf-8", errors="replace") as f: head = f.read(4000)
    except OSError: return None
    m = ID_RE.search(head)
    return m.group(1).upper() if m else None

def scan(root, series=None):
    root = Path(root).resolve()
    paper_dir = re.compile(r"^([A-Z][A-Z0-9]+)\.(\d\d)_")
    papers = {}   # position -> {"dir": name, "slug": None}
    for d in root.iterdir():
        m = paper_dir.match(d.name) if d.is_dir() else None
        if m:
            series = series or m.group(1)
            papers[m.group(2)] = {"dir": d.name, "slug": None, "series": m.group(1)}
    series = series or root.name.upper()
    rows, declared = [], defaultdict(list)
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        rel = Path(dirpath).relative_to(root)
        parts = list(rel.parts)
        for fn in files:
            p = Path(dirpath) / fn
            pos = None
            if parts and paper_dir.match(parts[0]): pos = paper_dir.match(parts[0]).group(2)
            depth = len(parts)
            # FAQ companions legitimately point at their paper's ID; they don't declare a second identity.
            did = declared_id(p) if depth <= 2 and not p.stem.upper().startswith("FAQ") else None
            if did: declared[did].append(str(p.relative_to(root)))
            if did and pos and did.split(".")[1] == pos and papers[pos]["slug"] is None and not re.search(r"\d$", p.stem):
                papers[pos]["slug"] = did.split(".")[2]
            try: st = p.stat(); size, mtime = st.st_size, st.st_mtime
            except OSError: size, mtime = None, None
            rows.append({"path": str(p.relative_to(root)), "parts": parts, "stem": p.stem, "ext": p.suffix.lower(),
                         "pos": pos, "declared_id": did or "", "size": size, "mtime": mtime})
    # slugs not found from YAML: fall back to filenames like MIM.06.ACTS.md anywhere in the paper folder
    for r in rows:
        m = re.match(rf"^{re.escape(series)}\.(\d\d)\.([A-Z0-9]+)$", r["stem"], re.I)
        if m and m.group(1) in papers and papers[m.group(1)]["slug"] is None and not m.group(2)[-1].isdigit():
            papers[m.group(1)]["slug"] = m.group(2).upper()
    return root, series, papers, rows, declared


def propose(root, series, papers, rows, declared):
    flags = []
    for r in rows:
        ident = None
        if r["pos"] and papers[r["pos"]]["slug"]: ident = f"{series}.{r['pos']}.{papers[r['pos']]['slug']}"
        elif r["pos"]: ident = f"{series}.{r['pos']}.?"
        else:
            m = re.match(rf"^{re.escape(series)}\.(\d\d)", r["stem"], re.I)
            ident = f"{series}.{m.group(1)}.{(papers.get(m.group(1)) or {}).get('slug') or '?'}" if m else series
        # the paper folder's own name (MIM.06_Operations-Are-Acts) describes the paper, not a role; don't match on it
        role_parts = r["parts"][1:] if r["pos"] else r["parts"]
        role, why = role_for(role_parts, r["stem"], r["ext"])
        if r["pos"] and len(r["parts"]) == 1 and r["stem"].upper().rstrip("0123456789") == ident.upper(): role, why = "WRT", "main manuscript"
        kind = kind_for(r["stem"], r["ext"], role, ident, r["parts"])
        r.update(identity=ident, role=role, role_basis=why, kind=kind,
                 role_folder=f"{ORDER.index(role)+1:02d}_{role}_{ROLES[role]}" if role in ROLES else "?",
                 long_form=f"{ident}::{role}")
        base = f"{ident}__{role if role != '?' else 'UNK'}" + ("" if kind in ("", role) else f"_{kind}")
        r["base"] = re.sub(r"[^\w.\-]", "_", base)
        if role == "?": flags.append((r["path"], "ROLE_UNKNOWN", "no folder, filename or extension rule matched"))
        if "?" in ident.split(".")[-1]: flags.append((r["path"], "SLUG_UNKNOWN", f"no declared ID found for position {r['pos']}"))
        if not r["pos"] and not r["parts"] and re.match(rf"^{re.escape(series)}\.\d\d", r["stem"], re.I):
            flags.append((r["path"], "ROOT_STUB", "paper-numbered file at the series root, outside its paper folder"))
        m = re.match(rf"^FAQ_{re.escape(series)}\.(\d\d)\.([A-Z0-9]+)", r["stem"], re.I)
        if m and papers.get(m.group(1), {}).get("slug") and m.group(2).upper() != papers[m.group(1)]["slug"]:
            flags.append((r["path"], "FAQ_NAME_MISMATCH", f"FAQ says {m.group(2).upper()}, paper is {papers[m.group(1)]['slug']}"))
    for did, paths in declared.items():
        if len(paths) > 1:
            for p in paths: flags.append((p, "DUPLICATE_DECLARED_ID", f"{did} declared by {len(paths)} files; David rules which is which"))
    groups = defaultdict(list)
    for r in rows: groups[(r["base"], r["ext"])].append(r)
    for (base, ext), g in groups.items():
        if len(g) == 1: g[0]["proposed"] = base + ext; continue
        g.sort(key=lambda r: (r["mtime"] or 0, r["path"]))
        for i, r in enumerate(g):
            letter = chr(97 + i) if i < 26 else f"z{i}"
            r["proposed"] = f"{base}-{letter}{ext}"
        if len(g) <= 50:
            for r in g: flags.append((r["path"], "EDITION_LETTERED", f"{len(g)} files share {base}{ext}"))
    for top in [d for d in root.iterdir() if d.is_dir()]:
        subs = [d.name for d in top.iterdir() if d.is_dir()] if top.name.startswith("00_") else []
        pref = defaultdict(list)
        for s in subs:
            m = re.match(r"^(\d\d)_", s)
            if m: pref[m.group(1)].append(s)
        for k, v in pref.items():
            if len(v) > 1: flags.append((f"{top.name}/", "PREFIX_COLLISION", f"{k}: " + " | ".join(v)))
        byrole = defaultdict(list)
        for s in subs:
            role, _ = role_for([s], "", "")
            if role != "?": byrole[role].append(s)
        for k, v in byrole.items():
            if len(v) > 1: flags.append((f"{top.name}/", "SAME_ROLE_TWO_FOLDERS", f"{k}: " + " | ".join(v)))
    return flags


def write(out, root, series, papers, rows, flags):
    out.mkdir(parents=True, exist_ok=True)
    cols = ["path", "proposed", "identity", "role", "role_folder", "kind", "role_basis", "long_form", "declared_id", "size"]
    with open(out / "NAME_INDEX.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    with open(out / "FLAGS.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["path", "flag", "detail"]); w.writerows(flags)
    rc, fc = Counter(r["role"] for r in rows), Counter(f[1] for f in flags)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    md = [f"# Master Namer — {series}", f"Root: `{root}`  ·  {stamp}  ·  {len(rows):,} files  ·  NOTHING WAS RENAMED", "",
          "## Papers found", "| Pos | Folder | Slug | Identity |", "|---|---|---|---|"]
    md += [f"| {k} | {v['dir']} | {v['slug'] or '**?**'} | {series}.{k}.{v['slug'] or '?'} |" for k, v in sorted(papers.items())]
    md += ["", "## Files per role", "| Folder label | Files |", "|---|---|"]
    md += [f"| {i+1:02d}_{c}_{ROLES[c]} | {rc.get(c,0):,} |" for i, c in enumerate(ORDER)] + [f"| ? unknown | {rc.get('?',0):,} |"]
    md += ["", "## Flags", "| Flag | Count |", "|---|---|"] + [f"| {k} | {v:,} |" for k, v in fc.most_common()]
    (out / "SUMMARY.md").write_text("\n".join(md), encoding="utf-8")
    esc = html.escape
    sample = [r for r in rows if len(r["parts"]) <= 2][:3000]
    h = [f"<!doctype html><meta charset=utf-8><title>Master Namer — {esc(series)}</title>",
         "<style>body{font:14px system-ui;background:#0b0a09;color:#ede6d6;margin:24px}h1,h2{color:#d9a066}"
         "table{border-collapse:collapse;width:100%;margin-bottom:24px}td,th{border:1px solid #3a2f25;padding:4px 6px;text-align:left;vertical-align:top}"
         "th{background:#1c1612;color:#d9a066}code{color:#e3bd8c}.q{color:#ff8a65}</style>",
         f"<section id='header'><h1>Master Namer — {esc(series)}</h1><p>{esc(str(root))} · {stamp} · {len(rows):,} files · <b>nothing was renamed</b></p></section>",
         "<section id='papers'><h2>Papers</h2><table><tr><th>Pos</th><th>Folder</th><th>Identity</th></tr>"]
    h += [f"<tr><td>{k}</td><td>{esc(v['dir'])}</td><td><code>{series}.{k}.{esc(v['slug'] or '?')}</code></td></tr>" for k, v in sorted(papers.items())]
    h += ["</table></section><section id='roles'><h2>Files per role</h2><table><tr><th>Folder label</th><th>Files</th></tr>"]
    h += [f"<tr><td>{i+1:02d}_{c}_{ROLES[c]}</td><td>{rc.get(c,0):,}</td></tr>" for i, c in enumerate(ORDER)]
    h += [f"<tr><td class=q>? unknown</td><td>{rc.get('?',0):,}</td></tr></table></section>",
          "<section id='flags'><h2>Flags</h2><table><tr><th>Flag</th><th>Path</th><th>Detail</th></tr>"]
    h += [f"<tr><td>{esc(a)}</td><td>{esc(p)}</td><td>{esc(d)}</td></tr>" for p, a, d in flags if a != "EDITION_LETTERED"][:2000]
    h += ["</table></section><section id='names'><h2>Proposed names (top two folder levels; full list in NAME_INDEX.csv)</h2>"
          "<table><tr><th>Current path</th><th>Proposed name</th><th>Role folder</th></tr>"]
    h += [f"<tr><td>{esc(r['path'])}</td><td><code>{esc(r['proposed'])}</code></td><td>{esc(r['role_folder'])}</td></tr>" for r in sample]
    h += ["</table></section>"]
    (out / "NAME_INDEX.html").write_text("\n".join(h), encoding="utf-8")
    return rc, fc

def main():
    ap = argparse.ArgumentParser(description="Propose Linked Record names for a series. Renames nothing.")
    ap.add_argument("root", help="series folder, e.g. ...\\MIM")
    ap.add_argument("--series", help="series code (default: read from paper folder names)")
    ap.add_argument("--outbox", help="where the index goes (default: this station's OUTBOX)")
    a = ap.parse_args()
    root, series, papers, rows, declared = scan(a.root, a.series)
    flags = propose(root, series, papers, rows, declared)
    out = Path(a.outbox) if a.outbox else FRONT / "OUTBOX" / f"{series}_{datetime.now():%Y%m%d_%H%M%S}"
    rc, fc = write(out, root, series, papers, rows, flags)
    print(f"{series}: {len(rows):,} files, {len(papers)} papers, unknown role {rc.get('?',0):,}")
    for k, v in fc.most_common(): print(f"  {k}: {v:,}")
    print(f"Index: {out}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
