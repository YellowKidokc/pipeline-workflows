"""Build one self-contained FIS-style HTML dossier from filesystem facts.

The corpus is read-only. The HTML is the workflow state and includes JSON syntax
inside an application/yaml block (JSON is valid YAML 1.2).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import os
from pathlib import Path
import re
import webbrowser

DEFAULT_ROOT = Path(r"C:\Users\David\Documents\faiththruphysics.com")
DEFAULT_MIM = DEFAULT_ROOT / r"._FaiththruPhysics\50_PRODUCTION_AND_PUBLICATION\ZZZ_MASTER_FOLDER_MATH_IS_MORAL"
HERE = Path(__file__).resolve().parent
DEFAULT_OUTPUT = HERE / "PAPER_DOSSIER_INTELLIGENCE.html"
DATA_ID = "paper-dossier-yaml"
PAPER_RE = re.compile(r"^\d{2}_MIM\.\d{2}_", re.I)
MEDIA = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg", ".bmp", ".tif", ".tiff",
         ".mp3", ".wav", ".m4a", ".flac", ".aac", ".ogg", ".mp4", ".mov", ".mkv",
         ".avi", ".webm", ".m4v", ".srt", ".vtt"}
MACHINERY = {".html", ".htm", ".json", ".jsonl", ".csv", ".tsv", ".log", ".tmp"}
SKIP_DIRS = {".git", ".obsidian", "node_modules", "__pycache__", ".venv", "venv"}


def utcnow() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def embedded_state(path: Path) -> dict:
    if not path.is_file():
        return {}
    text = path.read_text(encoding="utf-8", errors="replace")
    match = re.search(rf'<script[^>]+id=["\']{DATA_ID}["\'][^>]*>(.*?)</script>', text, re.S | re.I)
    if not match:
        return {}
    try:
        return json.loads(html.unescape(match.group(1)).strip())
    except json.JSONDecodeError:
        return {}


def sample_text(path: Path, limit: int = 24000) -> str:
    if path.suffix.lower() not in {".md", ".txt", ".html", ".htm"}:
        return ""
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")[:limit]
    except OSError:
        return ""


def classify(path: Path, paper: Path) -> tuple[str, float, list[str]]:
    rel = path.relative_to(paper).as_posix()
    low = rel.lower()
    name = path.name.lower()
    suffix = path.suffix.lower()
    reasons: list[str] = []
    if suffix in MEDIA:
        return "media_publication", 0.99, [f"media extension {suffix}"]
    if suffix in MACHINERY:
        return "machinery", 0.99, [f"machine/non-Obsidian extension {suffix}"]
    if suffix != ".md":
        return "uncertain", 0.35, [f"unruled extension {suffix or '(none)'}"]
    in_data = low.startswith(".data/") or "/.data/" in low
    if in_data and any(token in low for token in ("api", "receipt", "run_")):
        return "api_call", 0.72, ["Markdown inside .data API/receipt structure"]
    if in_data and any(token in low for token in ("clean md", "youtube", "transcript", "subtitle")):
        return "transcript", 0.74, ["Markdown inside .data transcript/clean-Markdown structure"]
    if in_data:
        return "transcript", 0.56, ["Markdown inside channel-organized .data tree; content review required"]
    text = sample_text(path).lower()
    if path.parent == paper and (name.startswith("mim.") or "canonical paper id" in text):
        return "manuscript", 0.93, ["paper-root Markdown with MIM identity"]
    if any(token in low for token in ("api_calls", "api_runs", "api_deep", "api_c kg", "api_lean")) or re.search(r"api[-_][0-9a-f]{6,}", text):
        return "api_call", 0.88, ["API path or run identifier"]
    transcript_hits = sum(token in low or token in text for token in
                          ("transcript", "youtube.com/watch", "youtu.be/", "speaker:", "channel:", "subtitles", "[00:"))
    if transcript_hits >= 2:
        return "transcript", min(0.98, 0.68 + transcript_hits * 0.07), ["multiple transcript/video signals"]
    if any(token in low for token in ("quote", "excerpt")):
        return "quote", 0.72, ["quote/excerpt path signal"]
    if any(token in low for token in ("lean", "z3", "formal", "proof_receipt", "verification")):
        return "formal_verification", 0.82, ["formal verification path signal"]
    if any(token in low for token in ("objection", "referee", "adversarial", "review")):
        return "review_objection", 0.78, ["review/objection path signal"]
    if any(token in low for token in ("primary_source", "source_text", "original_source")):
        return "primary_source", 0.76, ["explicit primary-source path signal"]
    if any(token in low for token in ("research", "dossier", "bibliography", "prior_art", "scholar")):
        return "scholarship", 0.69, ["research/scholarship path signal"]
    if any(token in low for token in ("claim", "evidence", "prediction", "test")):
        return "claim_evidence", 0.67, ["claim/evidence path signal"]
    if any(token in low for token in ("draft", "outline", "section", "revision", "writing")):
        return "writing", 0.68, ["writing-stage path signal"]
    if any(token in low for token in ("history", "archive", "retired", "superseded")):
        return "history", 0.73, ["history/archive path signal"]
    return "uncertain", 0.40, reasons or ["no sufficiently strong channel signal"]


def iter_files(root: Path):
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        base = Path(current)
        for name in files:
            yield base / name


def paper_record(paper: Path, previous: dict) -> dict:
    counts: dict[str, int] = {}
    inbox: list[dict] = []
    uncertain: list[dict] = []
    inventory: list[dict] = []
    errors: list[str] = []
    for path in iter_files(paper):
        try:
            stat = path.stat()
            channel, confidence, reasons = classify(path, paper)
            counts[channel] = counts.get(channel, 0) + 1
            item = {"path": path.relative_to(paper).as_posix(), "bytes": stat.st_size,
                    "modified_ns": stat.st_mtime_ns, "sha256": sha256(path), "channel": channel,
                    "confidence": round(confidence, 3), "reasons": reasons}
            inventory.append(item)
            if "01_INBOX" in path.parts:
                inbox.append(item)
            if channel == "uncertain":
                uncertain.append(item)
        except OSError as exc:
            errors.append(f"{path}: {exc}")
    prior_paths = {x.get("path") for x in previous.get("inventory", [])}
    current_paths = {x["path"] for x in inventory}
    return {"folder": paper.name, "path": str(paper), "scanned_at": utcnow(),
            "counts": counts, "inbox": inbox, "uncertain": uncertain,
            "added_since_last_scan": sorted(current_paths - prior_paths),
            "missing_since_last_scan": sorted(prior_paths - current_paths),
            "copy_receipts": previous.get("copy_receipts", []),
            "deep_classifications": previous.get("deep_classifications", []),
            "canon_review": previous.get("canon_review", []),
            "errors": errors, "inventory": inventory}


def scan(root: Path, mim: Path, previous: dict) -> dict:
    previous_papers = {p.get("folder"): p for p in previous.get("papers", [])}
    papers = [p for p in sorted(mim.iterdir()) if p.is_dir() and PAPER_RE.match(p.name)]
    return {"schema": "paper-dossier-intelligence/v1", "authority": "embedded-html-yaml",
            "generated_at": utcnow(), "corpus_root": str(root), "paper_root": str(mim),
            "policy": {"filesystem_mutation": "forbidden", "routing": "proposal_only",
                       "canonization": "human_only", "identity": "path-plus-future-sha256"},
            "papers": [paper_record(p, previous_papers.get(p.name, {})) for p in papers]}


def render(state: dict) -> str:
    payload = json.dumps(state, ensure_ascii=False, indent=2).replace("</", "<\\/")
    rows = []
    for paper in state["papers"]:
        counts = " ".join(f"<span>{html.escape(k)}: {v}</span>" for k, v in sorted(paper["counts"].items()))
        rows.append(f'''<article data-search="{html.escape(paper['folder'].lower())}"><h2>{html.escape(paper['folder'])}</h2>
<p>{counts}</p><p class="flags">Inbox: {len(paper['inbox'])} · Uncertain: {len(paper['uncertain'])} · Added: {len(paper['added_since_last_scan'])} · Missing: {len(paper['missing_since_last_scan'])}</p>
<details><summary>Inbox and uncertain files</summary><pre>{html.escape(json.dumps((paper['inbox'] + paper['uncertain'])[:300], ensure_ascii=False, indent=2))}</pre></details></article>''')
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Paper Dossier Intelligence</title><style>:root{{color-scheme:dark;font:15px/1.5 system-ui;background:#10151d;color:#e8eef7}}body{{max-width:1500px;margin:auto;padding:28px}}header{{position:sticky;top:0;background:#10151df2;padding:12px 0;z-index:2}}input{{width:min(720px,95%);padding:11px;background:#1d2734;color:inherit;border:1px solid #52647b;border-radius:7px}}main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(360px,1fr));gap:14px}}article{{background:#1a2330;border:1px solid #35445a;border-radius:10px;padding:16px}}span{{display:inline-block;background:#27364a;padding:3px 7px;margin:2px;border-radius:12px}}.flags{{color:#ffc98a}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;max-height:420px;overflow:auto}}summary{{cursor:pointer}}</style>
<header><h1>Paper Dossier Intelligence</h1><p>Self-contained FIS-style readout · embedded YAML is authoritative · routing proposals only · canonization human-only.</p><input id="q" placeholder="Filter paper folders"></header><main>{''.join(rows)}</main>
<script type="application/yaml" id="{DATA_ID}">{payload}</script><script>q.oninput=()=>document.querySelectorAll('article').forEach(x=>x.hidden=!x.dataset.search.includes(q.value.toLowerCase()))</script></html>'''


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--mim", type=Path, default=DEFAULT_MIM)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--open", action="store_true")
    args = parser.parse_args()
    if not args.root.is_dir() or not args.mim.is_dir():
        parser.error("Configured root or MIM paper root does not exist")
    previous = embedded_state(args.output)
    state = scan(args.root.resolve(), args.mim.resolve(), previous)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(".tmp")
    temporary.write_text(render(state), encoding="utf-8")
    temporary.replace(args.output)
    print(f"HTML: {args.output}")
    print(f"Papers: {len(state['papers'])}; inbox files: {sum(len(p['inbox']) for p in state['papers'])}; uncertain: {sum(len(p['uncertain']) for p in state['papers'])}")
    if args.open:
        webbrowser.open(args.output.as_uri())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

