"""Profile a big folder at FOLDER level so an organization proposal fits in one model call.

Local and free. Read-only. For each top-level subfolder: file count, size, type mix, subfolder names,
and sample titles (first heading of a few notes, reading only their first 4 KB). Loose files get name + title.

    python folder_profile.py <folder>        writes OUTBOX/_profiles/<folder>.json and prints a summary
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

FRONT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".obsidian", ".trash", "__pycache__", "node_modules"}
SAMPLES = 6


def title_of(path: Path) -> str:
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            head = fh.read(4096)
    except OSError:
        return ""
    m = re.search(r'(?m)^title:\s*"?([^"\n]+)', head) or re.search(r"(?m)^#{1,2}\s+(.+)$", head)
    return re.sub(r"\s+", " ", m.group(1)).strip()[:100] if m else ""


def profile_dir(d: Path) -> dict:
    files, size, exts, subdirs, samples = 0, 0, Counter(), Counter(), []
    for root, dirs, names in os.walk(d):
        dirs[:] = [x for x in dirs if x not in SKIP]
        rel = Path(root).relative_to(d)
        if rel.parts:
            subdirs[rel.parts[0]] += len(names)
        for n in names:
            p = Path(root) / n
            files += 1
            try:
                size += p.stat().st_size
            except OSError:
                pass
            ext = p.suffix.lower() or "(none)"
            exts[ext] += 1
            if ext == ".md" and len(samples) < SAMPLES and len(rel.parts) <= 2:
                t = title_of(p)
                if t and t not in samples:
                    samples.append(t)
    return {"folder": d.name, "files": files, "mb": round(size / 1e6, 1),
            "types": dict(exts.most_common(5)), "subfolders": len(subdirs),
            "largest_subfolders": [f"{k} ({v})" for k, v in subdirs.most_common(8)], "sample_titles": samples}


def main() -> int:
    root = Path(sys.argv[1])
    dirs = sorted(p for p in root.iterdir() if p.is_dir() and p.name not in SKIP)
    loose = sorted(p for p in root.iterdir() if p.is_file())
    profiles = []
    for i, d in enumerate(dirs, 1):
        profiles.append(profile_dir(d))
        print(f"  [{i}/{len(dirs)}] {d.name}: {profiles[-1]['files']} files", flush=True)
    loose_rows = [{"file": p.name, "kb": round(p.stat().st_size / 1e3, 1),
                   "title": title_of(p) if p.suffix.lower() == ".md" else ""} for p in loose]
    out = FRONT / "OUTBOX" / "_profiles"
    out.mkdir(parents=True, exist_ok=True)
    data = {"root": str(root), "folders": profiles, "loose_files": loose_rows,
            "totals": {"folders": len(dirs), "loose": len(loose), "files": sum(p["files"] for p in profiles) + len(loose)}}
    path = out / f"{root.name}.json"
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{root.name}: {data['totals']} -> {path} ({path.stat().st_size // 1000} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
