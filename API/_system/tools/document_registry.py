"""Document Identity Standard v1.0 — the registry (Section 5) and its readable exports (Rule 10).

  python document_registry.py load-pilot      assign the ruled IDs to the ZZZ JESUS pilot files, record versions,
                                               artifacts (namer runs), relations, and unassigned proposals
  python document_registry.py export          CSV/JSON exports + a "Document Registry" sheet in Series_Multimedia_Master.xlsx

Registry:  D:\\theophysics-data\\registry\\document_registry.sqlite   (the data folder named in the Rust architecture spec)
Rulings:   _system\\config\\registry_rulings_2026-11-07.json        (Section 6, Authority: David Lowe)

Safety (Section 7): never infers ADMITTED; never overwrites an artifact; a document_id never changes once assigned and
is never reused after displacement; source files are never renamed or edited (sidecars/registry only); every write is
additive (INSERT, no UPDATE of identity fields); the workbook is backed up before its sheet is written.
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import secrets
import shutil
import sqlite3
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SYSTEM_DIR = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import series_registry  # noqa: E402

DATA = Path(r"D:\theophysics-data\registry")
DB = DATA / "document_registry.sqlite"
RULINGS = json.loads((SYSTEM_DIR / "config" / "registry_rulings_2026-11-07.json").read_text(encoding="utf-8"))
PILOT = Path(r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\40_VAULTS\46_FRAMEWORKS\First Principles\First Principles\ZZZ JESUS")
NAMER_OUT = SYSTEM_DIR.parent / "10_FIS" / "105_SEMANTIC_NAMER" / "OUTBOX"
RUNS = {"ZZZ JESUS_20261106_163532": ("namer-v1", 1), "ZZZ JESUS_namer-v2_20261106_164410": ("namer-v2", 2)}

SCHEMA = """
CREATE TABLE IF NOT EXISTS series (series_id TEXT PRIMARY KEY, canonical_title TEXT, status TEXT, member_count INTEGER);
CREATE TABLE IF NOT EXISTS documents (document_id TEXT PRIMARY KEY, canonical_title TEXT, series_id TEXT REFERENCES series,
  position INTEGER, slug TEXT, current_version INTEGER, created_at TEXT, assigned_by TEXT, note TEXT);
CREATE TABLE IF NOT EXISTS versions (version_id TEXT PRIMARY KEY, document_id TEXT REFERENCES documents, version_number INTEGER,
  content_sha256 TEXT, created_at TEXT, supersedes TEXT REFERENCES versions, revision_status TEXT, source_path TEXT,
  original_filename TEXT, UNIQUE(document_id, content_sha256));
CREATE TABLE IF NOT EXISTS runs (run_id TEXT PRIMARY KEY, pipeline_id TEXT, pipeline_version TEXT, started_at TEXT,
  completed_at TEXT, status TEXT);
CREATE TABLE IF NOT EXISTS artifacts (artifact_id TEXT PRIMARY KEY, document_id TEXT REFERENCES documents,
  version_id TEXT REFERENCES versions, artifact_role TEXT, artifact_version INTEGER, run_id TEXT REFERENCES runs,
  content_sha256 TEXT, file_path TEXT, created_at TEXT, UNIQUE(version_id, artifact_role, artifact_version, run_id));
CREATE TABLE IF NOT EXISTS relations (source_id TEXT, relationship TEXT, target_id TEXT, ruled_by TEXT,
  PRIMARY KEY(source_id, relationship, target_id));
CREATE TABLE IF NOT EXISTS proposals (source_path TEXT PRIMARY KEY, content_sha256 TEXT, proposed_series TEXT,
  proposed_name TEXT, reason TEXT, status TEXT, created_at TEXT);
"""


def uuid7() -> str:
    ms = int(time.time() * 1000)
    b = bytearray(ms.to_bytes(6, "big") + secrets.token_bytes(10))
    b[6] = (b[6] & 0x0F) | 0x70
    b[8] = (b[8] & 0x3F) | 0x80
    h = b.hex()
    return f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def iso(ts: float) -> str:
    return datetime.fromtimestamp(ts, timezone.utc).isoformat()


def connect() -> sqlite3.Connection:
    DATA.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA)
    return con


def sidecar(run: str, rel: str) -> Path | None:
    p = NAMER_OUT / run / "sidecars" / (rel + ".json")
    return p if p.exists() else None


def load_pilot() -> None:
    con = connect()
    now = datetime.now(timezone.utc).isoformat()
    for sid, s in RULINGS["series"].items():
        con.execute("INSERT OR IGNORE INTO series VALUES (?,?,?,?)",
                    (sid, s["canonical_title"], "confirmed (Document Identity Standard v1.0)", len(s["members"])))
        for did, title in s["members"].items():
            _, pos, slug = did.split(".")
            con.execute("INSERT OR IGNORE INTO documents VALUES (?,?,?,?,?,?,?,?,?)",
                        (did, title, sid, int(pos), slug, None, now, "David Lowe (Standard v1.0 §6)", None))
    for src, rel, tgt in RULINGS["relations"]:
        con.execute("INSERT OR IGNORE INTO relations VALUES (?,?,?,?)", (src, rel, tgt, "David Lowe (Standard v1.0 §6)"))
    for run, (ver, _) in RUNS.items():
        stamp = run.split("_")[-2] + "_" + run.split("_")[-1]
        con.execute("INSERT OR IGNORE INTO runs VALUES (?,?,?,?,?,?)",
                    (f"RUN-{stamp}", "105_SEMANTIC_NAMER", ver, stamp, stamp, "completed (metadata only)"))

    fmap = {k: v for k, v in RULINGS["file_map_ZZZ_JESUS"].items() if k != "_comment"}   # "_previous versions/..." keys are real
    files = sorted(PILOT.rglob("*.md"))
    rel_of = {p: str(p.relative_to(PILOT)).replace("\\", "/") for p in files}
    v2 = "ZZZ JESUS_namer-v2_20261106_164410"
    assigned: dict[str, list[Path]] = {}
    unassigned = []
    for p in files:
        rel = rel_of[p]
        did = fmap.get(rel)
        if not did and rel.startswith("_previous versions/"):
            sc = sidecar(v2, rel.replace("/", os.sep))
            lin = json.loads(sc.read_text(encoding="utf-8")).get("lineage") if sc else None
            if lin and lin.get("identity_status") in ("same_knowledge_object", "correctable_revision"):
                did = fmap.get(str(lin.get("current", "")).replace("\\", "/"))
        if did:
            assigned.setdefault(did, []).append(p)
        else:
            unassigned.append(p)

    for did, paths in assigned.items():
        paths.sort(key=lambda p: (p.parent.name != "_previous versions", p.stat().st_mtime))
        prev_vid = None
        for n, p in enumerate(paths, 1):
            h = sha(p)
            row = con.execute("SELECT version_id FROM versions WHERE document_id=? AND content_sha256=?", (did, h)).fetchone()
            if row:
                prev_vid = row[0]
                continue
            vid = uuid7()
            status = "CURRENT" if n == len(paths) else "SUPERSEDED"
            con.execute("INSERT INTO versions VALUES (?,?,?,?,?,?,?,?,?)",
                        (vid, did, n, h, iso(p.stat().st_mtime), prev_vid, status, str(p), p.name))
            con.execute("INSERT OR IGNORE INTO artifacts VALUES (?,?,?,?,?,?,?,?,?)",
                        (uuid7(), did, vid, "source.markdown", 1, None, h, str(p), now))
            for run, (_, aver) in RUNS.items():
                sc = sidecar(run, rel_of[p].replace("/", os.sep))
                if sc:
                    stamp = run.split("_")[-2] + "_" + run.split("_")[-1]
                    con.execute("INSERT OR IGNORE INTO artifacts VALUES (?,?,?,?,?,?,?,?,?)",
                                (uuid7(), did, vid, "classify.105", aver, f"RUN-{stamp}", sha(sc), str(sc), now))
            prev_vid = vid
        con.execute("UPDATE documents SET current_version=? WHERE document_id=? AND current_version IS NULL",
                    (len(paths), did))
    for p in unassigned:
        sc = sidecar(v2, rel_of[p].replace("/", os.sep))
        rec = json.loads(sc.read_text(encoding="utf-8")) if sc else {}
        con.execute("INSERT OR IGNORE INTO proposals VALUES (?,?,?,?,?,?,?)",
                    (str(p), sha(p), (rec.get("classifications", {}).get("navigation", {}) or {}).get("series_code"),
                     rec.get("proposed_filename"), "not listed in Standard v1.0 §6 rulings; namer proposal only",
                     "PROPOSED_UNASSIGNED", now))
    con.commit()
    for label, q in (("documents", "SELECT COUNT(*) FROM documents"),
                     ("documents with a version", "SELECT COUNT(*) FROM documents WHERE current_version IS NOT NULL"),
                     ("versions", "SELECT COUNT(*) FROM versions"), ("artifacts", "SELECT COUNT(*) FROM artifacts"),
                     ("relations", "SELECT COUNT(*) FROM relations"), ("unassigned proposals", "SELECT COUNT(*) FROM proposals")):
        print(f"  {label}: {con.execute(q).fetchone()[0]}")
    print("  unassigned:", [Path(r[0]).name for r in con.execute("SELECT source_path FROM proposals")])
    print("  ruled IDs with no file yet:",
          [r[0] for r in con.execute("SELECT document_id FROM documents WHERE current_version IS NULL AND series_id IN ('DLAY','JREV')")])


def export() -> None:
    con = connect()
    out = DATA / "exports"
    out.mkdir(exist_ok=True)
    q = ("SELECT d.document_id, d.canonical_title, d.series_id, d.position, d.slug, d.current_version, "
         "v.version_number, v.revision_status, v.original_filename, v.source_path, v.content_sha256, v.created_at "
         "FROM documents d LEFT JOIN versions v ON v.document_id=d.document_id ORDER BY d.document_id, v.version_number")
    rows = con.execute(q).fetchall()
    hdr = ["document_id", "canonical_title", "series_id", "position", "slug", "current_version", "version_number",
           "revision_status", "original_filename", "source_path", "content_sha256", "version_created_at"]
    with open(out / "documents_and_versions.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(hdr)
        w.writerows(rows)
    dump = {t: [dict(zip([c[1] for c in con.execute(f"PRAGMA table_info({t})")], r)) for r in con.execute(f"SELECT * FROM {t}")]
            for t in ("series", "documents", "versions", "artifacts", "runs", "relations", "proposals")}
    (out / "document_registry_export.json").write_text(json.dumps(dump, indent=1, ensure_ascii=False), encoding="utf-8")

    import openpyxl
    book = series_registry.REGISTRY
    backup = book.with_name(f"{book.stem}.backup_{datetime.now():%Y%m%d_%H%M%S}{book.suffix}")
    shutil.copy2(book, backup)
    wb = openpyxl.load_workbook(book)
    if "Document Registry" in wb.sheetnames:
        del wb["Document Registry"]               # this sheet is a regenerated export of the database
    ws = wb.create_sheet("Document Registry")
    ws.append(hdr)
    for r in rows:
        ws.append(list(r))
    ws.freeze_panes = "A2"
    reg = wb["Series Registry"]
    head = [c.value for c in reg[1]]
    ci = {h: i for i, h in enumerate(head)}
    for row in reg.iter_rows(min_row=2):
        code = row[ci["Code"]].value
        if code in ("JREV", "DLAY"):
            row[ci["Registry status"]].value = "confirmed (Document Identity Standard v1.0, 2026-11-07)"
            row[ci["Written notes"]].value = len(RULINGS["series"][code]["members"])
    wb.save(book)
    print(f"  exports -> {out}\n  workbook sheet 'Document Registry' written ({len(rows)} rows); backup {backup.name}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "load-pilot":
        load_pilot()
    elif cmd == "export":
        export()
    else:
        print(__doc__)
