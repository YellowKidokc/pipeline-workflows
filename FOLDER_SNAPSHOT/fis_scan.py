r"""
fis_scan.py — raw folder -> FIS scan pages (written 2026-11-08, Claude).
Walks a folder read-only and writes one scan page per top-level subfolder (plus one for
files at the root) carrying the <script id="fis-folder-record"> block that make_views.py reads.
Keywords: top terms per file, weighted by frequency x (1 + rarity) so shared terms still show as connections.
Honest blanks: chi / law / MEQ fields need the old classifier, which is not here; left empty.
Usage: python fis_scan.py <folder> --out <scan_dir> [--max-files 50000] [--max-bytes 2000000]
"""
import os, re, sys, json, math, hashlib, pathlib, datetime
from collections import Counter

SKIP_DIRS = {".git", "node_modules", ".obsidian", "__pycache__", ".venv", "venv",
             "_FIS_VIEWS", "_OUTPUT", "_VAULT_SNAPSHOTS", "_FIS_SCANS", ".trash"}
TEXT_EXT = {".md", ".txt", ".html", ".htm", ".py", ".json", ".csv", ".tex", ".lean", ".js", ".yaml", ".yml"}
STOP = set("""a about above after again against all also am an and any are as at be because been before being
below between both but by can could did do does doing down during each few for from further had has have
having he her here hers him his how i if in into is it its itself just me more most my no nor not now of off
on once only or other our out over own same she should so some such than that the their them then there
these they this those through to too under until up very was we were what when where which while who whom
why will with would you your yours one two also may might must shall us use used using via within without
http https www com html div span class style href src nbsp amp quot gt lt td tr th px font width height
true false null none import def return self print elif else""".split())
WORD = re.compile(r"[A-Za-z][A-Za-z\-]{2,}")

def fid(prefix, s): return prefix + "-" + hashlib.sha1(s.encode("utf8", "replace")).hexdigest()[:12]

def read_text(p, limit):
    try:
        with open(p, "rb") as fh: raw = fh.read(limit)
    except OSError: return ""
    t = raw.decode("utf8", "replace")
    if p.suffix.lower() in (".html", ".htm"):
        t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S | re.I)
        t = re.sub(r"<[^>]+>", " ", t)
    return t

def kind(ext):
    return {".md": "note", ".txt": "note", ".html": "page", ".htm": "page", ".py": "code", ".js": "code",
            ".lean": "lean", ".json": "data", ".csv": "data", ".yaml": "data", ".yml": "data",
            ".pdf": "pdf", ".docx": "doc", ".xlsx": "sheet", ".png": "image", ".jpg": "image"}.get(ext, "other")

def main(argv):
    out = pathlib.Path(argv[argv.index("--out") + 1]) if "--out" in argv else pathlib.Path("_FIS_SCANS")
    max_files = int(argv[argv.index("--max-files") + 1]) if "--max-files" in argv else 50000
    max_bytes = int(argv[argv.index("--max-bytes") + 1]) if "--max-bytes" in argv else 2_000_000
    root = pathlib.Path(argv[0]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    files, hit_limit = [], False
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith("."))
        for fn in sorted(filenames):
            if len(files) >= max_files: hit_limit = True; break
            files.append(pathlib.Path(dirpath) / fn)
        if hit_limit: break

    # pass 1: term counts per text file + document frequency
    tf, df = {}, Counter()
    for p in files:
        if p.suffix.lower() in TEXT_EXT:
            c = Counter(w.lower() for w in WORD.findall(read_text(p, max_bytes)) if w.lower() not in STOP)
            tf[p] = c; df.update(c.keys())
    N = max(len(tf), 1)

    # pass 2: build file records, grouped by top-level subfolder
    groups = {}
    for p in files:
        rel = p.relative_to(root)
        group = rel.parts[0] if len(rel.parts) > 1 else "(root files)"
        try: st = p.stat()
        except OSError: continue
        c = tf.get(p, Counter())
        scored = sorted(((n * (1 + math.log(N / df[w])), w) for w, n in c.items()), reverse=True)  # keeps shared terms
        kws = [w for _, w in scored[:8]] or [p.suffix.lower().lstrip(".") or "no-extension"]
        groups.setdefault(group, []).append({
            "file_id": fid("FIL", str(p)), "name": str(pathlib.Path(*rel.parts[1:])) if len(rel.parts) > 1 else str(rel), "source_path": str(p),
            "type": kind(p.suffix.lower()), "format": p.suffix.lower().lstrip(".") or "none",
            "keywords": kws, "size_bytes": st.st_size,
            "last_modified": datetime.datetime.fromtimestamp(st.st_mtime, datetime.timezone.utc).isoformat(timespec="seconds"),
            "last_scanned": now, "meq_name": "", "internal_address": "", "dominant_chi": "",
            "law_signal": "", "content_role": "", "confidence": None, "status": "scanned_unclassified"})

    for group, frs in groups.items():
        name = f"{root.name} / {group}"
        rec = {"schema": "fis.folder/1",
               "folder": {"folder_id": fid("FLD", str(root / group)), "name": name, "path": str(root / group),
                          "file_count": len(frs), "last_scanned": now, "compressed_name": "",
                          "meq_aggregate": "", "scan_limit_hit": hit_limit},
               "files": frs, "child_folders": [], "signals": {}}
        stem = re.sub(r'[\\/:*?"<>|() ]+', "_", name)
        payload = json.dumps(rec, ensure_ascii=False).replace("</", "<\\/")
        (out / f"{stem}.fis.html").write_text(
            f'<!doctype html><meta charset="utf-8"><title>{stem}</title>'
            f'<script type="application/json" id="fis-folder-record">{payload}</script>', encoding="utf8")
    msg = f"scanned {len(files)} files ({len(tf)} text) in {len(groups)} group(s) -> {out}"
    print(msg + ("   [FILE LIMIT HIT: raise --max-files]" if hit_limit else ""))

if __name__ == "__main__":
    main(sys.argv[1:])
