"""Local, resumable tree navigator for preservation-first folder migrations.

The browser records routing decisions and exports proposals. It never copies,
moves, renames, overwrites, or deletes corpus content. Decisions live under
LOCALAPPDATA so repeated snapshots do not contaminate the source tree.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import threading
import webbrowser
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path, PurePosixPath
from urllib.parse import parse_qs, urlparse


HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = Path(r"C:\Users\David\Documents\faiththruphysics.com")
LEGACY_V5_ROOT = DEFAULT_ROOT / "10_VAULTS" / "_Theophysics_v5"
DEFAULT_DEST_ROOT = Path(r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics")
DESTINATIONS = [
    ("10_MEDIA", "10_MEDIA"),
    ("20_SYSTEM", "20_SYSTEM"),
    ("30_SUPPORT", "30_SUPPORT"),
    ("41_WORKBENCH", "40_VAULTS/41_WORKBENCH"),
    ("42_PROTOCANON", "40_VAULTS/42_PROTOCANON"),
    ("43_CLAIMS_AND_PROOFS", "40_VAULTS/43_CLAIMS_AND_PROOFS"),
    ("44_MASTER_EQUATION", "40_VAULTS/44_MASTER_EQUATION"),
    ("45_CROSS_DOMAIN", "40_VAULTS/45_CROSS_DOMAIN"),
    ("46_FRAMEWORKS", "40_VAULTS/46_FRAMEWORKS"),
    ("47_FAITH_THROUGH_PHYSICS", "40_VAULTS/47_FAITH_THROUGH_PHYSICS"),
    ("48_PRODUCTION", "40_VAULTS/48_PRODUCTION"),
    ("49_SOCIAL_MEDIA", "40_VAULTS/49_SOCIAL_MEDIA"),
    ("50_PUBLISHED", "50_PUBLISHED"),
    ("60_DATA", "60_DATA"),
    ("90_ARCHIVE", "90_ARCHIVE"),
]


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def atomic_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(temp, path)


def state_dir(root: Path) -> Path:
    local = Path(os.environ.get("LOCALAPPDATA", str(HERE)))
    key = hashlib.sha256(str(root.resolve()).casefold().encode()).hexdigest()[:16]
    return local / "Theophysics" / "MigrationWorkbench" / key


def safe_kind(path: Path) -> str:
    """Classify without allowing a broken junction/reparse point to abort a scan."""
    try:
        if path.is_dir():
            return "folder"
        if path.is_file():
            return "file"
        return "unavailable"
    except OSError:
        return "unavailable"


def shallow_measure(path: Path) -> dict:
    """Inspect one level only. This is intentionally not a recursive scan."""
    kind = safe_kind(path)
    if kind == "unavailable":
        return {"files": 0, "folders": 0, "bytes": 0, "errors": 1, "has_children": False}
    if kind == "file":
        try:
            return {"files": 1, "folders": 0, "bytes": path.stat().st_size, "errors": 0, "has_children": False}
        except OSError:
            return {"files": 1, "folders": 0, "bytes": 0, "errors": 1, "has_children": False}
    files = folders = size = errors = 0
    try:
        children = list(path.iterdir())
    except OSError:
        return {"files": 0, "folders": 0, "bytes": 0, "errors": 1, "has_children": False}
    for child in children:
        child_kind = safe_kind(child)
        if child_kind == "folder":
            folders += 1
        elif child_kind == "file":
            files += 1
            try:
                size += child.stat().st_size
            except OSError:
                errors += 1
        else:
            errors += 1
    return {"files": files, "folders": folders, "bytes": size, "errors": errors, "has_children": bool(children)}


class Workbench:
    def __init__(self, root: Path, destination_root: Path):
        self.root = root.resolve()
        self.destination_root = destination_root.resolve()
        self.storage = state_dir(self.root)
        self.state_path = self.storage / "decisions.json"
        self.inventory_path = self.storage / "inventory.json"
        self.lock = threading.Lock()
        self.decisions = self._load(
            self.state_path,
            {"schema": "migration-rulings/1", "root": str(self.root), "items": {}},
        )
        self.inventory = self._load(self.inventory_path, {"generated_at": None, "items": []})
        self._import_legacy_v5_rulings()

    def _import_legacy_v5_rulings(self) -> None:
        """Carry the prior v5-only rulings into a campus-root workbench once."""
        if self.root != DEFAULT_ROOT.resolve() or self.decisions.get("items"):
            return
        legacy_path = state_dir(LEGACY_V5_ROOT) / "decisions.json"
        legacy = self._load(legacy_path, {"items": {}})
        old_items = legacy.get("items", {})
        if not old_items:
            return
        prefix = LEGACY_V5_ROOT.relative_to(self.root).as_posix()
        self.decisions["items"] = {f"{prefix}/{key}": value for key, value in old_items.items()}
        self.decisions["imported_from"] = str(legacy_path)
        self.decisions["updated_at"] = now()
        atomic_json(self.state_path, self.decisions)

    @staticmethod
    def _load(path: Path, default):
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return default

    def resolve_relative(self, raw: str = "") -> tuple[str, Path]:
        clean = str(raw or "").replace("\\", "/").strip("/")
        pure = PurePosixPath(clean)
        if pure.is_absolute() or any(part in {"", ".", ".."} for part in pure.parts):
            if clean:
                raise ValueError("Invalid relative path")
        target = (self.root.joinpath(*pure.parts) if clean else self.root).resolve()
        try:
            target.relative_to(self.root)
        except ValueError as error:
            raise ValueError("Path leaves the selected root") from error
        if not target.exists():
            raise ValueError(f"Path no longer exists: {clean or '.'}")
        return clean, target

    def _ruling(self, relative: str) -> dict:
        return self.decisions.get("items", {}).get(relative, {})

    def resolve_destination(self, raw: str = "") -> tuple[str, Path]:
        clean = str(raw or "").replace("\\", "/").strip("/")
        pure = PurePosixPath(clean)
        if pure.is_absolute() or any(part in {"", ".", ".."} for part in pure.parts):
            if clean:
                raise ValueError("Invalid destination path")
        target = (self.destination_root.joinpath(*pure.parts) if clean else self.destination_root).resolve()
        try:
            target.relative_to(self.destination_root)
        except ValueError as error:
            raise ValueError("Destination leaves the campus destination root") from error
        if safe_kind(target) != "folder":
            raise ValueError(f"Destination folder does not exist: {clean or '.'}")
        return clean, target

    def list_destination(self, raw: str = "") -> dict:
        relative, target = self.resolve_destination(raw)
        try:
            folders = sorted((p for p in target.iterdir() if safe_kind(p) == "folder"), key=lambda p: p.name.casefold())
        except OSError as error:
            raise ValueError(f"Cannot read destination folder: {error}") from error
        return {
            "current_path": relative,
            "current_full_path": str(target),
            "items": [{
                "name": path.name,
                "relative_path": path.relative_to(self.destination_root).as_posix(),
                "has_children": any(safe_kind(child) == "folder" for child in path.iterdir()),
            } for path in folders],
        }

    def item_record(self, path: Path) -> dict:
        relative = path.relative_to(self.root).as_posix()
        try:
            modified = datetime.fromtimestamp(path.stat().st_mtime).isoformat()
        except OSError:
            modified = ""
        return {
            "name": path.name,
            "relative_path": relative,
            "path": str(path),
            "kind": safe_kind(path),
            **shallow_measure(path),
            "modified": modified,
            "ruling": self._ruling(relative),
        }

    def list_directory(self, raw: str = "") -> dict:
        relative, target = self.resolve_relative(raw)
        if safe_kind(target) != "folder":
            raise ValueError("Only folders can be listed")
        try:
            children = sorted(target.iterdir(), key=lambda p: (safe_kind(p) != "folder", p.name.casefold()))
        except OSError as error:
            raise ValueError(f"Cannot read folder: {error}") from error
        parts = list(PurePosixPath(relative).parts) if relative else []
        breadcrumbs = [{"name": self.root.name, "path": ""}]
        breadcrumbs.extend(
            {"name": part, "path": "/".join(parts[: index + 1])}
            for index, part in enumerate(parts)
        )
        return {
            "current_path": relative,
            "current_full_path": str(target),
            "breadcrumbs": breadcrumbs,
            "items": [self.item_record(path) for path in children],
            "generated_at": now(),
        }

    def refresh(self, raw: str = "") -> dict:
        listing = self.list_directory(raw)
        if not raw:
            with self.lock:
                self.inventory = {"generated_at": listing["generated_at"], "items": listing["items"]}
                atomic_json(self.inventory_path, self.inventory)
        return listing

    def payload(self):
        listing = self.list_directory("")
        with self.lock:
            saved = len(self.decisions.get("items", {}))
        mode = "campus" if self.root == DEFAULT_ROOT.resolve() else ("destination" if self.root == self.destination_root else "source")
        return {
            "root": str(self.root),
            "root_name": self.root.name,
            "destination_root": str(self.destination_root),
            "mode": mode,
            "generated_at": listing["generated_at"],
            "items": listing["items"],
            "saved_rulings": saved,
            "destinations": [{"label": label, "relative": relative} for label, relative in DESTINATIONS],
            "storage": str(self.storage),
        }

    def assign(self, identifiers: list[str], status: str, destination: str = "", note: str = "") -> None:
        if status == "APPROVED":
            destination, _ = self.resolve_destination(destination)
            if not destination:
                raise ValueError("Choose a destination below the destination root")
        if status not in {"APPROVED", "HOLD", "SPLIT", "EXCLUDE", "UNREVIEWED"}:
            raise ValueError("Unknown status")
        normalized = []
        for identifier in identifiers:
            relative, target = self.resolve_relative(identifier)
            if not relative or target == self.root:
                raise ValueError("The selected root itself cannot receive a ruling")
            normalized.append(relative)
        with self.lock:
            entries = self.decisions.setdefault("items", {})
            for relative in normalized:
                if status == "UNREVIEWED":
                    entries.pop(relative, None)
                else:
                    entries[relative] = {
                        "status": status,
                        "destination": destination if status == "APPROVED" else "",
                        "note": note[:500],
                        "decided_at": now(),
                        "authority": "David",
                    }
            self.decisions["updated_at"] = now()
            atomic_json(self.state_path, self.decisions)

    def export(self) -> Path:
        root_items = {item["relative_path"] for item in self.list_directory("")["items"]}
        with self.lock:
            ruling_keys = set(self.decisions.get("items", {}))
        keys = sorted(root_items | ruling_keys, key=str.casefold)
        rows = []
        for relative in keys:
            try:
                normalized, source = self.resolve_relative(relative)
            except ValueError:
                rows.append({
                    "source": str(self.root / Path(relative)), "proposed_destination": "",
                    "status": "HOLD", "note": "Source no longer exists", "authority": "system",
                    "files": 0, "folders": 0, "bytes": 0,
                })
                continue
            ruling = self._ruling(normalized)
            destination = ruling.get("destination", "")
            stats = shallow_measure(source)
            rows.append({
                "source": str(source),
                "proposed_destination": str(self.destination_root / destination / source.name) if destination else "",
                "status": ruling.get("status", "UNREVIEWED"),
                "note": ruling.get("note", ""),
                "authority": ruling.get("authority", ""),
                "files": stats["files"], "folders": stats["folders"], "bytes": stats["bytes"],
            })
        output = self.storage / f"MIGRATION_PROPOSAL_{datetime.now():%Y%m%d-%H%M%S}.json"
        document = {
            "schema": "migration-proposal/1", "created_at": now(),
            "source_root": str(self.root), "destination_root": str(self.destination_root),
            "items": rows, "execution_authorized": False,
        }
        atomic_json(output, document)
        atomic_json(self.storage / "LATEST_MIGRATION_PROPOSAL.json", document)
        return output


PAGE = r'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Migration Workbench</title><style>
:root{--bg:#0e0e0d;--card:#191918;--line:#30302e;--ink:#eee;--muted:#999;--accent:#8b5cf6;--good:#36b37e;--hold:#f0b429;--split:#e879f9;--danger:#e56b6f}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px system-ui,Segoe UI,sans-serif;overflow:hidden}button,select{font:inherit}.top{height:116px;border-bottom:1px solid var(--line);padding:15px 20px;background:#141413}.titleline{display:flex;align-items:center;gap:12px}.titleline h1{font-size:21px;margin:0}.mode{font-size:11px;text-transform:uppercase;letter-spacing:.1em;color:var(--accent);border:1px solid var(--accent);border-radius:999px;padding:3px 8px}.rootline{color:var(--muted);font-size:12px;margin:5px 0 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.crumbs{display:flex;align-items:center;gap:4px;overflow:auto;white-space:nowrap}.crumbs button{background:none;border:0;color:var(--accent);cursor:pointer;padding:3px}.crumbs span{color:var(--muted)}.workspace{display:grid;grid-template-columns:minmax(220px,18vw) minmax(500px,1fr) minmax(250px,22vw);height:calc(100vh - 116px)}.treepane,.destpane{overflow:auto;padding:10px 6px;background:#121211}.treepane{border-right:1px solid var(--line)}.destpane{border-left:1px solid var(--line)}.tree-title{padding:8px 12px;color:var(--muted);font-size:11px;text-transform:uppercase;letter-spacing:.12em}.tree-help{padding:0 12px 10px;color:var(--muted);font-size:11px;line-height:1.4}.tree-row{display:flex;align-items:center;min-height:30px;border-radius:5px;padding-right:6px;cursor:pointer;white-space:nowrap}.tree-row:hover{background:#222220}.tree-row.current{background:#2a2438;color:#fff}.dest-row{border:1px solid transparent}.dest-row.dragover{border-color:var(--good);background:#183126}.twisty{width:22px;text-align:center;color:var(--muted);flex:none}.tree-name{overflow:hidden;text-overflow:ellipsis}.contents{display:flex;flex-direction:column;min-width:0;background:var(--bg)}.actionbar{display:flex;align-items:center;gap:7px;flex-wrap:wrap;padding:10px 14px;border-bottom:1px solid var(--line);background:#151514}.actionbar button,.actionbar select{background:#242422;color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:7px 9px}.actionbar button{cursor:pointer}.actionbar .route{background:var(--accent);border-color:var(--accent)}.actionbar .hold{color:var(--hold)}.actionbar .split{color:var(--split)}.actionbar .exclude{color:var(--danger)}.spacer{flex:1}.statusline{display:flex;gap:16px;padding:8px 16px;color:var(--muted);font-size:12px;border-bottom:1px solid var(--line)}.tablewrap{overflow:auto;flex:1}table{width:100%;border-collapse:collapse}th{position:sticky;top:0;background:#171716;color:var(--muted);font-size:11px;text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);z-index:2}td{padding:8px 10px;border-bottom:1px solid #242422;vertical-align:middle}tr:hover td{background:#171716}tr.selected td{background:#211d2c}tr[draggable=true]{cursor:grab}.check{width:34px}.namecell{min-width:220px}.namebutton{border:0;background:none;color:var(--ink);padding:0;cursor:pointer;text-align:left;font-weight:550}.namebutton.folder{color:#d9ccff}.kind,.size,.count,.modified{color:var(--muted);white-space:nowrap}.badge{display:inline-block;font-size:10px;border:1px solid var(--line);border-radius:999px;padding:3px 7px;color:var(--muted);white-space:nowrap}.badge.APPROVED{border-color:var(--good);color:var(--good)}.badge.HOLD{border-color:var(--hold);color:var(--hold)}.badge.SPLIT{border-color:var(--split);color:var(--split)}.badge.EXCLUDE{border-color:var(--danger);color:var(--danger)}.destination{display:block;color:var(--muted);font-size:11px;margin-top:3px;max-width:300px;overflow:hidden;text-overflow:ellipsis}.empty{padding:40px;color:var(--muted);text-align:center}.notice{position:fixed;right:18px;bottom:18px;max-width:520px;background:#242422;border:1px solid var(--line);padding:11px 14px;border-radius:8px;box-shadow:0 8px 30px #0008;display:none}.notice.error{border-color:var(--danger);color:#ffc1c3}@media(max-width:1100px){.workspace{grid-template-columns:220px 1fr 240px}.optional{display:none}}
</style></head><body>
<header class="top"><div class="titleline"><h1>Migration Workbench</h1><span class="mode" id="mode"></span></div><div class="rootline" id="rootline"></div><nav class="crumbs" id="crumbs"></nav></header>
<div class="workspace"><aside class="treepane"><div class="tree-title">Folders</div><div id="tree"></div></aside><main class="contents">
<div class="actionbar"><select id="destination"><option value="">Route selected to...</option></select><button class="route" onclick="routeSelected()">Route</button><button class="hold" onclick="setStatus('HOLD')">Hold</button><button class="split" onclick="setStatus('SPLIT')">Split</button><button class="exclude" onclick="setStatus('EXCLUDE')">Exclude</button><button onclick="setStatus('UNREVIEWED')">Clear</button><span class="spacer"></span><button onclick="openSelected()">Open in Explorer</button><button onclick="inspectSelected()">Detailed snapshot</button><button onclick="refreshCurrent()">Refresh</button><button onclick="exportPlan()">Export proposal</button></div>
<div class="statusline"><span id="location"></span><span id="selection">0 selected</span><span id="counts"></span></div><div class="tablewrap"><table><thead><tr><th class="check"><input id="selectall" type="checkbox"></th><th>Name</th><th>Type</th><th>Files</th><th>Folders</th><th>Direct size</th><th class="optional">Modified</th><th>Routing status</th></tr></thead><tbody id="rows"></tbody></table><div class="empty" id="empty">This folder is empty.</div></div>
</main><aside class="destpane"><div class="tree-title">Move-to proposal</div><div class="tree-help">Select rows, then drag them onto a folder below. This records a proposal only.</div><div id="desttree"></div></aside></div><div class="notice" id="notice"></div>
<script>
let app=null,current='',listing=null;const selected=new Set(),cache=new Map(),expanded=new Set(['']),destCache=new Map(),destExpanded=new Set(['']);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const enc=s=>encodeURIComponent(s).replaceAll("'",'%27');const nav=s=>loadDir(decodeURIComponent(s));const fmt=n=>n<1024?n+' B':n<1048576?(n/1024).toFixed(1)+' KB':n<1073741824?(n/1048576).toFixed(1)+' MB':(n/1073741824).toFixed(2)+' GB';
async function api(path,body){const r=await fetch(path,{method:body?'POST':'GET',headers:{'Content-Type':'application/json'},body:body?JSON.stringify(body):null});if(!r.ok){let t=await r.text();try{t=JSON.parse(t).error}catch{}throw new Error(t)}return r.json()}
function tell(text,error=false){const n=document.getElementById('notice');n.textContent=text;n.className='notice'+(error?' error':'');n.style.display='block';clearTimeout(tell.timer);tell.timer=setTimeout(()=>n.style.display='none',5000)}
async function start(){app=await api('/api/state');document.getElementById('rootline').textContent=app.root;document.getElementById('mode').textContent=app.mode+' mode';document.getElementById('destination').innerHTML='<option value="">Route selected to...</option>'+app.destinations.map(d=>`<option value="${esc(d.relative)}">${esc(d.label)}</option>`).join('');await getDest('');await loadDir('');}
async function getDir(path,force=false){if(!force&&cache.has(path))return cache.get(path);const data=await api('/api/list?path='+enc(path));cache.set(path,data);return data}
async function loadDir(path){try{path=decodeURIComponent(path);listing=await getDir(path);current=listing.current_path;selected.clear();expanded.add(current);renderAll()}catch(e){tell(e.message,true)}}
function renderAll(){renderCrumbs();renderTree();renderRows();renderDest();document.getElementById('location').textContent=listing.current_full_path;const folders=listing.items.filter(x=>x.kind==='folder').length;document.getElementById('counts').textContent=`${listing.items.length} items · ${folders} folders`;renderSelection()}
function renderCrumbs(){document.getElementById('crumbs').innerHTML=listing.breadcrumbs.map((b,i)=>`${i?'<span>›</span>':''}<button onclick="loadDir('${enc(b.path)}')">${esc(b.name)}</button>`).join('')}
function treeChildren(path,depth){const data=cache.get(path);if(!data)return'';return data.items.filter(x=>x.kind==='folder').map(x=>{const p=x.relative_path,open=expanded.has(p),loaded=cache.has(p),active=p===current;return `<div><div class="tree-row ${active?'current':''}" style="padding-left:${depth*15+4}px"><span class="twisty" onclick="event.stopPropagation();toggleTree('${enc(p)}')">${x.has_children?(open?'▾':'▸'):''}</span><span class="tree-name" onclick="loadDir('${enc(p)}')">📁 ${esc(x.name)}</span></div>${open&&loaded?treeChildren(p,depth+1):''}</div>`}).join('')}
function renderTree(){const rootActive=current===''?'current':'';document.getElementById('tree').innerHTML=`<div class="tree-row ${rootActive}"><span class="twisty" onclick="toggleTree('')">${expanded.has('')?'▾':'▸'}</span><span class="tree-name" onclick="loadDir('')">📁 ${esc(app.root_name)}</span></div>${expanded.has('')?treeChildren('',1):''}`}
async function toggleTree(encoded){const path=decodeURIComponent(encoded);if(expanded.has(path)){expanded.delete(path);renderTree();return}expanded.add(path);try{await getDir(path);renderTree()}catch(e){tell(e.message,true)}}
async function getDest(path){if(destCache.has(path))return destCache.get(path);const data=await api('/api/dest-list?path='+enc(path));destCache.set(path,data);return data}
function destChildren(path,depth){const data=destCache.get(path);if(!data)return'';return data.items.map(x=>{const p=x.relative_path,open=destExpanded.has(p);return `<div><div class="tree-row dest-row" style="padding-left:${depth*15+4}px" ondragover="destOver(event)" ondragleave="destLeave(event)" ondrop="dropRoute(event,'${enc(p)}')"><span class="twisty" onclick="event.stopPropagation();toggleDest('${enc(p)}')">${x.has_children?(open?'▾':'▸'):''}</span><span class="tree-name" onclick="toggleDest('${enc(p)}')">📁 ${esc(x.name)}</span></div>${open?destChildren(p,depth+1):''}</div>`}).join('')}
function renderDest(){document.getElementById('desttree').innerHTML=`<div class="tree-row dest-row" ondragover="destOver(event)" ondragleave="destLeave(event)" ondrop="dropRoute(event,'')"><span class="twisty" onclick="toggleDest('')">${destExpanded.has('')?'▾':'▸'}</span><span class="tree-name" onclick="toggleDest('')">📁 ${esc(app.destination_root.split('\\').pop())}</span></div>${destExpanded.has('')?destChildren('',1):''}`}
async function toggleDest(encoded){const path=decodeURIComponent(encoded);if(path&&destExpanded.has(path)){destExpanded.delete(path);renderDest();return}destExpanded.add(path);try{await getDest(path);renderDest()}catch(e){tell(e.message,true)}}
function dragRows(event,path){if(!selected.has(path)){selected.clear();selected.add(path);renderRows();renderSelection()}event.dataTransfer.setData('application/json',JSON.stringify([...selected]));event.dataTransfer.effectAllowed='copy'}
function destOver(event){event.preventDefault();event.currentTarget.classList.add('dragover');event.dataTransfer.dropEffect='copy'}
function destLeave(event){event.currentTarget.classList.remove('dragover')}
async function dropRoute(event,encoded){event.preventDefault();event.currentTarget.classList.remove('dragover');const destination=decodeURIComponent(encoded);if(!destination){tell('Drop onto a numbered folder below the destination root.',true);return}let paths=[...selected];try{const carried=JSON.parse(event.dataTransfer.getData('application/json')||'[]');if(carried.length)paths=carried}catch{}if(!paths.length){tell('Select source items first.',true);return}await assign(paths,'APPROVED',destination)}
function renderRows(){const body=document.getElementById('rows'),empty=document.getElementById('empty');empty.style.display=listing.items.length?'none':'block';body.innerHTML=listing.items.map(x=>{const s=x.ruling.status||'UNREVIEWED',d=x.ruling.destination||'',checked=selected.has(x.relative_path);return `<tr draggable="true" ondragstart="dragRows(event,'${enc(x.relative_path)}')" class="${checked?'selected':''}"><td class="check"><input type="checkbox" data-path="${esc(x.relative_path)}" ${checked?'checked':''} onchange="pick(this)"></td><td class="namecell"><button class="namebutton ${x.kind}" onclick="${x.kind==='folder'?`loadDir('${enc(x.relative_path)}')`:`openPath('${enc(x.relative_path)}')`}">${x.kind==='folder'?'📁':'📄'} ${esc(x.name)}</button></td><td class="kind">${x.kind}</td><td class="count">${x.files.toLocaleString()}</td><td class="count">${x.folders.toLocaleString()}</td><td class="size">${fmt(x.bytes)}</td><td class="modified optional">${x.modified?new Date(x.modified).toLocaleDateString():''}</td><td><span class="badge ${s}">${s}</span>${d?`<span class="destination">→ ${esc(d)}</span>`:''}</td></tr>`}).join('');document.getElementById('selectall').checked=listing.items.length>0&&selected.size===listing.items.length}
function pick(box){box.checked?selected.add(box.dataset.path):selected.delete(box.dataset.path);renderRows();renderSelection()}
function renderSelection(){document.getElementById('selection').textContent=selected.size+' selected'}
document.getElementById('selectall').onchange=e=>{selected.clear();if(e.target.checked)listing.items.forEach(x=>selected.add(x.relative_path));renderRows();renderSelection()};
function requireSelected(one=false){if(!selected.size){tell('Select at least one item.',true);return false}if(one&&selected.size!==1){tell('Select exactly one item for this action.',true);return false}return true}
async function routeSelected(){if(!requireSelected())return;const destination=document.getElementById('destination').value;if(!destination){tell('Choose a destination first.',true);return}await assign([...selected],'APPROVED',destination)}
async function setStatus(status){if(!requireSelected())return;await assign([...selected],status,'')}
async function assign(paths,status,destination){try{await api('/api/assign',{paths,status,destination});cache.clear();selected.clear();listing=await getDir(current,true);renderAll();tell(`${paths.length} ruling${paths.length===1?'':'s'} saved.`)}catch(e){tell(e.message,true)}}
async function refreshCurrent(){try{await api('/api/refresh',{path:current});cache.delete(current);listing=await getDir(current,true);renderAll();tell('Folder refreshed; saved rulings preserved.')}catch(e){tell(e.message,true)}}
async function exportPlan(){try{const x=await api('/api/export',{});tell('Proposal written: '+x.path)}catch(e){tell(e.message,true)}}
async function openPath(encoded){try{await api('/api/open',{path:decodeURIComponent(encoded)})}catch(e){tell(e.message,true)}}
async function openSelected(){if(!requireSelected(true))return;await openPath(enc([...selected][0]))}
async function inspectSelected(){if(!requireSelected(true))return;const path=[...selected][0],item=listing.items.find(x=>x.relative_path===path);if(item?.kind!=='folder'){tell('Detailed snapshots require a folder.',true);return}try{await api('/api/inspect',{path});cache.clear();listing=await getDir(current,true);renderAll();tell('Detailed snapshot started; folder marked SPLIT.')}catch(e){tell(e.message,true)}}
start().catch(e=>tell(e.message,true));
</script></body></html>'''


def handler_for(app: Workbench):
    class Handler(BaseHTTPRequestHandler):
        def send_json(self, value, status=200):
            data = json.dumps(value, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def send_json_call(self, callback):
            try:
                self.send_json(callback())
            except Exception as error:
                self.send_json({"error": str(error)}, 400)

        def do_GET(self):
            request = urlparse(self.path)
            if request.path == "/":
                data = PAGE.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            elif request.path == "/api/state":
                self.send_json_call(app.payload)
            elif request.path == "/api/list":
                relative = parse_qs(request.query).get("path", [""])[0]
                self.send_json_call(lambda: app.list_directory(relative))
            elif request.path == "/api/dest-list":
                relative = parse_qs(request.query).get("path", [""])[0]
                self.send_json_call(lambda: app.list_destination(relative))
            else:
                self.send_json({"error": "not found"}, 404)

        def do_POST(self):
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if length > 1_000_000:
                    raise ValueError("Request too large")
                body = json.loads(self.rfile.read(length) or b"{}")
                request = urlparse(self.path).path
                if request == "/api/assign":
                    identifiers = body.get("paths") or body.get("names") or []
                    app.assign(identifiers, body.get("status", ""), body.get("destination", ""), body.get("note", ""))
                    result = {"ok": True}
                elif request == "/api/refresh":
                    result = app.refresh(body.get("path", ""))
                elif request == "/api/export":
                    result = {"path": str(app.export())}
                elif request == "/api/open-storage":
                    app.storage.mkdir(parents=True, exist_ok=True)
                    os.startfile(app.storage)
                    result = {"ok": True}
                elif request == "/api/open":
                    _, target = app.resolve_relative(body.get("path", body.get("name", "")))
                    os.startfile(target if safe_kind(target) == "folder" else target.parent)
                    result = {"ok": True}
                elif request == "/api/inspect":
                    relative, target = app.resolve_relative(body.get("path", body.get("name", "")))
                    if not relative or safe_kind(target) != "folder":
                        raise ValueError("Detailed snapshots require a folder")
                    subprocess.Popen([sys.executable, str(HERE / "folder_snapshot.py"), str(target), "--open", "--max-files", "25000"])
                    app.assign([relative], "SPLIT")
                    result = {"ok": True}
                else:
                    raise ValueError("Unknown endpoint")
                self.send_json(result)
            except Exception as error:
                self.send_json({"error": str(error)}, 400)

        def log_message(self, format, *args):
            return

    return Handler


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--destination-root", type=Path, default=DEFAULT_DEST_ROOT)
    parser.add_argument("--port", type=int, default=43128)
    parser.add_argument("--no-open", action="store_true")
    args = parser.parse_args()
    if safe_kind(args.root) != "folder":
        raise SystemExit(f"Source folder not found: {args.root}")
    app = Workbench(args.root, args.destination_root)
    app.refresh("")
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler_for(app))
    url = f"http://127.0.0.1:{args.port}/"
    print(
        f"Migration Workbench: {url}\nRoot: {app.root}\n"
        f"Decisions: {app.storage}\nClose this window to stop the Workbench."
    )
    if not args.no_open:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
