"""Inventory every compact-digest object and surface recent lineage candidates.

Read-only on the corpus. Dates inside documents and paths outrank filesystem
timestamps. A recent timestamp is a candidate signal, never a CURRENT ruling.
"""
from __future__ import annotations

import argparse
import csv
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import re


DATE_RE = re.compile(r"(?<!\d)(20\d{2})[-_/](0?[1-9]|1[0-2])[-_/](0?[1-9]|[12]\d|3[01])(?!\d)")
DEPENDENCY_PARTS = {".lake", "packages", "node_modules", ".git", "__pycache__", "venv", ".venv"}
PRIOR_WORDS = re.compile(r"(?i)(archive|backup|previous|prior|old|superseded|retired|dead.?fork|tx_versioned|source.?copies)")
CURRENT_WORDS = re.compile(r"(?i)(current|living.?consolidated|canonical|canon|final|master)")


def parsed_dates(values: list[str]) -> list[date]:
    found = []
    for value in values:
        for y, m, d in DATE_RE.findall(value):
            try:
                found.append(date(int(y), int(m), int(d)))
            except ValueError:
                pass
    return sorted(set(found))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("digest_jsonl", type=Path)
    parser.add_argument("source_root", type=Path)
    parser.add_argument("--twins", type=Path)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    cutoff60, cutoff90 = args.as_of - timedelta(days=60), args.as_of - timedelta(days=90)

    family_sizes: dict[str, int] = {}
    if args.twins and args.twins.exists():
        for line in args.twins.read_text(encoding="utf-8").splitlines():
            if not line:
                continue
            twin = json.loads(line)
            keeper = str(twin["same_as"])
            family_sizes[keeper] = family_sizes.get(keeper, 1) + 1

    rows = []
    with args.digest_jsonl.open(encoding="utf-8") as stream:
        for line in stream:
            if not line.strip():
                continue
            item = json.loads(line)
            relative = str(item["file"])
            source = args.source_root / relative
            parts_lower = {part.lower() for part in Path(relative).parts}
            dependency = bool(parts_lower & DEPENDENCY_PARTS)
            internal = parsed_dates(item.get("lineage", {}).get("internal_dates", []))
            path_dates = parsed_dates([relative])
            mtime = None
            try:
                mtime = datetime.fromtimestamp(source.stat().st_mtime, timezone.utc).date()
            except OSError:
                pass
            declared = max(internal, default=None)
            encoded = max(path_dates, default=None)
            best = declared or encoded or mtime
            origin = "internal" if declared else "path" if encoded else "filesystem_fallback" if mtime else "missing"
            band = "OLDER_OR_UNKNOWN"
            if best and best >= cutoff60:
                band = "LAST_60_DAYS"
            elif best and best >= cutoff90:
                band = "DAYS_61_TO_90"
            prior_signal = bool(PRIOR_WORDS.search(relative + " " + " ".join(item.get("lineage", {}).get("declarations", []))))
            current_signal = bool(CURRENT_WORDS.search(relative + " " + " ".join(item.get("lineage", {}).get("declarations", []))))
            if dependency:
                lane = "GENERATED_OR_DEPENDENCY"
            elif band == "OLDER_OR_UNKNOWN":
                lane = "OLDER_OR_UNDATED"
            elif prior_signal:
                lane = "RECENT_PRIOR_OR_ARCHIVE"
            elif current_signal:
                lane = "RECENT_CURRENT_CANDIDATE"
            else:
                lane = "RECENT_REVIEW"
            rows.append({
                "file": relative,
                "title": item.get("title", ""),
                "top_folder": Path(relative).parts[0] if Path(relative).parts else "",
                "best_date": best.isoformat() if best else "",
                "date_origin": origin,
                "internal_dates": ";".join(d.isoformat() for d in internal),
                "path_dates": ";".join(d.isoformat() for d in path_dates),
                "filesystem_date": mtime.isoformat() if mtime else "",
                "recency_band": band,
                "lane": lane,
                "prior_signal": prior_signal,
                "current_signal": current_signal,
                "family_size": family_sizes.get(relative, 1),
                "words": item.get("words", 0),
            })

    fields = list(rows[0]) if rows else []
    with (args.output / "ALL_OBJECTS.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader(); writer.writerows(rows)
    recent = [row for row in rows if row["recency_band"] != "OLDER_OR_UNKNOWN" and row["lane"] != "GENERATED_OR_DEPENDENCY"]
    with (args.output / "RECENT_90_DAY_CANDIDATES.jsonl").open("w", encoding="utf-8") as handle:
        for row in recent:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    lane_counts = {}
    for row in rows:
        lane_counts[row["lane"]] = lane_counts.get(row["lane"], 0) + 1
    top_counts = {}
    for row in recent:
        top_counts[row["top_folder"]] = top_counts.get(row["top_folder"], 0) + 1
    summary = {
        "schema": "master-equation-recent-lineage-inventory/1",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "as_of": args.as_of.isoformat(),
        "cutoff_60_days": cutoff60.isoformat(),
        "cutoff_90_days": cutoff90.isoformat(),
        "objects_processed": len(rows),
        "source_files_represented_including_twins": sum(row["family_size"] for row in rows),
        "recent_90_day_candidates": len(recent),
        "lane_counts": lane_counts,
        "recent_top_folders": dict(sorted(top_counts.items(), key=lambda pair: (-pair[1], pair[0]))),
        "source_mutations": False,
        "warning": "Recency is a candidate lineage signal, not a CURRENT or canon ruling.",
    }
    (args.output / "SUMMARY.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    report = ["# Master Equation recent-work capture", "", f"As of **{args.as_of}**",
              f"60-day cutoff: **{cutoff60}**", f"90-day cutoff: **{cutoff90}**", "",
              f"Processed **{len(rows):,}** unique objects representing **{summary['source_files_represented_including_twins']:,}** files.",
              f"Recent non-dependency candidates: **{len(recent):,}**.", "", "## Lanes", ""]
    report.extend(f"- {name}: **{count:,}**" for name, count in sorted(lane_counts.items()))
    report += ["", "## Largest recent top folders", ""]
    report.extend(f"- `{name}`: **{count:,}**" for name, count in list(summary["recent_top_folders"].items())[:40])
    report += ["", "Filesystem dates are fallback evidence only. No files were moved, renamed, deleted, or canonized."]
    (args.output / "REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
