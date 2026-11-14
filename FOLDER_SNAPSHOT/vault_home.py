"""Build a read-only dashboard for every vault registered with Obsidian."""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG = Path(os.environ.get("APPDATA", "")) / "obsidian" / "obsidian.json"
SKIP_DIRS = {".git", ".obsidian", "node_modules", "_VAULT_SNAPSHOTS"}


def vaults() -> list[Path]:
    data = json.loads(CONFIG.read_text(encoding="utf-8"))
    return [Path(v["path"]) for v in data.get("vaults", {}).values() if Path(v["path"]).is_dir()]


def quick_count(root: Path) -> tuple[int, int, int]:
    folders = files = notes = 0
    for _, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        folders += len(dirs)
        files += len(names)
        notes += sum(n.lower().endswith(".md") for n in names)
    return folders, files, notes


def uri(path: Path) -> str:
    return html.escape(path.resolve().as_uri(), quote=True)


def build(paths: list[Path], out: Path) -> None:
    records = []
    for index, root in enumerate(paths, 1):
        folders, files, notes = quick_count(root)
        latest = root / "_VAULT_SNAPSHOTS" / "latest.html"
        records.append({
            "index": index, "root": root,
            "target": latest if latest.exists() else root,
            "snapshot": latest.exists(), "folders": folders,
            "files": files, "notes": notes,
        })

    total_notes = sum(r["notes"] for r in records)
    total_folders = sum(r["folders"] for r in records)
    total_files = sum(r["files"] for r in records)
    fresh = sum(r["snapshot"] for r in records)
    nav, cards, rows = [], [], []
    for r in records:
        root = r["root"]
        name, path, target = html.escape(root.name), html.escape(str(root)), uri(r["target"])
        badge = "Snapshot ready" if r["snapshot"] else "Needs snapshot"
        state = "ready" if r["snapshot"] else "pending"
        search = f"{name.lower()} {path.lower()}"
        nav.append(f'<a class="nav-item" href="{target}" data-search="{search}"><span class="nav-number">{r["index"]:02}</span><span><b>{name}</b><small>{r["notes"]:,} notes</small></span></a>')
        cards.append(f'''<article class="vault-card" data-search="{search}"><div class="card-top"><span class="folder-icon">▰</span><span class="status {state}">{badge}</span></div><h3>{name}</h3><p class="path">{path}</p><div class="metrics"><span><b>{r["notes"]:,}</b> notes</span><span><b>{r["folders"]:,}</b> folders</span><span><b>{r["files"]:,}</b> files</span></div><a class="open" href="{target}">Open {"snapshot" if r["snapshot"] else "folder"} <span>→</span></a></article>''')
        rows.append(f'<tr data-search="{search}"><td><span class="dot {state}"></span>{name}</td><td>{r["notes"]:,}</td><td>{r["folders"]:,}</td><td>{r["files"]:,}</td><td><a href="{target}">Open →</a></td></tr>')

    generated = f"{dt.datetime.now():%B %d, %Y · %H:%M}"
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Vault Workspace</title><style>
:root{{--bg:#111210;--panel:#191a18;--line:#34362f;--ink:#f4f1e8;--muted:#aaa99f;--accent:#dd7b2b;--accent2:#f1a45d;--green:#59c86f;--sidebar:300px}}*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px Inter,Segoe UI,system-ui,sans-serif}}a{{color:inherit}}.app{{min-height:100vh;display:grid;grid-template-columns:var(--sidebar) 1fr}}aside{{position:sticky;top:0;height:100vh;background:#171816;border-right:1px solid var(--line);padding:22px 16px;display:flex;flex-direction:column;overflow:auto}}
.brand{{display:flex;align-items:center;gap:12px;padding:2px 8px 20px;border-bottom:1px solid var(--line)}}.brand-mark{{width:38px;height:38px;border-radius:10px;background:linear-gradient(145deg,var(--accent2),#9d461a);display:grid;place-items:center;font-size:20px;box-shadow:0 8px 25px #0008}}.brand b{{display:block;font-size:17px}}.brand small{{color:var(--muted)}}.side-label{{color:#77796f;text-transform:uppercase;letter-spacing:.13em;font-size:10px;font-weight:800;margin:22px 9px 9px}}.nav{{display:grid;gap:4px}}.nav-item{{display:flex;gap:11px;align-items:center;padding:9px;border-radius:9px;text-decoration:none;color:#cbc9bf}}.nav-item:hover{{background:#282923;color:#fff}}.nav-number{{display:grid;place-items:center;flex:0 0 31px;height:31px;border:1px solid #41433a;border-radius:7px;color:var(--accent2);font-size:11px;font-weight:800}}.nav-item b{{display:block;max-width:205px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:13px}}.nav-item small{{display:block;color:#7f8177;font-size:11px;margin-top:2px}}.side-foot{{margin-top:auto;border-top:1px solid var(--line);padding:16px 9px 3px;color:#77796f;font-size:11px;line-height:1.5}}
main{{min-width:0}}.hero{{min-height:245px;padding:42px 46px 36px;display:flex;align-items:flex-end;position:relative;overflow:hidden;background:linear-gradient(90deg,#2a1c11e8,#191612d9 55%,#171816ee),repeating-linear-gradient(90deg,#6d4a2b 0 8px,#4b321e 8px 12px,#9a7249 12px 23px,#33271d 23px 27px)}}.hero:before{{content:"";position:absolute;inset:28px 0 auto;height:2px;background:#d19a5d55;box-shadow:0 36px #0008,0 72px #d19a5d33,0 108px #0009}}.hero-content{{position:relative;z-index:1;max-width:900px}}.eyebrow{{text-transform:uppercase;letter-spacing:.28em;color:var(--accent2);font-weight:900;font-size:11px}}h1{{font-family:Georgia,serif;font-size:54px;margin:8px 0;letter-spacing:.04em}}.hero p{{max-width:680px;color:#d1c9bb;font-size:16px;line-height:1.55;margin:0}}
.content{{padding:30px 46px 70px;max-width:1500px}}.toolbar{{display:flex;align-items:center;justify-content:space-between;gap:18px;margin-bottom:24px}}.search{{flex:1;max-width:540px;position:relative}}.search input{{width:100%;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:13px 15px 13px 41px;color:var(--ink);outline:none}}.search input:focus{{border-color:var(--accent)}}.search span{{position:absolute;left:15px;top:12px;color:#888}}.updated{{color:var(--muted);font-size:12px}}.stats{{display:grid;grid-template-columns:repeat(4,minmax(140px,1fr));gap:12px;margin-bottom:32px}}.stat{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:17px}}.stat b{{display:block;font-size:26px;font-family:Georgia,serif}}.stat span{{color:var(--muted);font-size:12px}}.section-head{{display:flex;align-items:end;justify-content:space-between;border-bottom:1px dotted #5a5b52;padding-bottom:10px;margin:30px 0 16px}}h2{{font-family:Georgia,serif;font-size:30px;margin:0}}.section-head span{{color:var(--muted);font-size:12px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(275px,1fr));gap:14px}}.vault-card{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:18px;min-height:220px;display:flex;flex-direction:column;transition:.18s}}.vault-card:hover{{transform:translateY(-2px);border-color:#6b513a;box-shadow:0 14px 30px #0005}}.card-top{{display:flex;justify-content:space-between;align-items:center}}.folder-icon{{font-size:25px;color:var(--accent)}}.status{{font-size:10px;text-transform:uppercase;letter-spacing:.08em;border-radius:999px;padding:5px 8px;background:#2b2c28;color:#aaa}}.status.ready{{color:#8fe09e;background:#18331e}}.vault-card h3{{margin:16px 0 6px;font-size:19px}}.path{{color:#7f8178;font-family:Consolas,monospace;font-size:10px;line-height:1.4;word-break:break-all;margin:0 0 16px}}.metrics{{display:flex;gap:13px;flex-wrap:wrap;color:var(--muted);font-size:11px;margin-top:auto}}.metrics b{{color:#ddd}}.open{{margin-top:16px;text-decoration:none;color:var(--accent2);font-weight:750;font-size:13px}}.open span{{float:right}}.table-wrap{{overflow:auto;border:1px solid var(--line);border-radius:12px;background:var(--panel)}}table{{width:100%;border-collapse:collapse;min-width:650px}}th,td{{padding:13px 15px;text-align:left;border-bottom:1px solid #2b2c28}}th{{font-size:10px;color:#888;text-transform:uppercase;letter-spacing:.1em}}td{{color:#c9c8c0;font-size:13px}}td:first-child{{font-weight:700;color:#eee}}td a{{color:var(--accent2);text-decoration:none}}.dot{{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:9px;background:#777}}.dot.ready{{background:var(--green)}}[hidden]{{display:none!important}}
@media(max-width:900px){{.app{{display:block}}aside{{position:relative;height:auto;border-right:0;border-bottom:1px solid var(--line)}}.nav{{grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}}.side-foot{{display:none}}.hero,.content{{padding-left:22px;padding-right:22px}}h1{{font-size:38px}}.stats{{grid-template-columns:repeat(2,1fr)}}}}</style></head><body><div class="app">
<aside><div class="brand"><div class="brand-mark">⌂</div><div><b>Vault Workspace</b><small>Read-only snapshot home</small></div></div><div class="side-label">Registered vaults</div><nav class="nav">{''.join(nav)}</nav><div class="side-foot">This dashboard opens snapshots and folders only. It never moves, renames, or deletes files.</div></aside>
<main><header class="hero"><div class="hero-content"><div class="eyebrow">Faith Through Physics · Knowledge Campus</div><h1>Vault Home</h1><p>One place to enter every registered research vault, inspect its latest snapshot, and follow the connected folders that make up the wider corpus.</p></div></header><div class="content"><div class="toolbar"><label class="search"><span>⌕</span><input id="search" type="search" placeholder="Find a vault or path…" autocomplete="off"></label><div class="updated">Generated {generated}</div></div>
<section class="stats"><div class="stat"><b>{len(records)}</b><span>registered vaults</span></div><div class="stat"><b>{total_notes:,}</b><span>Markdown notes</span></div><div class="stat"><b>{total_folders:,}</b><span>folders mapped</span></div><div class="stat"><b>{fresh}/{len(records)}</b><span>snapshots ready</span></div></section><div class="section-head"><h2>Workspaces</h2><span>{total_files:,} files across the registered campus</span></div><section class="grid" id="cards">{''.join(cards)}</section><div class="section-head"><h2>Vault directory</h2><span>Compact inventory</span></div><div class="table-wrap"><table><thead><tr><th>Vault</th><th>Notes</th><th>Folders</th><th>Files</th><th></th></tr></thead><tbody>{''.join(rows)}</tbody></table></div></div></main></div>
<script>const q=document.getElementById('search');q.addEventListener('input',()=>{{const s=q.value.trim().toLowerCase();document.querySelectorAll('[data-search]').forEach(el=>el.hidden=s&&!el.dataset.search.includes(s));}});</script></body></html>'''
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--snapshot", action="store_true")
    ap.add_argument("--open", action="store_true")
    ap.add_argument("--max-files", type=int, default=25000)
    ap.add_argument("-o", "--out")
    args = ap.parse_args()
    paths = vaults()
    if args.snapshot:
        for root in paths:
            print(f"Snapshot: {root}")
            subprocess.run([sys.executable, str(HERE / "folder_snapshot.py"), str(root), "--vault", "--max-files", str(args.max_files)], check=False)
    out = Path(args.out) if args.out else HERE / "_VAULT_HOME.html"
    build(paths, out)
    print(f"Vault home: {out}")
    if args.open:
        os.startfile(out)


if __name__ == "__main__":
    main()
