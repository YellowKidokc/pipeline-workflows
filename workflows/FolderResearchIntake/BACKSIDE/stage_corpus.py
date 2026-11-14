#!/usr/bin/env python3
"""Create a non-destructive, provenance-preserving corpus staging snapshot."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_EXTENSIONS = {
    ".csv",
    ".doc",
    ".docx",
    ".epub",
    ".htm",
    ".html",
    ".json",
    ".jsonl",
    ".md",
    ".odt",
    ".pdf",
    ".ppt",
    ".pptx",
    ".rtf",
    ".tex",
    ".txt",
    ".xls",
    ".xlsx",
    ".xml",
    ".yaml",
    ".yml",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def safe_name(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._ -]+", "_", name).strip(" .")
    return cleaned[:160] or "unnamed"


def load_previous_paths(path: Path | None) -> set[str]:
    if path is None:
        return set()
    previous: set[str] = set()
    with path.open("r", encoding="utf-8") as source:
        for line in source:
            if not line.strip():
                continue
            row = json.loads(line)
            source_path = row.get("source_path")
            if source_path:
                previous.add(str(source_path).casefold())
    return previous


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Recursively inventory and stage research documents without changing originals. "
            "Only byte-identical files are deduplicated."
        )
    )
    parser.add_argument(
        "--source",
        action="append",
        required=True,
        type=Path,
        help="Source folder. Repeat --source to combine multiple roots.",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        default=Path(r"E:\faiththruphysics-vectors\staging"),
        help="Parent folder for timestamped staging runs.",
    )
    parser.add_argument(
        "--label",
        default="corpus",
        help="Short label used in the run folder name.",
    )
    parser.add_argument(
        "--extensions",
        help="Comma-separated extensions. Defaults to common research-document types.",
    )
    parser.add_argument(
        "--previous-manifest",
        type=Path,
        help="Earlier manifest.jsonl used to report source paths missing from this run.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Inventory and write receipts without copying document contents.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    extensions = DEFAULT_EXTENSIONS
    if args.extensions:
        extensions = {
            item if item.startswith(".") else f".{item}"
            for item in (part.strip().lower() for part in args.extensions.split(","))
            if item
        }

    roots = [path.resolve() for path in args.source]
    invalid_roots = [str(path) for path in roots if not path.is_dir()]
    if invalid_roots:
        print(f"Source folder not found: {invalid_roots}", file=sys.stderr)
        return 2

    started = utc_now()
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_name = f"{stamp}_{safe_name(args.label)}"
    run_dir = args.output_root.resolve() / run_name
    documents_dir = run_dir / "documents"
    run_dir.mkdir(parents=True, exist_ok=False)
    if not args.dry_run:
        documents_dir.mkdir(parents=True)

    records: list[dict[str, object]] = []
    errors: list[dict[str, str]] = []
    empty_folders: list[str] = []
    hash_to_canonical: dict[str, dict[str, object]] = {}
    hashes_to_sources: dict[str, list[str]] = defaultdict(list)
    basenames_to_hashes: dict[str, set[str]] = defaultdict(set)
    seen_paths: set[str] = set()

    for root_index, root in enumerate(roots, start=1):
        for current, dirnames, filenames in os.walk(root):
            dirnames.sort(key=str.casefold)
            filenames.sort(key=str.casefold)
            current_path = Path(current)
            if not dirnames and not filenames:
                empty_folders.append(str(current_path))
            for filename in filenames:
                source_path = current_path / filename
                if source_path.suffix.lower() not in extensions:
                    continue
                relative_path = source_path.relative_to(root)
                record: dict[str, object] = {
                    "source_root": str(root),
                    "source_path": str(source_path),
                    "relative_path": str(relative_path),
                    "filename": filename,
                    "extension": source_path.suffix.lower(),
                }
                seen_paths.add(str(source_path).casefold())
                try:
                    if source_path.is_symlink():
                        raise OSError("symbolic link skipped")
                    stat = source_path.stat()
                    digest = sha256_file(source_path)
                    record.update(
                        {
                            "size_bytes": stat.st_size,
                            "modified_utc": datetime.fromtimestamp(
                                stat.st_mtime, timezone.utc
                            ).isoformat(),
                            "sha256": digest,
                        }
                    )
                    hashes_to_sources[digest].append(str(source_path))
                    basenames_to_hashes[filename.casefold()].add(digest)
                    canonical = hash_to_canonical.get(digest)
                    if canonical is None:
                        staged_name = (
                            f"r{root_index}_{digest[:16]}__{safe_name(source_path.stem)}"
                            f"{source_path.suffix.lower()}"
                        )
                        staged_path = documents_dir / staged_name
                        if not args.dry_run:
                            shutil.copy2(source_path, staged_path)
                        record.update(
                            {
                                "status": "canonical",
                                "staged_path": str(staged_path),
                                "canonical_source_path": str(source_path),
                            }
                        )
                        hash_to_canonical[digest] = record
                    else:
                        record.update(
                            {
                                "status": "duplicate_exact",
                                "staged_path": canonical["staged_path"],
                                "canonical_source_path": canonical["source_path"],
                            }
                        )
                except (OSError, PermissionError) as exc:
                    record.update({"status": "error", "error": f"{type(exc).__name__}: {exc}"})
                    errors.append(
                        {"source_path": str(source_path), "error": str(record["error"])}
                    )
                records.append(record)

    collision_names = {
        name: sorted(hashes)
        for name, hashes in basenames_to_hashes.items()
        if len(hashes) > 1
    }
    for record in records:
        record["same_name_different_content"] = (
            len(basenames_to_hashes.get(str(record["filename"]).casefold(), set())) > 1
        )

    previous_paths = load_previous_paths(args.previous_manifest)
    missing_since_previous = sorted(previous_paths - seen_paths)
    exact_duplicate_groups = [
        {"sha256": digest, "source_paths": paths}
        for digest, paths in sorted(hashes_to_sources.items())
        if len(paths) > 1
    ]
    zero_byte_files = [
        str(record["source_path"])
        for record in records
        if record.get("status") != "error" and record.get("size_bytes") == 0
    ]

    manifest_path = run_dir / "manifest.jsonl"
    with manifest_path.open("w", encoding="utf-8", newline="\n") as target:
        for record in records:
            target.write(json.dumps(record, ensure_ascii=False) + "\n")

    csv_fields = [
        "status",
        "source_root",
        "source_path",
        "relative_path",
        "filename",
        "extension",
        "size_bytes",
        "modified_utc",
        "sha256",
        "staged_path",
        "canonical_source_path",
        "same_name_different_content",
        "error",
    ]
    with (run_dir / "manifest.csv").open("w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=csv_fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(records)

    write_json(run_dir / "exact_duplicate_groups.json", exact_duplicate_groups)
    write_json(run_dir / "same_name_different_content.json", collision_names)
    write_json(run_dir / "errors.json", errors)
    write_json(run_dir / "empty_folders.json", sorted(empty_folders))
    write_json(run_dir / "zero_byte_files.json", sorted(zero_byte_files))
    write_json(run_dir / "missing_since_previous.json", missing_since_previous)
    summary = {
        "schema_version": "faiththruphysics-corpus-stage/1.0",
        "started_at": started,
        "completed_at": utc_now(),
        "source_roots": [str(path) for path in roots],
        "run_directory": str(run_dir),
        "dry_run": args.dry_run,
        "extensions": sorted(extensions),
        "source_records": len(records),
        "unique_content_files": len(hash_to_canonical),
        "exact_duplicate_occurrences": sum(
            max(0, len(paths) - 1) for paths in hashes_to_sources.values()
        ),
        "same_name_different_content_names": len(collision_names),
        "errors": len(errors),
        "empty_folders": len(empty_folders),
        "zero_byte_files": len(zero_byte_files),
        "missing_since_previous": len(missing_since_previous),
        "manifest": str(manifest_path),
    }
    write_json(run_dir / "summary.json", summary)
    print(json.dumps(summary, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())

