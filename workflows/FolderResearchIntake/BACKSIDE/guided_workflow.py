#!/usr/bin/env python3
"""Guided folder-to-research-collection workflow for David."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
WORKFLOW = HERE.parent
OUTBOX = WORKFLOW / "OUTBOX"
DEFAULT_STAGE_ROOT = Path(r"E:\faiththruphysics-vectors\staging")


def ask(prompt: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{prompt}{suffix}: ").strip().strip('"')
    return value or default


def yes(prompt: str, default: bool = False) -> bool:
    marker = "Y/n" if default else "y/N"
    value = input(f"{prompt} [{marker}]: ").strip().lower()
    if not value:
        return default
    return value in {"y", "yes"}


def run_capture(command: list[str]) -> tuple[int, str]:
    process = subprocess.run(command, text=True, capture_output=True, encoding="utf-8", errors="replace")
    if process.stderr:
        print(process.stderr, file=sys.stderr)
    print(process.stdout)
    return process.returncode, process.stdout


def remove_empty_folders(root: Path, receipt_path: Path) -> None:
    candidates = sorted(
        (path for path in root.rglob("*") if path.is_dir()),
        key=lambda path: len(path.parts),
        reverse=True,
    )
    removed: list[str] = []
    retained: list[str] = []
    errors: list[dict[str, str]] = []
    for path in candidates:
        try:
            if any(path.iterdir()):
                retained.append(str(path))
                continue
            path.rmdir()
            removed.append(str(path))
        except OSError as exc:
            errors.append({"path": str(path), "error": f"{type(exc).__name__}: {exc}"})
    receipt = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source_root": str(root),
        "removed_empty_folders": removed,
        "retained_nonempty_folders": retained,
        "errors": errors,
        "recovery": "Folder removal is not independently recoverable; only folders verified empty at deletion time were removed.",
    }
    receipt_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(f"Removed {len(removed)} empty folders. Receipt: {receipt_path}")


def main() -> int:
    print("\nFOLDER RESEARCH INTAKE")
    print("Original files are never moved, renamed, overwritten, or deleted.\n")
    source = Path(ask("Folder to research")).resolve()
    if not source.is_dir():
        print(f"Folder not found: {source}")
        return 2
    label = ask("Name for this research job", source.name)
    previous = ask("Previous manifest.jsonl for missing-file comparison (optional)")

    print("\nPlanned actions:")
    print("  1. Recursively inventory research documents")
    print("  2. Hash every document and collapse only byte-identical copies")
    print("  3. Preserve same-name files when their contents differ")
    print("  4. Report empty folders, zero-byte files, errors, and missing prior files")
    print("  5. Create a timestamped upload-ready snapshot on E:")
    print("  6. Optionally upload/index the snapshot in Local Deep Research")
    print("  7. Optionally ask Local Deep Research to generate a report using its configured model")
    if not yes("Continue", default=True):
        return 0

    command = [
        sys.executable,
        str(HERE / "stage_corpus.py"),
        "--source",
        str(source),
        "--output-root",
        str(DEFAULT_STAGE_ROOT),
        "--label",
        label,
    ]
    if previous:
        command.extend(["--previous-manifest", previous])
    code, output = run_capture(command)
    try:
        summary = json.loads(output)
    except json.JSONDecodeError:
        print("Could not read staging summary. Review the console output.")
        return code or 1
    run_dir = Path(summary["run_directory"])

    empty_count = int(summary.get("empty_folders", 0))
    zero_count = int(summary.get("zero_byte_files", 0))
    print(f"\nReview: {empty_count} empty folders; {zero_count} zero-byte files.")
    print("Zero-byte files are report-only and will not be deleted automatically.")
    if empty_count:
        print(f"Empty-folder list: {run_dir / 'empty_folders.json'}")
        confirmation = input("Type REMOVE EMPTY FOLDERS to delete only folders still empty, or press Enter to keep them: ").strip()
        if confirmation == "REMOVE EMPTY FOLDERS":
            remove_empty_folders(source, run_dir / "empty_folder_removal_receipt.json")

    collection = ""
    username = ""
    if yes("Upload this complete snapshot to Local Deep Research and start indexing", default=True):
        collection = ask("Collection name", label)
        username = ask("Local Deep Research username")
        upload = [
            sys.executable,
            str(HERE / "upload_staged_to_ldr.py"),
            "--run-dir",
            str(run_dir),
            "--collection",
            collection,
            "--username",
            username,
            "--start-index",
        ]
        upload_code = subprocess.call(upload)
        if upload_code:
            print("Upload/indexing did not finish cleanly. Report generation was not started.")
            return upload_code

    if collection and yes("Run a detailed Local Deep Research report after indexing"):
        print("Wait for indexing to complete in Local Deep Research before continuing.")
        input("Press Enter when the collection shows indexing completed...")
        query = ask("Research question or report instruction")
        if not query:
            print("No research question supplied.")
            return 2
        report_command = [
            sys.executable,
            str(HERE / "run_report.py"),
            "--collection",
            collection,
            "--username",
            username,
            "--query",
            query,
            "--outbox",
            str(OUTBOX),
            "--label",
            label,
        ]
        return subprocess.call(report_command)

    print(f"\nStaging complete: {run_dir}")
    print(f"Workflow OUTBOX: {OUTBOX}")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
