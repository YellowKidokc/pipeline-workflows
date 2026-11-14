"""Checkpointed DeepSeek lineage review for the complete recent candidate set.

Proposal-only. Each successful page is written immediately, so the run can be
resumed after interruption. This never changes source corpus files.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SYSTEM_DIR = next(p for p in HERE.parents if (p / "_system").is_dir()) / "_system"
sys.path.insert(0, str(SYSTEM_DIR))
from engine import llm  # noqa: E402
from master_equation_lineage_sample import SYSTEM  # noqa: E402

BATCH = 30


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate_jsonl", type=Path)
    parser.add_argument("digest_jsonl", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    candidates = {json.loads(line)["file"]: json.loads(line)
                  for line in args.candidate_jsonl.read_text(encoding="utf-8").splitlines() if line}
    digests = {}
    with args.digest_jsonl.open(encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                row = json.loads(line)
                if row["file"] in candidates:
                    row["recency_receipt"] = candidates[row["file"]]
                    digests[row["file"]] = row
    ordered = [digests[name] for name in sorted(candidates) if name in digests]
    missing = sorted(set(candidates) - set(digests))
    pages = [ordered[i:i + BATCH] for i in range(0, len(ordered), BATCH)]
    failures = []
    for index, page in enumerate(pages, 1):
        checkpoint = args.output / f"page_{index:03d}.json"
        if checkpoint.exists():
            print(f"page={index}/{len(pages)} cached", flush=True)
            continue
        answer, result = llm.call_json(
            [{"role": "system", "content": SYSTEM + "\nRecency receipts are supplied. A recent date alone never establishes CURRENT. Treat filesystem_fallback as weak evidence and generated copies as non-authoritative."},
             {"role": "user", "content": json.dumps(page, ensure_ascii=False)}],
            temperature=0.0, max_tokens=8000,
            task=f"104:recent-lineage:{index}", station="104_CANON_CLASSIFY")
        expected = {row["file"] for row in page}
        placements = answer.get("placements", []) if isinstance(answer, dict) else []
        returned = [str(row.get("file", "")) for row in placements]
        errors = []
        if set(returned) != expected:
            errors.append({"missing": sorted(expected - set(returned)),
                           "unexpected": sorted(set(returned) - expected)})
        payload = {"schema": "recent-lineage-page/1", "page": index, "pages": len(pages),
                   "created_at": datetime.now(timezone.utc).isoformat(), "proposal_only": True,
                   "receipt": llm.receipt(result, files=len(page)), "validation_errors": errors,
                   "answer": answer}
        checkpoint.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        if not result.ok or errors:
            failures.append(index)
        print(f"page={index}/{len(pages)} ok={result.ok} placements={len(placements)} errors={len(errors)}", flush=True)

    all_rows = []
    invalid_pages = []
    for index in range(1, len(pages) + 1):
        checkpoint = args.output / f"page_{index:03d}.json"
        if not checkpoint.exists():
            invalid_pages.append(index); continue
        payload = json.loads(checkpoint.read_text(encoding="utf-8"))
        if payload.get("validation_errors"):
            invalid_pages.append(index); continue
        all_rows.extend(payload.get("answer", {}).get("placements", []))
    summary = {"schema": "recent-lineage-deepseek-run/1", "created_at": datetime.now(timezone.utc).isoformat(),
               "proposal_only": True, "candidates": len(candidates), "digests": len(ordered),
               "pages": len(pages), "completed_valid_placements": len(all_rows),
               "missing_digests": missing, "invalid_or_missing_pages": invalid_pages,
               "source_mutations": False}
    agreement_counts = Counter(str(row.get("agreement", "MISSING")) for row in all_rows)
    destination_counts = Counter(str(row.get("lineage_signal", {}).get("destination", "MISSING")) for row in all_rows)
    era_counts = Counter(str(row.get("lineage_signal", {}).get("era", "MISSING")) for row in all_rows)
    current = [row for row in all_rows if row.get("lineage_signal", {}).get("destination") == "CURRENT_MASTER_EQUATION"]
    prior_path = re.compile(r"(?i)archive|backup|previous|prior|old|superseded|retired|source.?copies")
    for row in current:
        confidence = float(row.get("lineage_signal", {}).get("confidence", 0) or 0)
        row["capture_gate"] = "HOLD" if (row.get("agreement") != "AGREE" or prior_path.search(str(row.get("file", "")))) else "REVIEW_CURRENT"
        row["capture_reason"] = ("conflict/weak agreement or prior/archive path" if row["capture_gate"] == "HOLD"
                                 else "DeepSeek content and lineage signals agree; human review still required")
        row["lineage_confidence"] = confidence
    summary.update({"agreement_counts": dict(agreement_counts), "lineage_destination_counts": dict(destination_counts),
                    "era_counts": dict(era_counts), "current_candidates": len(current),
                    "current_review": sum(row["capture_gate"] == "REVIEW_CURRENT" for row in current),
                    "current_held": sum(row["capture_gate"] == "HOLD" for row in current)})
    (args.output / "placements.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in all_rows), encoding="utf-8")
    (args.output / "CURRENT_CANDIDATES.jsonl").write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in current), encoding="utf-8")
    (args.output / "SUMMARY.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    report = ["# Recent Master Equation lineage review", "", f"Reviewed **{len(all_rows):,}** recent candidates in **{len(pages)}** checkpointed calls.",
              f"Current candidates: **{len(current)}**; ready for human current-lineage review: **{summary['current_review']}**; held: **{summary['current_held']}**.",
              "", "No corpus files were moved, renamed, edited, admitted, or canonized.", "", "## Lineage destinations", ""]
    report.extend(f"- {name}: **{count:,}**" for name, count in destination_counts.most_common())
    report += ["", "## Proposed current candidates", ""]
    report.extend(f"- **{row['capture_gate']}** `{row.get('file')}` — lineage confidence {row['lineage_confidence']:.2f}; {row.get('agreement')}"
                  for row in sorted(current, key=lambda value: (-value["lineage_confidence"], str(value.get("file", "")))))
    (args.output / "REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)
    return 0 if not invalid_pages and len(all_rows) == len(ordered) else 2


if __name__ == "__main__":
    raise SystemExit(main())
