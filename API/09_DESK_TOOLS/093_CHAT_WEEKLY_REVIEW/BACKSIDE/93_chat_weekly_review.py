"""093_CHAT_WEEKLY_REVIEW - preserve important chat moments and review them weekly.

Preparation is local and read-only. An AI call occurs only with --analyze and is
routed through Forge. Source chats are never edited or moved.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
FRONT = HERE.parent
FORGE_URL = os.environ.get("FORGE_URL", "http://127.0.0.1:8790").rstrip("/")
START = "==================== NOTE THIS ===================="
END = "================== END NOTE THIS =================="
TEXT_EXTENSIONS = {".md", ".txt", ".json", ".jsonl", ".log"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def extract_marked(text: str) -> list[str]:
    """Extract marked blocks; without END, capture the next non-empty paragraph."""
    lines = text.splitlines()
    found: list[str] = []
    index = 0
    while index < len(lines):
        if lines[index].strip() != START:
            index += 1
            continue
        index += 1
        while index < len(lines) and not lines[index].strip():
            index += 1
        block: list[str] = []
        explicit_end = False
        while index < len(lines):
            line = lines[index]
            if line.strip() == END:
                explicit_end = True
                index += 1
                break
            if line.strip() == START:
                break
            if not line.strip() and block:
                # A blank ends the natural one-paragraph form. An explicit block
                # can contain blanks because END will be discovered below.
                if END not in "\n".join(lines[index + 1 :]):
                    break
            block.append(line)
            index += 1
            if block and index < len(lines) and not lines[index].strip():
                next_end = next((i for i in range(index + 1, len(lines)) if lines[i].strip() == END), None)
                next_start = next((i for i in range(index + 1, len(lines)) if lines[i].strip() == START), None)
                if next_end is None or (next_start is not None and next_start < next_end):
                    break
        value = "\n".join(block).strip()
        if value:
            found.append(value)
        if not explicit_end:
            index += 1
    return found


def collect(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_file() and path.suffix.lower() in TEXT_EXTENSIONS:
            files.append(path.resolve())
        elif path.is_dir():
            files.extend(
                item.resolve()
                for item in path.rglob("*")
                if item.is_file() and item.suffix.lower() in TEXT_EXTENSIONS
                and "OUTBOX" not in {part.upper() for part in item.parts}
            )
    return sorted(set(files), key=lambda p: str(p).lower())


def prepare(files: list[Path], week: str) -> tuple[str, dict]:
    records = []
    marked_count = 0
    sections = [f"# Weekly AI Chat Review Packet - {week}", ""]
    for number, path in enumerate(files, 1):
        text = path.read_text(encoding="utf-8", errors="replace")
        marked = extract_marked(text)
        marked_count += len(marked)
        record = {
            "source_number": number,
            "path": str(path),
            "sha256": sha256(path),
            "bytes": path.stat().st_size,
            "modified_utc": datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat(),
            "marked_count": len(marked),
        }
        records.append(record)
        sections.extend([
            f"## Source {number}: {path.name}",
            f"Path: `{path}`  ",
            f"SHA-256: `{record['sha256']}`  ",
            f"Marked passages: {len(marked)}",
            "",
        ])
        for item_number, passage in enumerate(marked, 1):
            sections.extend([f"### MUST-NOT-FORGET {number}.{item_number}", "", passage, ""])
        sections.extend(["### Full chat", "", text, ""])
    manifest = {
        "station": "093_CHAT_WEEKLY_REVIEW",
        "week": week,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_count": len(records),
        "marked_passage_count": marked_count,
        "marker": START,
        "sources": records,
    }
    return "\n".join(sections).rstrip() + "\n", manifest


def forge_review(packet: str, model: str) -> tuple[str, dict]:
    prompt = (HERE / "PROMPT.md").read_text(encoding="utf-8")
    config = HERE.parents[2] / "_system" / "config"
    posture = "\n\n".join(
        path.read_text(encoding="utf-8-sig").strip()
        for path in (config / "THEOPHYSICS_WORK_COVENANT.md", config / "AI_WORKING_POSTURE.md")
        if path.is_file()
    )
    body = json.dumps({
        "model": model,
        "messages": [
            *([{"role": "system", "content": posture}] if posture else []),
            {"role": "system", "content": prompt},
            {"role": "user", "content": packet},
        ],
        "stream": False,
    }).encode("utf-8")
    request = urllib.request.Request(
        f"{FORGE_URL}/v1/chat/completions",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=600) as response:
            result = json.loads(response.read())
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"Forge HTTP {exc.code}: {exc.read()[:500].decode(errors='replace')}") from None
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Forge unreachable: {exc.reason}") from None
    choices = result.get("choices") or []
    if not choices:
        raise RuntimeError("Forge returned no choices")
    return choices[0]["message"]["content"], result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="chat files or folders; default: INBOX")
    parser.add_argument("--analyze", action="store_true", help="send prepared packet to DeepSeek through Forge")
    parser.add_argument("--model", default=os.environ.get("FORGE_DEEPSEEK_MODEL", "deepseek"))
    parser.add_argument("--week", help="packet label; default is current ISO week")
    parser.add_argument("--outbox")
    args = parser.parse_args()

    week = args.week or datetime.now().strftime("%G-W%V")
    roots = [Path(value) for value in args.paths] if args.paths else [FRONT / "INBOX"]
    files = collect(roots)
    if not files:
        print("No chat files found. Drop .md/.txt/.json/.jsonl files into INBOX or pass paths.")
        return 0

    outbox = Path(args.outbox) if args.outbox else FRONT / "OUTBOX"
    outbox.mkdir(parents=True, exist_ok=True)
    packet, manifest = prepare(files, week)
    packet_path = outbox / f"{week}_CHAT_REVIEW_PACKET.md"
    manifest_path = outbox / f"{week}_CHAT_REVIEW_MANIFEST.json"
    packet_path.write_text(packet, encoding="utf-8")
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Prepared {len(files)} chats with {manifest['marked_passage_count']} marked passages")
    print(f"Packet: {packet_path}")

    if not args.analyze:
        print("Preview only. Re-run with --analyze to call DeepSeek through Forge.")
        return 0
    try:
        review, response = forge_review(packet, args.model)
    except RuntimeError as exc:
        error_path = outbox / f"{week}_CHAT_REVIEW_ERROR.txt"
        error_path.write_text(str(exc), encoding="utf-8")
        print(f"FAILED: {exc}")
        return 1
    review_path = outbox / f"{week}_DEEPSEEK_CHAT_REVIEW.md"
    review_path.write_text(review, encoding="utf-8")
    receipt = {
        "station": "093_CHAT_WEEKLY_REVIEW",
        "week": week,
        "forge_url": FORGE_URL,
        "requested_model": args.model,
        "returned_model": response.get("model"),
        "usage": response.get("usage"),
        "source_manifest": manifest_path.name,
        "created_utc": datetime.now(timezone.utc).isoformat(),
    }
    (outbox / f"{week}_DEEPSEEK_RECEIPT.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(f"Review: {review_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
