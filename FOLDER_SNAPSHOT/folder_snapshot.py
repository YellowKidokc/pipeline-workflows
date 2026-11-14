"""Folder Snapshot — drop a folder in, get one HTML page that shows what's in it.

Usage:
    python folder_snapshot.py "D:\\some\\folder"              # stats only, no API
    python folder_snapshot.py "D:\\some\\folder" --ai         # + DeepSeek summaries
    python folder_snapshot.py "D:\\some\\folder" -o out.html --max-files 2000

Optional AI uses the local Forge OpenAI-compatible gateway.
Stdlib only. Output is a single self-contained HTML file (opens offline).
"""
import argparse, collections, datetime as dt, hashlib, html, json, math, os, re, shutil, sqlite3, sys, urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

TEXT_EXT = {".md", ".txt", ".html", ".htm", ".py", ".json", ".csv", ".js", ".ts", ".lean", ".tex", ".yaml", ".yml"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".obsidian", ".venv", "venv", ".trash", "_VAULT_SNAPSHOTS"}
REGISTRY_DB = Path(r"D:\theophysics-data\registry\document_registry.sqlite")
REGISTRY_VIEWS = REGISTRY_DB.parent / "views"
STOP = set("""a about above after again against all also am an and any are as at be because been before being below
between both but by can could did do does doing down during each few for from further had has have having he her here
hers him his how i if in into is it its itself just me more most my no nor not now of off on once only or other our
ours out over own same she should so some such than that the their theirs them then there these they this those through
to too under until up very was we were what when where which while who whom why will with would you your yours one two
may might must shall us let like get got make made use used using also yet via per etc http https www com html div span
class style href src true false none null return def import self var const function new string data type value""".split())

# ---------- reading ----------
def read_text(p):
    try:
        with open(p, "rb") as f:
            raw = f.read(2_000_000)
    except OSError:
        return ""
    t = raw.decode("utf-8", "ignore")
    if p.lower().endswith((".html", ".htm")):
        t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", t)
        t = re.sub(r"(?s)<[^>]+>", " ", t)
        t = html.unescape(t)
    return t

def title_of(p, raw):
    m = re.search(r"(?im)^#\s+(.+)$", raw) or re.search(r"(?is)<title>(.*?)</title>", raw)
    return (m.group(1).strip()[:120] if m else os.path.splitext(os.path.basename(p))[0])

def tokens(t):
    return [w for w in re.findall(r"[a-zA-Z][a-zA-Z\-]{2,}", t.lower()) if w not in STOP and len(w) < 30]

def scan(root, max_files):
    files = []
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
        for n in names:
            p = os.path.join(d, n)
            try:
                st = os.stat(p)
            except OSError:
                continue
            ext = os.path.splitext(n)[1].lower()
            rec = {"path": os.path.relpath(p, root), "name": n, "ext": ext or "(none)", "bytes": st.st_size,
                   "mtime": st.st_mtime, "folder": os.path.relpath(d, root).split(os.sep)[0] if d != root else "(top)",
                   "text": ext in TEXT_EXT}
            files.append(rec)
            if len(files) >= max_files:
                return files
    return files

def _norm_path(value):
    return os.path.normcase(os.path.normpath(os.path.abspath(value)))

def attach_registry(root, files):
    """Attach stable document IDs and build read-only identity pages when the registry exists."""
    if not REGISTRY_DB.exists():
        return 0
    db = sqlite3.connect(REGISTRY_DB)
    db.row_factory = sqlite3.Row
    versions = db.execute("""select v.*, d.canonical_title, d.series_id, d.position, d.slug,
        d.current_version from versions v join documents d on d.document_id=v.document_id""").fetchall()
    by_path = {_norm_path(r["source_path"]): r for r in versions if r["source_path"]}
    REGISTRY_VIEWS.mkdir(parents=True, exist_ok=True)
    document_ids = [r[0] for r in db.execute("select document_id from documents order by document_id")]
    for document_id in document_ids:
        document = db.execute("select * from documents where document_id=?", (document_id,)).fetchone()
        doc_versions = db.execute("select * from versions where document_id=? order by version_number", (document_id,)).fetchall()
        artifacts = db.execute("select * from artifacts where document_id=? order by created_at, artifact_role", (document_id,)).fetchall()
        relations = db.execute("select * from relations where source_id=? or target_id=? order by relationship", (document_id, document_id)).fetchall()
        def local_link(path, label):
            if not path:
                return html.escape(label)
            try: href = Path(path).resolve().as_uri()
            except (OSError, ValueError): return html.escape(label)
            return f'<a href="{html.escape(href)}">{html.escape(label)}</a>'
        version_rows = "".join(
            f'<tr><td>v{v["version_number"]}</td><td>{html.escape(v["revision_status"] or "")}</td>'
            f'<td>{local_link(v["source_path"], v["original_filename"] or v["source_path"] or "source")}</td>'
            f'<td><code>{html.escape((v["content_sha256"] or "")[:16])}</code></td></tr>' for v in doc_versions
        ) or '<tr><td colspan="4">No versions attached.</td></tr>'
        artifact_rows = "".join(
            f'<tr><td>{html.escape(a["artifact_role"] or "")}</td><td>v{a["artifact_version"] or 1}</td>'
            f'<td>{local_link(a["file_path"], a["file_path"] or "recorded artifact")}</td><td>{html.escape(a["run_id"] or "")}</td></tr>' for a in artifacts
        ) or '<tr><td colspan="4">No derived artifacts recorded.</td></tr>'
        relation_rows = "".join(
            f'<li><a href="{html.escape((REGISTRY_VIEWS / ((r["source_id"] if r["target_id"] == document_id else r["target_id"]) + ".html")).resolve().as_uri())}">'
            f'{html.escape(r["source_id"])}</a> <b>{html.escape(r["relationship"])}</b> '
            f'<a href="{html.escape((REGISTRY_VIEWS / (r["target_id"] + ".html")).resolve().as_uri())}">{html.escape(r["target_id"])}</a></li>' for r in relations
        ) or '<li>No registered relationships.</li>'
        page = f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(document_id)}</title><style>
        :root{{--bg:#111210;--card:#1b1c19;--line:#34362f;--ink:#f3f0e7;--muted:#a6a49b;--accent:#e28a3b}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui}}main{{max-width:1100px;margin:auto;padding:38px 20px 80px}}a{{color:var(--accent)}}code{{color:#d8c29f}}.hero,.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:22px;margin-bottom:16px}}h1{{margin:0;font:600 38px Georgia,serif}}h2{{font:600 22px Georgia,serif}}.id{{color:var(--accent);font-weight:800;letter-spacing:.08em}}.meta{{display:flex;gap:18px;flex-wrap:wrap;color:var(--muted);margin-top:8px}}table{{width:100%;border-collapse:collapse}}th,td{{padding:10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}th{{color:var(--muted);font-size:11px;text-transform:uppercase}}td:nth-child(3){{word-break:break-all}}</style></head><body><main>
        <section class="hero"><div class="id">{html.escape(document_id)}</div><h1>{html.escape(document["canonical_title"] or document_id)}</h1><div class="meta"><span>Series: {html.escape(document["series_id"] or "Unassigned")}</span><span>Position: {document["position"] if document["position"] is not None else "—"}</span><span>Current version: {document["current_version"] or "—"}</span></div></section>
        <section class="card"><h2>Versions</h2><table><thead><tr><th>Version</th><th>Status</th><th>Source</th><th>Hash</th></tr></thead><tbody>{version_rows}</tbody></table></section>
        <section class="card"><h2>Relationships</h2><ul>{relation_rows}</ul></section>
        <section class="card"><h2>Derived artifacts</h2><table><thead><tr><th>Role</th><th>Version</th><th>Artifact</th><th>Run</th></tr></thead><tbody>{artifact_rows}</tbody></table></section>
        </main></body></html>'''
        (REGISTRY_VIEWS / f"{document_id}.html").write_text(page, encoding="utf-8")
    matched = 0
    for f in files:
        record = by_path.get(_norm_path(os.path.join(root, f["path"])))
        if record:
            matched += 1
            f["document_id"] = record["document_id"]
            f["registry_uri"] = (REGISTRY_VIEWS / f'{record["document_id"]}.html').resolve().as_uri()
    db.close()
    return matched

# ---------- analysis ----------
def analyse(root, files):
    docs = [f for f in files if f["text"] and f["bytes"] > 0]
    df = collections.Counter()
    for f in docs:
        full = os.path.join(root, f["path"])
        with open(full, "rb") as fh:
            raw = fh.read(2_000_000).decode("utf-8", "ignore")
        txt = read_text(full)
        tk = tokens(txt)
        f["title"] = title_of(full, raw)
        f["words"] = len(re.findall(r"\S+", txt))
        f["headings"] = len(re.findall(r"(?m)^#{1,6}\s", raw)) + len(re.findall(r"(?i)<h[1-6]", raw))
        f["links"] = len(re.findall(r"\[\[[^\]]+\]\]", raw)) + len(re.findall(r"(?i)href=", raw))
        f["tf"] = collections.Counter(tk)
        f["snippet"] = re.sub(r"\s+", " ", txt).strip()[:400]
        df.update(set(tk))
    n = max(len(docs), 1)
    for f in docs:
        sc = {w: c * math.log(n / (1 + df[w])) for w, c in f["tf"].items() if df[w] < n * 0.6 or n < 4}
        f["keys"] = [w for w, _ in sorted(sc.items(), key=lambda x: -x[1])[:8]]
        f["kset"] = set(w for w, _ in sorted(sc.items(), key=lambda x: -x[1])[:40])
    # families: greedy by shared top keyword
    fam_count = collections.Counter(k for f in docs for k in f["keys"][:3])
    fams = [w for w, c in fam_count.most_common(8) if c >= 2]
    for f in docs:
        f["family"] = next((k for k in f["keys"][:5] if k in fams), "other")
    corpus = collections.Counter()
    for f in docs:
        corpus.update(f["tf"])
    return docs, fams, corpus

def overlap_matrix(docs, limit=24):
    top = sorted(docs, key=lambda f: -f["words"])[:limit]
    m = [[(len(a["kset"] & b["kset"]) / max(1, len(a["kset"] | b["kset"]))) for b in top] for a in top]
    return top, m

def vault_audit(root, files, docs):
    """Approximate Obsidian topology plus exact duplicate groups; never writes to the vault."""
    markdown = [f for f in docs if f["ext"] == ".md"]
    stems = collections.defaultdict(list)
    for f in markdown:
        stems[Path(f["path"]).stem.lower()].append(f["path"])
    incoming = collections.Counter(); outgoing = collections.Counter(); unresolved = []; tags = collections.Counter()
    for f in markdown:
        raw = read_text(os.path.join(root, f["path"]))
        tags.update(t.lower() for t in re.findall(r"(?<![\w/])#([A-Za-z][\w/-]{1,40})", raw))
        for target in re.findall(r"\[\[([^\]|#]+)", raw):
            key = Path(target.strip()).stem.lower()
            outgoing[f["path"]] += 1
            if key in stems:
                for resolved in stems[key]: incoming[resolved] += 1
            else: unresolved.append((f["path"], target.strip()))
    orphans = [f["path"] for f in markdown if not incoming[f["path"]] and not outgoing[f["path"]]]
    by_size = collections.defaultdict(list)
    for f in files:
        if f["bytes"] > 0: by_size[f["bytes"]].append(f)
    hashes = collections.defaultdict(list)
    for group in by_size.values():
        if len(group) < 2: continue
        for f in group:
            h = hashlib.sha256()
            try:
                with open(os.path.join(root, f["path"]), "rb") as source:
                    for chunk in iter(lambda: source.read(1024 * 1024), b""): h.update(chunk)
                hashes[h.hexdigest()].append(f["path"])
            except OSError: pass
    exact = [paths for paths in hashes.values() if len(paths) > 1]
    folders = collections.Counter()
    for f in files:
        parts = Path(f["path"]).parts[:-1]
        for depth in range(1, len(parts) + 1): folders[str(Path(*parts[:depth]))] += 1
    recent = sorted(markdown, key=lambda f: -f["mtime"])[:8]
    maps = [f for f in markdown if re.search(r"(?i)(^|[_ -])(map|moc|index|dashboard|home|start here)([_ .-]|$)", f["name"])][:18]
    hubs = collections.Counter(f["folder"] for f in files if f["folder"] != "(top)")
    inbox = sum(1 for f in files if re.search(r"(?i)(^|[\\/ _-])(inbox|unprocessed|to process)([\\/ _-]|$)", f["path"]))
    return {"markdown": len(markdown), "unresolved": unresolved, "orphans": orphans,
            "exact_duplicates": exact, "folders": folders, "tags": tags, "recent": recent,
            "maps": maps, "hubs": hubs, "inbox": inbox}

def folder_tree_html(root, audit):
    rows = []
    for folder, count in sorted(audit["folders"].items(), key=lambda x: (len(Path(x[0]).parts), x[0].lower())):
        depth = len(Path(folder).parts) - 1
        uri = (Path(root) / folder).resolve().as_uri()
        rows.append(f'<div class="tree-row" style="padding-left:{depth*18}px"><a href="{html.escape(uri)}">{html.escape(Path(folder).name)}</a><span>{count:,}</span></div>')
    return "".join(rows) or "<p class='muted'>No subfolders.</p>"

def note_link(root, f, label=None):
    uri = (Path(root) / f["path"]).resolve().as_uri()
    return f'<a href="{html.escape(uri)}">{html.escape(label or f.get("title") or f["name"])}</a>'

def dashboard_parts(root, audit):
    recent = "".join(f'<article class="note-card"><b>{note_link(root, f)}</b><p>{html.escape(f.get("snippet", "")[:120])}</p><time>{dt.date.fromtimestamp(f["mtime"])}</time></article>' for f in audit["recent"])
    hubs = "".join(f'<a class="pill hub" href="{html.escape((Path(root)/name).resolve().as_uri())}">📁 {html.escape(name)} <small>{count}</small></a>' for name, count in audit["hubs"].most_common(24))
    tags = "".join(f'<button class="pill tag" data-tag="#{html.escape(tag)}">#{html.escape(tag)} <small>{count}</small></button>' for tag, count in audit["tags"].most_common(40))
    maps = "".join(f'<li>{note_link(root, f)}</li>' for f in audit["maps"]) or '<li class="muted">No map/index notes detected.</li>'
    return recent, hubs, tags, maps

# ---------- Forge AI ----------
def forge(prompt, max_tokens=300):
    base = os.environ.get("FORGE_URL", "http://127.0.0.1:8790").rstrip("/")
    body = json.dumps({"model": os.environ.get("FORGE_MODEL", "auto"), "max_tokens": max_tokens, "temperature": 0.2,
                       "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(base + "/v1/chat/completions", body, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.load(r)["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"(Forge call failed: {e})"

def ai_pass(root, docs, fams, max_ai):
    targets = sorted(docs, key=lambda f: -f["words"])[:max_ai]
    def one(f):
        txt = read_text(os.path.join(root, f["path"]))[:6000]
        f["ai"] = forge("In 2 sentences, say what this document is and its main claim or purpose. "
                           f"Then on a new line give 'Status:' draft/spec/finished/notes/code.\n\nFILE: {f['name']}\n\n{txt}", key)
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(one, targets))
    digest = "\n".join(f"- {f['name']} [{f['family']}]: {f.get('ai') or f['snippet'][:200]}" for f in targets[:80])
    return forge("You are summarizing a research folder for its owner. Write a short overview (5-8 sentences): "
                    "what this folder is, the main threads, what looks finished vs unfinished, duplicates, and the "
                    f"3 files worth opening first. Families: {', '.join(fams)}\n\n{digest}", 700)

# ---------- HTML ----------
PALETTE = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#4a3aa7", "#e34948", "#898781"]

def bubbles_svg(docs, famcol):
    top = sorted(docs, key=lambda f: -f["words"])[:120]
    W, H = 960, 520
    placed = []
    mx = max([f["words"] for f in top] + [1])
    out = []
    for i, f in enumerate(top):
        r = 6 + 44 * math.sqrt(f["words"] / mx)
        ang, rad = i * 2.399963, 0  # golden-angle spiral, push out until no collision
        while True:
            x, y = W / 2 + rad * math.cos(ang), H / 2 + rad * math.sin(ang) * 0.55
            if all((x - a) ** 2 + (y - b) ** 2 >= (r + c + 2) ** 2 for a, b, c in placed) or rad > 700:
                break
            rad += 3
        placed.append((x, y, r))
        lbl = html.escape(f["title"][:22]) if r > 22 else ""
        out.append(f'<g class="b" data-i="{docs.index(f)}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{famcol[f["family"]]}" fill-opacity=".72"/>'
                   f'<text x="{x:.0f}" y="{y+4:.0f}" text-anchor="middle">{lbl}</text><title>{html.escape(f["title"])} — {f["words"]:,} words</title></g>')
    return f'<svg viewBox="0 0 {W} {H}" class="chart">{"".join(out)}</svg>'

def venn_svg(docs, fams, famcol):
    big = fams[:3]
    if len(big) < 2:
        return "<p class='muted'>Not enough families to overlap.</p>"
    sets = {k: set(f["path"] for f in docs if k in f["kset"]) for k in big}
    pos = [(330, 200), (530, 200), (430, 340)][:len(big)]
    mx = max(len(s) for s in sets.values()) or 1
    out = []
    for (x, y), k in zip(pos, big):
        r = 90 + 70 * math.sqrt(len(sets[k]) / mx)
        out.append(f'<circle cx="{x}" cy="{y}" r="{r:.0f}" fill="{famcol[k]}" fill-opacity=".28" stroke="{famcol[k]}" stroke-width="2"/>')
        out.append(f'<text x="{x}" y="{y - r + 26:.0f}" text-anchor="middle" class="vl">{html.escape(k)} · {len(sets[k])}</text>')
    a, b = big[0], big[1]
    out.append(f'<text x="430" y="205" text-anchor="middle" class="vn">{len(sets[a] & sets[b])}</text>')
    if len(big) == 3:
        c = big[2]
        out.append(f'<text x="430" y="265" text-anchor="middle" class="vn">{len(sets[a] & sets[b] & sets[c])}</text>')
        out.append(f'<text x="365" y="300" text-anchor="middle" class="vn">{len(sets[a] & sets[c])}</text>')
        out.append(f'<text x="495" y="300" text-anchor="middle" class="vn">{len(sets[b] & sets[c])}</text>')
    return f'<svg viewBox="0 0 860 520" class="chart">{"".join(out)}</svg>'

def heat_html(top, m):
    def cell(v):
        a = min(1, v * 2.2)
        return f'<td style="background:rgba(42,120,214,{a:.2f})" title="{v:.0%}">{"" if v >= .999 else f"{v*100:.0f}"}</td>'
    head = "".join(f'<th><span>{html.escape(f["title"][:26])}</span></th>' for f in top)
    rows = "".join(f'<tr><th class="rh">{html.escape(f["title"][:34])}</th>{"".join(cell(v) for v in row)}</tr>' for f, row in zip(top, m))
    return f'<div class="heatwrap"><table class="heat"><tr><th></th>{head}</tr>{rows}</table></div>'

def bars(counter, n=12, fmt="{:,}"):
    items = counter.most_common(n)
    mx = max([v for _, v in items] + [1])
    return "".join(f'<div class="bar"><span class="bl">{html.escape(str(k))}</span><span class="bt"><i style="width:{100*v/mx:.1f}%"></i></span><span class="bv">{fmt.format(v)}</span></div>' for k, v in items)

def timeline(files):
    days = collections.Counter(dt.date.fromtimestamp(f["mtime"]).strftime("%Y-%m") for f in files)
    return bars(collections.Counter(dict(sorted(days.items())[-18:])), 18)

def render(root, files, docs, fams, corpus, overview, audit, truncated=False):
    famcol = {k: PALETTE[i % 8] for i, k in enumerate(fams)}; famcol["other"] = PALETTE[8]
    words = sum(f.get("words", 0) for f in docs)
    newest = max(files, key=lambda f: f["mtime"]) if files else None
    top, m = overlap_matrix(docs)
    dupes = audit["exact_duplicates"]
    strip = [("Files", f"{len(files):,}"), ("Readable docs", f"{len(docs):,}"), ("Words", f"{words:,}"),
             ("Families", str(len(fams))), ("Exact duplicate groups", str(len(dupes))),
             ("Registered identities", f'{sum(1 for f in files if f.get("document_id")):,}'),
             ("Unresolved links", f'{len(audit["unresolved"]):,}'), ("Orphan notes", f'{len(audit["orphans"]):,}'),
             ("Last change", dt.datetime.fromtimestamp(newest["mtime"]).strftime("%b %d, %Y") if newest else "—")]
    fammap = "".join(
        f'<div class="fam" style="--c:{famcol[k]}"><b>{html.escape(k)}</b><small>{sum(1 for f in docs if f["family"]==k)} files</small>'
        f'<ul>{"".join(f"<li>{html.escape(f["title"][:60])}</li>" for f in sorted([d for d in docs if d["family"]==k], key=lambda d:-d["words"])[:5])}</ul></div>'
        for k in fams + ["other"])
    rows = "".join(
        f'<tr data-fam="{html.escape(f["family"])}" data-path="{html.escape(f["path"])}"><td><input class="pick" type="checkbox" aria-label="Select file"><span class="dot" style="background:{famcol[f["family"]]}"></span><a href="{html.escape((Path(root)/f["path"]).resolve().as_uri())}">{html.escape(f["title"][:80])}</a>'
        f'{" <a class=reg href="+html.escape(f["registry_uri"])+">"+html.escape(f["document_id"])+" ↗</a>" if f.get("document_id") else ""}'
        f'<div class="path">{html.escape(f["path"])}</div>{"<div class=ai>"+html.escape(f["ai"])+"</div>" if f.get("ai") else ""}</td>'
        f'<td>{f["ext"]}</td><td class="n">{f["words"]:,}</td><td class="n">{f["headings"]}</td><td class="n">{f["links"]}</td>'
        f'<td>{dt.date.fromtimestamp(f["mtime"])}</td><td class="k">{html.escape(", ".join(f["keys"][:5]))}</td></tr>'
        for f in sorted(docs, key=lambda d: -d["mtime"]))
    dupe_html = "".join(f"<li>{' · '.join(html.escape(p) for p in v[:4])}</li>" for v in dupes[:40]) or "<li class='muted'>None found.</li>"
    recent_html, hubs_html, tags_html, maps_html = dashboard_parts(root, audit)
    explorer = [{"path": f["path"].replace("\\", "/"), "name": f["name"], "bytes": f["bytes"],
                 "uri": (Path(root) / f["path"]).resolve().as_uri(),
                 "document_id": f.get("document_id"), "registry_uri": f.get("registry_uri")} for f in files]
    ov = f'<section class="card ov"><h2>What this folder is</h2><p>{html.escape(overview).replace(chr(10), "<br>")}</p></section>' if overview else ""
    legend = "".join(f'<button class="lg" data-f="{html.escape(k)}" style="--c:{famcol[k]}">{html.escape(k)}</button>' for k in fams + ["other"])
    return TEMPLATE.format(
        title=html.escape(os.path.basename(os.path.abspath(root)) or root), root=html.escape(os.path.abspath(root)), root_json=json.dumps(os.path.abspath(root)),
        when=dt.datetime.now().strftime("%b %d, %Y %H:%M"), ov=ov,
        strip="".join(f'<div class="kpi"><b>{v}</b><span>{k}</span></div>' for k, v in strip),
        bubbles=bubbles_svg(docs, famcol), venn=venn_svg(docs, fams, famcol), heat=heat_html(top, m),
        fammap=fammap, terms=bars(collections.Counter({w: c for w, c in corpus.most_common(14)}), 14),
        types=bars(collections.Counter(f["ext"] for f in files), 10),
        folders=bars(collections.Counter(f["folder"] for f in files), 10),
        time=timeline(files), rows=rows, dupes=dupe_html, legend=legend,
        tree=folder_tree_html(root, audit), recent=recent_html, hubs=hubs_html, tags=tags_html, maps=maps_html,
        vault_uri=html.escape(Path(root).resolve().as_uri()), inbox=audit["inbox"], notes=audit["markdown"], file_count=len(files),
        explorer_json=json.dumps(explorer, ensure_ascii=False).replace("</", "<\\/"),
        warning=(f'<div class="warn">Scan stopped at the configured limit of {len(files):,} files. Increase --max-files for a complete receipt.</div>' if truncated else ""))

TEMPLATE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Snapshot · {title}</title><style>
:root{{--plane:#f5f5f2;--surface:#fcfcfb;--ink:#0b0b0b;--ink2:#52514e;--muted:#898781;--grid:#e1e0d9;--accent:#8257e6}}
@media(prefers-color-scheme:dark){{:root{{--plane:#0e0e0d;--surface:#171716;--ink:#ecebe7;--ink2:#b4b2ab;--muted:#7d7b74;--grid:#2a2a27}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--plane);color:var(--ink);font:15px/1.5 system-ui,Segoe UI,sans-serif}}
main{{max-width:1240px;margin:0 auto;padding:28px 16px 80px}}h1{{font:600 34px/1.15 Georgia,serif;margin:0}}
h2{{font:600 20px Georgia,serif;margin:0 0 12px}}.sub{{color:var(--muted);font-size:13px;margin:6px 0 22px;word-break:break-all}}
.strip{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:0 0 18px}}
.kpi{{background:var(--surface);border:1px solid var(--grid);border-radius:10px;padding:14px}}.kpi b{{display:block;font:600 26px Georgia,serif}}.kpi span{{color:var(--muted);font-size:12.5px}}
.card{{background:var(--surface);border:1px solid var(--grid);border-radius:10px;padding:18px;margin:0 0 18px}}
.reg{{display:inline-block;margin-left:8px;padding:2px 6px;border:1px solid var(--grid);border-radius:5px;font-size:10px;text-decoration:none}}
.ov p{{font:17px/1.6 Georgia,serif;margin:0}}.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:18px}}.grid3{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}
@media(max-width:860px){{.grid2,.grid3{{grid-template-columns:1fr}}}}
.chart{{width:100%;height:auto;display:block}}.chart text{{font-size:11px;fill:var(--ink);pointer-events:none}}.b{{cursor:pointer}}.b.dim{{opacity:.12}}
.vl{{font:600 14px system-ui!important}}.vn{{font:600 18px Georgia!important}}
.legend{{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}}.lg{{border:1px solid var(--c);color:var(--ink);background:transparent;border-radius:999px;padding:3px 10px;font-size:12.5px;cursor:pointer}}.lg.on{{background:var(--c);color:#fff}}
.fams{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}}.fam{{border-left:4px solid var(--c);padding:6px 10px;background:var(--plane);border-radius:6px}}.fam small{{color:var(--muted);margin-left:6px}}.fam ul{{margin:6px 0 0;padding-left:16px;font-size:13px;color:var(--ink2)}}
.bar{{display:grid;grid-template-columns:120px 1fr 60px;gap:8px;align-items:center;font-size:13px;margin:3px 0}}.bl{{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}}.bt{{background:var(--grid);height:9px;border-radius:5px;overflow:hidden}}.bt i{{display:block;height:100%;background:var(--accent)}}.bv{{text-align:right;color:var(--ink2)}}
.heatwrap{{overflow:auto;max-height:640px}}.heat{{border-collapse:collapse;font-size:10.5px}}.heat td{{width:26px;height:22px;text-align:center;border:1px solid var(--surface);color:var(--ink)}}
.heat th span{{writing-mode:vertical-rl;transform:rotate(180deg);display:inline-block;max-height:150px;overflow:hidden;font-weight:400;color:var(--ink2)}}.heat .rh{{text-align:right;font-weight:400;white-space:nowrap;padding-right:6px;color:var(--ink2)}}
input{{width:100%;padding:9px 12px;border:1px solid var(--grid);border-radius:8px;background:var(--plane);color:var(--ink);font:inherit;margin:0 0 10px}}
.tw{{overflow:auto;max-height:720px}}table.files{{width:100%;border-collapse:collapse;font-size:13px}}.files th{{position:sticky;top:0;background:var(--surface);text-align:left;color:var(--muted);font-weight:500;padding:8px;border-bottom:1px solid var(--grid)}}
.files td{{padding:8px;border-bottom:1px solid var(--grid);vertical-align:top}}.n{{text-align:right}}.k{{color:var(--ink2)}}.path{{color:var(--muted);font-size:11.5px}}.ai{{margin-top:4px;color:var(--ink2);font-style:italic}}
.dot{{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px}}.muted{{color:var(--muted)}}ul.d{{font-size:12.5px;color:var(--ink2)}}
.warn{{background:#fff0bd;color:#4b3900;border:1px solid #d7b949;border-radius:8px;padding:10px 14px;margin:12px 0}}.tree-row{{display:flex;justify-content:space-between;border-bottom:1px solid var(--grid);padding-top:4px;padding-bottom:4px}}a{{color:var(--accent)}}.pick{{width:auto;margin:0 8px 0 0}}.movebar{{display:grid;grid-template-columns:1fr auto;gap:8px;margin-bottom:10px}}
.nav{{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}}.nav a,.nav button,.movebar button{{background:var(--surface);border:1px solid var(--grid);border-radius:10px;padding:10px 14px;color:var(--ink);text-decoration:none;cursor:pointer}}.nav .primary{{background:var(--accent);color:white;border-color:var(--accent)}}.section-label{{text-transform:uppercase;letter-spacing:.12em;color:var(--muted);font-size:12px;font-weight:700;margin:28px 0 10px}}.pulse{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.pulse .card b{{display:block;font-size:30px}}.notes{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px}}.note-card{{background:var(--surface);border:1px solid var(--grid);border-radius:10px;padding:14px;min-height:150px}}.note-card b a{{color:var(--ink)}}.note-card p{{color:var(--ink2);font-size:12px}}.note-card time{{color:var(--muted);font-size:11px}}.pills{{display:flex;flex-wrap:wrap;gap:8px}}.pill{{background:var(--surface);border:1px solid var(--grid);border-radius:999px;padding:7px 12px;color:var(--ink);text-decoration:none;cursor:pointer}}.pill.tag{{color:var(--accent);background:color-mix(in srgb,var(--accent) 12%,var(--surface))}}.pill small{{color:var(--muted)}}details.audit>summary{{cursor:pointer;font:600 20px Georgia,serif;margin:24px 0 12px}}@media(max-width:700px){{.pulse{{grid-template-columns:1fr}}}}
.crumbs{{display:flex;gap:5px;flex-wrap:wrap;margin:8px 0 12px}}.crumbs button{{border:0;background:transparent;color:var(--accent);cursor:pointer;padding:3px}}.explorer{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}}.xcard{{position:relative;min-height:128px;background:var(--surface);border:1px solid var(--grid);border-radius:12px;padding:14px;text-align:left;color:var(--ink);overflow:hidden}}button.xcard{{cursor:pointer}}.xcard .ico{{font-size:24px;display:block;margin-bottom:14px}}.xcard b{{display:block;word-break:break-word}}.xcard small{{color:var(--muted)}}.xcard input{{position:absolute;right:10px;top:10px;width:auto}}.explorer-actions{{display:grid;grid-template-columns:1fr auto;gap:8px;margin:12px 0}}.explorer-actions input{{margin:0}}
</style></head><body><main>
<h1>{title}</h1><div class="sub">{root} · snapshot {when}</div>
<div class="nav"><a class="primary" href="{vault_uri}">Open vault</a><a href="#recent">Recent notes</a><a href="#hubs">Folder hubs</a><a href="#wall" onclick="document.querySelector('details.audit').open=true">Find or transfer files</a></div>
{warning}{ov}
<div class="section-label">Vault browser</div><section class="card"><div class="crumbs" id="crumbs"></div><div class="explorer" id="explorer"></div><div class="explorer-actions"><input id="xdest" placeholder="Proposed destination folder or vault"><button id="xplan">Download move proposal for selected files</button></div><p class="muted">Folder cards drill down. File cards open locally; check files to stage a move proposal.</p></section>
<div class="section-label">Vault pulse</div><div class="pulse"><section class="card"><span>Inbox</span><b>{inbox}</b><small>items in inbox-like folders</small></section><section class="card"><span>Documents</span><b>{notes}</b><small>Markdown notes</small></section><section class="card"><span>All files</span><b>{file_count}</b><small>complete snapshot inventory</small></section></div>
<div class="section-label" id="recent">Recent notes</div><div class="notes">{recent}</div>
<div class="section-label">Main maps</div><section class="card"><ul>{maps}</ul></section>
<div class="section-label" id="hubs">Folder hubs</div><div class="pills">{hubs}</div>
<div class="section-label">Tags</div><div class="pills">{tags}</div>
<details class="audit"><summary>Folder analysis and audit</summary><div class="strip">{strip}</div>
<section class="card"><h2>Every document, sized by length</h2><div class="legend">{legend}</div>{bubbles}</section>
<div class="grid2"><section class="card"><h2>How the biggest families overlap</h2>{venn}</section>
<section class="card"><h2>Family map</h2><div class="fams">{fammap}</div></section></div>
<section class="card"><h2>The matrix: which documents share vocabulary</h2><p class="muted" style="margin-top:-6px">The 24 longest documents. Darker = more shared key terms (%).</p>{heat}</section>
<div class="grid3"><section class="card"><h2>Recurring terms</h2>{terms}</section><section class="card"><h2>File types</h2>{types}</section><section class="card"><h2>Subfolders</h2>{folders}</section></div>
<div class="grid2"><section class="card"><h2>Folder tree</h2>{tree}</section><section class="card"><h2>Exact duplicate content</h2><p class="muted">SHA-256 matches. Evidence only; nothing is deleted.</p><ul class="d">{dupes}</ul></section></div>
<section class="card"><h2>When it was written</h2>{time}</section>
<section class="card" id="wall"><h2>The wall: every document</h2><input id="q" placeholder="Filter by title, path, tag, or term…"><div class="movebar"><input id="dest" placeholder="Proposed destination folder (optional)"><button id="plan">Download transfer proposal for checked rows</button></div><div class="tw"><table class="files"><thead><tr><th>Document</th><th>Type</th><th>Words</th><th>Heads</th><th>Links</th><th>Changed</th><th>Key terms</th></tr></thead><tbody id="rows">{rows}</tbody></table></div></section></details>
</main><script>
const XFILES={explorer_json};let xpath='',xselected=new Set();
function children(path){{const prefix=path?path+'/':'';const dirs=new Map(),direct=[];XFILES.forEach(f=>{{if(!f.path.startsWith(prefix))return;const rest=f.path.slice(prefix.length),cut=rest.indexOf('/');if(cut<0)direct.push(f);else{{const d=rest.slice(0,cut);dirs.set(d,(dirs.get(d)||0)+1)}}}});return{{dirs,direct}}}}
function downloadPlan(paths,dest){{const payload={{schema:'vault-transfer-plan/1',created_at:new Date().toISOString(),source_root:{root_json},items:paths.map(path=>({{source_path:path,proposed_destination:dest,status:'PD'}}))}};const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(payload,null,2)],{{type:'application/json'}}));a.download='_VAULT_TRANSFER_PROPOSAL.json';a.click();URL.revokeObjectURL(a.href)}}
function renderExplorer(){{const e=document.getElementById('explorer'),c=document.getElementById('crumbs'),o=children(xpath);e.innerHTML='';c.innerHTML='';const parts=xpath?xpath.split('/'):[];[['Vault',''],...parts.map((p,i)=>[p,parts.slice(0,i+1).join('/')])].forEach(([label,path])=>{{const b=document.createElement('button');b.textContent=label+' /';b.onclick=()=>{{xpath=path;renderExplorer()}};c.appendChild(b)}});o.dirs.forEach((count,name)=>{{const b=document.createElement('button');b.className='xcard';b.innerHTML='<span class="ico">📁</span><b></b><small></small>';b.querySelector('b').textContent=name;b.querySelector('small').textContent=count+' items';b.onclick=()=>{{xpath=(xpath?xpath+'/':'')+name;renderExplorer()}};e.appendChild(b)}});o.direct.forEach(f=>{{const a=document.createElement('article');a.className='xcard';a.innerHTML='<input type="checkbox"><span class="ico">📄</span><b><a></a></b><small></small><a class="reg" hidden></a>';const link=a.querySelector('b a');link.href=f.uri;link.textContent=f.name;a.querySelector('small').textContent=Math.round(f.bytes/1024)+' KB';const reg=a.querySelector('.reg');if(f.registry_uri){{reg.hidden=false;reg.href=f.registry_uri;reg.textContent=f.document_id+' · identity page'}}const box=a.querySelector('input');box.checked=xselected.has(f.path);box.onchange=()=>box.checked?xselected.add(f.path):xselected.delete(f.path);e.appendChild(a)}})}}renderExplorer();
document.getElementById('xplan').onclick=()=>{{if(!xselected.size){{alert('Select at least one file card.');return}}downloadPlan([...xselected],document.getElementById('xdest').value)}};
const rows=[...document.querySelectorAll('#rows tr')];let fam=null;
function apply(){{const q=document.getElementById('q').value.toLowerCase();rows.forEach(r=>{{r.style.display=(!q||r.textContent.toLowerCase().includes(q))&&(!fam||r.dataset.fam===fam)?'':'none'}});
document.querySelectorAll('.lg').forEach(b=>b.classList.toggle('on',b.dataset.f===fam));}}
document.getElementById('q').oninput=apply;
document.querySelectorAll('.tag').forEach(b=>b.onclick=()=>{{document.querySelector('details.audit').open=true;document.getElementById('q').value=b.dataset.tag;apply();location.hash='wall'}});
document.getElementById('plan').onclick=()=>{{const paths=rows.filter(r=>r.querySelector('.pick').checked).map(r=>r.dataset.path);if(!paths.length){{alert('Check at least one row.');return}}downloadPlan(paths,document.getElementById('dest').value)}};
document.querySelectorAll('.lg').forEach(b=>b.onclick=()=>{{fam=fam===b.dataset.f?null:b.dataset.f;apply();
document.querySelectorAll('.b').forEach(g=>{{const c=g.querySelector('circle').getAttribute('fill');g.classList.toggle('dim',!!fam&&c!==b.style.getPropertyValue('--c').trim())}})}});
</script></body></html>"""

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", help="omit to pick a folder in a dialog")
    ap.add_argument("-o", "--out")
    ap.add_argument("--ai", action="store_true", help="add summaries through the local Forge gateway")
    ap.add_argument("--vault", action="store_true", help="write timestamped vault history plus latest.html")
    ap.add_argument("--open", action="store_true", help="open the page when done")
    ap.add_argument("--max-files", type=int, default=5000)
    ap.add_argument("--max-ai", type=int, default=60, help="how many docs get an AI summary")
    ap.add_argument("--history-limit", type=int, default=20,
                    help="timestamped vault snapshots to retain; latest.html is always updated")
    a = ap.parse_args()
    root = a.folder
    if not root:
        import tkinter, tkinter.filedialog
        tkinter.Tk().withdraw()
        root = tkinter.filedialog.askdirectory(title="Pick a folder to snapshot")
        if not root:
            sys.exit("No folder picked.")
    if not os.path.isdir(root):
        sys.exit(f"Not a folder: {root}")
    print(f"Scanning {root} …")
    files = scan(root, a.max_files)
    registered = attach_registry(root, files)
    if registered:
        print(f"Registry: linked {registered} files to stable document identities")
    truncated = len(files) >= a.max_files
    docs, fams, corpus = analyse(root, files)
    audit = vault_audit(root, files, docs)
    overview = ""
    if a.ai:
        print(f"Asking Forge about {min(len(docs), a.max_ai)} documents …")
        overview = ai_pass(root, docs, fams, a.max_ai)
    if a.vault and not a.out:
        report_dir = os.path.join(root, "_VAULT_SNAPSHOTS")
        os.makedirs(report_dir, exist_ok=True)
        out = os.path.join(report_dir, dt.datetime.now().strftime("VAULT_SNAPSHOT_%Y%m%d_%H%M%S.html"))
    else:
        out = a.out or os.path.join(root, "_FOLDER_SNAPSHOT.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(render(root, files, docs, fams, corpus, overview, audit, truncated))
    if a.vault:
        shutil.copyfile(out, os.path.join(os.path.dirname(out), "latest.html"))
        if a.history_limit >= 0:
            history = sorted(Path(os.path.dirname(out)).glob("VAULT_SNAPSHOT_*.html"),
                             key=lambda p: p.stat().st_mtime, reverse=True)
            for old in history[a.history_limit:]:
                try:
                    old.unlink()
                except OSError as error:
                    print(f"Warning: could not prune old snapshot {old}: {error}")
    print(f"Done: {len(files)} files, {len(docs)} docs → {out}")
    if a.open:
        os.startfile(os.path.abspath(out))

if __name__ == "__main__":
    main()
