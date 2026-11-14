"""Compare a curated Master Equation ZIP with the live tree and FIS lineage picks.

Read-only on ZIP and corpus. Writes only comparison receipts to --output.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from difflib import SequenceMatcher
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import zipfile


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def name_key(name: str) -> str:
    stem = Path(name).stem.lower()
    words = re.findall(r"[a-z0-9]+", stem)
    stop = {"the", "a", "an", "and", "of", "to", "copy", "final", "draft", "canonical", "master", "equation"}
    return " ".join(word for word in words if word not in stop)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip_path", type=Path)
    parser.add_argument("live_root", type=Path)
    parser.add_argument("current_candidates", type=Path)
    parser.add_argument("--all-placements", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)

    zip_rows, zip_hashes, zip_names = [], defaultdict(list), defaultdict(list)
    with zipfile.ZipFile(args.zip_path) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            data = archive.read(info)
            row = {"path": info.filename, "size": info.file_size, "sha256": digest_bytes(data)}
            zip_rows.append(row)
            zip_hashes[row["sha256"]].append(row["path"])
            zip_names[PurePosixPath(info.filename).name.casefold()].append(row["path"])

    live_rows, live_hashes, live_names = [], defaultdict(list), defaultdict(list)
    zip_sizes = {row["size"] for row in zip_rows}
    zip_suffixes = {PurePosixPath(row["path"]).suffix.lower() for row in zip_rows}
    skipped = []
    for path in args.live_root.rglob("*"):
        if not path.is_file() or path == args.zip_path:
            continue
        if path.suffix.lower() in {".zip", ".7z", ".rar"}:
            continue
        relative = str(path.relative_to(args.live_root))
        live_names[path.name.casefold()].append(relative)
        try:
            size = path.stat().st_size
        except OSError as exc:
            skipped.append({"path": str(path), "error": str(exc)})
            continue
        # Exact content requires equal byte length. This avoids hashing embedded
        # toolchains and media that cannot possibly match a curated ZIP member.
        if size not in zip_sizes or path.suffix.lower() not in zip_suffixes:
            continue
        try:
            sha = digest_file(path)
        except OSError as exc:
            skipped.append({"path": str(path), "error": str(exc)})
            continue
        row = {"path": relative, "size": size, "sha256": sha}
        live_rows.append(row)
        live_hashes[sha].append(relative)

    zip_exact_content = [row for row in zip_rows if row["sha256"] in live_hashes]
    zip_same_name = [row for row in zip_rows if PurePosixPath(row["path"]).name.casefold() in live_names]
    candidates = [json.loads(line) for line in args.current_candidates.read_text(encoding="utf-8").splitlines() if line]
    comparisons = []
    zip_keys = [(row, name_key(row["path"])) for row in zip_rows]
    for item in candidates:
        relative = str(item["file"])
        source = args.live_root / relative
        sha = digest_file(source) if source.exists() else ""
        exact = zip_hashes.get(sha, [])
        same_name = zip_names.get(source.name.casefold(), [])
        key = name_key(source.name)
        scored = sorted(((SequenceMatcher(None, key, zkey).ratio() if key and zkey else 0.0, row["path"])
                         for row, zkey in zip_keys), reverse=True)[:5]
        comparisons.append({
            "file": relative,
            "capture_gate": item.get("capture_gate", ""),
            "lineage_confidence": item.get("lineage_confidence", item.get("lineage_signal", {}).get("confidence", 0)),
            "exact_zip_paths": exact,
            "same_name_zip_paths": same_name,
            "best_title_matches": [{"score": round(score, 4), "path": path} for score, path in scored],
            "zip_relation": "EXACT_CONTENT" if exact else "SAME_NAME_CHANGED" if same_name else
                            "TITLE_RELATED" if scored and scored[0][0] >= 0.65 else "NO_CLEAR_MATCH",
        })

    relations = Counter(row["zip_relation"] for row in comparisons)
    placement_by_path = {}
    if args.all_placements and args.all_placements.exists():
        placement_by_path = {row["file"]: row for row in
                             (json.loads(line) for line in args.all_placements.read_text(encoding="utf-8").splitlines() if line)}
    preservation = []
    treatment_counts = Counter()
    for row in zip_rows:
        live_paths = live_hashes.get(row["sha256"], [])
        treatments = []
        for live_path in live_paths:
            placement = placement_by_path.get(live_path)
            if placement:
                destination = str(placement.get("lineage_signal", {}).get("destination", "MISSING"))
                treatments.append({"live_path": live_path, "lineage_destination": destination,
                                   "era": placement.get("lineage_signal", {}).get("era"),
                                   "agreement": placement.get("agreement")})
                treatment_counts[destination] += 1
        preservation.append({"zip_path": row["path"], "sha256": row["sha256"],
                             "live_exact_paths": live_paths, "recent_lineage_treatments": treatments})
    top_sections = Counter(PurePosixPath(row["path"]).parts[1] if len(PurePosixPath(row["path"]).parts) > 1 else "(root)"
                           for row in zip_rows)
    summary = {
        "schema": "master-equation-zip-comparison/1",
        "zip": str(args.zip_path.resolve()),
        "zip_sha256": digest_file(args.zip_path),
        "zip_files": len(zip_rows),
        "zip_top_sections": dict(top_sections.most_common()),
        "live_files_hashed": len(live_rows),
        "zip_files_found_by_exact_content_in_live_tree": len(zip_exact_content),
        "zip_files_found_by_same_name_in_live_tree": len(zip_same_name),
        "classifier_current_candidates": len(comparisons),
        "classifier_zip_relations": dict(relations),
        "zip_exact_live_paths_with_recent_lineage_treatment": sum(bool(row["recent_lineage_treatments"]) for row in preservation),
        "recent_lineage_treatment_counts": dict(treatment_counts),
        "read_errors": skipped,
        "source_mutations": False,
    }
    (args.output / "SUMMARY.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (args.output / "CANDIDATE_COMPARISON.json").write_text(json.dumps(comparisons, indent=2, ensure_ascii=False), encoding="utf-8")
    (args.output / "ZIP_INVENTORY.json").write_text(json.dumps(zip_rows, indent=2, ensure_ascii=False), encoding="utf-8")
    (args.output / "ZIP_LIVE_PRESERVATION.json").write_text(json.dumps(preservation, indent=2, ensure_ascii=False), encoding="utf-8")
    report = ["# Master Equation ZIP comparison", "", f"ZIP: `{args.zip_path.resolve()}`", "",
              f"ZIP files: **{len(zip_rows):,}**", f"Live files hashed: **{len(live_rows):,}**",
              f"ZIP files preserved byte-for-byte somewhere in live tree: **{len(zip_exact_content):,}**",
              f"ZIP files with the same filename somewhere in live tree: **{len(zip_same_name):,}**", "",
              "## Classifier current candidates versus ZIP", ""]
    report.extend(f"- {name}: **{count}**" for name, count in relations.most_common())
    report += ["", "## Candidate detail", ""]
    for row in comparisons:
        best = row["best_title_matches"][0] if row["best_title_matches"] else {"score": 0, "path": ""}
        report.append(f"- **{row['zip_relation']}** `{row['file']}` — best title {best['score']:.0%} `{best['path']}`")
    report += ["", "No ZIP or corpus files were extracted, moved, renamed, deleted, or edited."]
    (args.output / "REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
