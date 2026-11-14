"""Compact a folder into one-paragraph DIGESTS, deduped, so classification can send ~30 files per call.

Local and free: no model call. Read-only on the folder; writes digests to OUTBOX/_digests/<folder>/.

  1. DEDUPE  — twins are grouped and only one representative is kept:
               same body text after stripping frontmatter and HTML (md + its html render, version copies),
               and sync-conflict copies of a file that also exists.
  2. DIGEST  — per kept file: title, frontmatter type/status/tags, heading outline, first paragraph,
               word count, and simple signals (equations, tables, links, code, kill conditions).
  3. BATCH   — digests packed into pages of ~30 for one model call each.

    python compact_digest.py <folder>              report sizes and savings
    python compact_digest.py <folder> --write      also write digests.jsonl + batches
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

FRONT = Path(__file__).resolve().parents[1]
PROSE = {".md", ".txt", ".html", ".htm", ".lean", ".tex"}
SKIP_DIRS = {".git", ".obsidian", ".trash", "__pycache__", "node_modules"}
BATCH = 30
FIRST_PARA = 400


def body_text(path: Path) -> str:
    t = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() in (".html", ".htm"):
        t = re.sub(r"(?s)<(script|style|nav|header|footer)\b.*?</\1>", " ", t)
        t = re.sub(r"<[^>]+>", " ", t)
        t = re.sub(r"&[a-z#0-9]+;", " ", t)
    return t


def strip_front(t: str) -> tuple[str, str]:
    m = re.match(r"(?s)^﻿?---\n(.*?)\n---\n", t)
    return (m.group(1), t[m.end():]) if m else ("", t)


def fingerprint(t: str) -> str:
    words = re.findall(r"[a-z0-9]+", strip_front(t)[1].lower())
    return hashlib.md5(" ".join(words).encode()).hexdigest() if len(words) > 20 else ""


def name_key(path: Path) -> str:
    """Group render/conflict twins while preserving meaningful series numbers."""
    stem = re.sub(r"\.sync-conflict-[^.]+", "", path.stem)
    stem = re.sub(r"\s*-\s*styled$", "", stem, flags=re.I)
    key = re.sub(r"[^a-z0-9]+", "", stem.lower())
    if re.fullmatch(r"\d*(readme|index|masterindex|untitled|notes|todo|summary|overview|startHere)?\d*",
                    key, re.I) or len(key) < 6:
        key = f"{path.parent}|{key}"
    return key


def digest(path: Path, root: Path) -> dict:
    raw = body_text(path)
    front, body = strip_front(raw)
    fm = {}
    for key in ("title", "type", "status", "tags", "category", "standing"):
        m = re.search(rf"^{key}:\s*(.+)$", front, re.M)
        if m:
            fm[key] = m.group(1).strip().strip("'\"")[:120]
    heads = [h.strip("# ").strip() for h in re.findall(r"(?m)^#{1,3}\s+.+$", body)][:12]
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if len(p.strip()) > 60 and not p.strip().startswith("#")]
    first = re.sub(r"\s+", " ", paras[0])[:FIRST_PARA] if paras else ""
    # a document's real function often shows up later than its opening: sample the middle and the close too
    middle = re.sub(r"\s+", " ", paras[len(paras) // 2])[:300] if len(paras) > 2 else ""
    closing = re.sub(r"\s+", " ", paras[-1])[:300] if len(paras) > 1 else ""
    words = len(re.findall(r"\w+", body))
    signals = [name for name, pat in (("equations", r"\$\$|\\\(|\\frac|="), ("tables", r"(?m)^\|.*\|"),
                                      ("wikilinks", r"\[\[[^\]]+\]\]"), ("code", r"```"),
                                      ("kill_conditions", r"(?i)kill condition|falsif"),
                                      ("scripture", r"\b(?:Gen|Exod|Deut|Ps|Isa|Matt|John|Rom|Heb|Rev)\.? \d+:\d+"))
               if re.search(pat, body)]
    lineage_lines = []
    lineage_pattern = re.compile(
        r"(?i)\b(supersed(?:e|es|ed|ing)|canonical|current version|living consolidated|"
        r"deprecated|retired|prior version|previous version|version\s+(?:v?\d+(?:\.\d+)*|one|two|three))\b"
    )
    for line in raw.splitlines():
        clean = re.sub(r"\s+", " ", line).strip()
        if clean and lineage_pattern.search(clean):
            lineage_lines.append(clean[:300])
        if len(lineage_lines) >= 12:
            break
    date_tokens = sorted(set(re.findall(r"\b(?:20\d{2})[-_/](?:0?[1-9]|1[0-2])[-_/](?:0?[1-9]|[12]\d|3[01])\b", raw)))[:12]
    version_tokens = sorted(set(re.findall(r"(?i)\b(?:v(?:ersion)?\s*)?\d+(?:\.\d+){0,3}\b", str(path))))[:12]
    return {"file": str(path.relative_to(root)), "title": fm.get("title") or (heads[0] if heads else path.stem),
            "frontmatter": fm, "headings": heads, "first_paragraph": first, "middle_segment": middle,
            "closing_segment": closing, "words": words, "signals": signals,
            "lineage": {"declarations": lineage_lines, "internal_dates": date_tokens,
                        "path_version_tokens": version_tokens}}


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    root = Path(sys.argv[1])
    files = [f for f in sorted(root.rglob("*")) if f.is_file() and f.suffix.lower() in PROSE
             and not (set(f.parts) & SKIP_DIRS)]
    groups: dict[str, list[Path]] = defaultdict(list)
    singles = []
    for f in files:
        fp = fingerprint(body_text(f))
        (groups[fp].append(f) if fp else singles.append(f))
    # name twins: Paper.md / Paper.html / "Paper - Styled.md" / sync-conflict / TX_VERSIONED copy.
    # Numeric suffixes are preserved: Paper 1 and Paper 2 may be a real ordered series.
    # For CLASSIFICATION they share one label, so one representative is sent and the rest inherit it.
    rank = lambda p: (p.suffix.lower() != ".md", "sync-conflict" in p.name, "TX_VERSIONED" in p.parts, len(str(p)))
    by_key: dict[str, list[Path]] = defaultdict(list)
    for members in groups.values():                     # identical bodies first
        members.sort(key=rank)
        by_key["body:" + str(members[0])].extend(members)
    for f in singles:
        by_key["body:" + str(f)].append(f)
    merged: dict[str, list[Path]] = defaultdict(list)
    for members in by_key.values():
        merged[name_key(sorted(members, key=rank)[0]) or str(members[0])].extend(members)
    keep, dropped = [], []
    for members in merged.values():
        members.sort(key=rank)
        keep.append(members[0])
        dropped += [(m, members[0]) for m in members[1:]]
    digests = [digest(f, root) for f in sorted(keep)]
    full_chars = sum(min(len(body_text(f)), 14000) for f in files)
    dig_chars = sum(len(json.dumps(d, ensure_ascii=False)) for d in digests)
    batches = [digests[i:i + BATCH] for i in range(0, len(digests), BATCH)]
    tax_tokens = 3500
    old_tokens = full_chars // 3 + len(files) * 4500
    new_tokens = dig_chars // 3 + len(batches) * (tax_tokens + 500)
    print(f"{root.name}: {len(files)} prose files")
    print(f"  dedupe: {len(dropped)} twins/conflict copies dropped -> {len(keep)} unique files")
    print(f"  digest: {full_chars:,} chars of excerpts -> {dig_chars:,} chars of digests "
          f"(avg {dig_chars // max(1, len(digests))} per file)")
    print(f"  calls:  {len(files)} one-per-file -> {len(batches)} pages of {BATCH}")
    print(f"  prompt tokens: ~{old_tokens:,} -> ~{new_tokens:,}  ({old_tokens / max(1, new_tokens):.0f}x cheaper)")
    if "--write" in sys.argv:
        out = FRONT / "OUTBOX" / "_digests" / root.name
        out.mkdir(parents=True, exist_ok=True)
        (out / "digests.jsonl").write_text("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in digests),
                                           encoding="utf-8")
        (out / "twins.jsonl").write_text("".join(json.dumps({"dropped": str(a.relative_to(root)),
                                                             "same_as": str(b.relative_to(root))},
                                                            ensure_ascii=False) + "\n" for a, b in dropped), encoding="utf-8")
        for i, page in enumerate(batches, 1):
            (out / f"page_{i:03d}.json").write_text(json.dumps(page, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"  wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
