"""Repeat a frozen lineage sample and emit proposal-only consensus receipts.

This is a calibration tool, not a file mover.  Every run receives byte-for-byte
the same JSON input.  A placement is STABLE only when all runs return the same
content destination, lineage destination, and era.  Everything else is HOLD.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SYSTEM_DIR = next(p for p in HERE.parents if (p / "_system").is_dir()) / "_system"
sys.path.insert(0, str(SYSTEM_DIR))
from engine import llm  # noqa: E402
from master_equation_lineage_sample import FRONT, SYSTEM  # noqa: E402


def keyed(answer: dict, expected: list[str]) -> tuple[dict[str, dict], list[str]]:
    rows = answer.get("placements", []) if isinstance(answer, dict) else []
    found: dict[str, dict] = {}
    errors: list[str] = []
    for row in rows:
        name = str(row.get("file", ""))
        if name not in expected:
            errors.append(f"unexpected file: {name}")
        elif name in found:
            errors.append(f"duplicate file: {name}")
        else:
            found[name] = row
    for name in expected:
        if name not in found:
            errors.append(f"missing file: {name}")
    return found, errors


def signature(row: dict) -> tuple[str, str, str]:
    return (
        str(row.get("content_signal", {}).get("destination", "")),
        str(row.get("lineage_signal", {}).get("destination", "")),
        str(row.get("lineage_signal", {}).get("era", "")),
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_sample", type=Path)
    parser.add_argument("--runs", type=int, default=3)
    args = parser.parse_args()
    if args.runs < 2:
        parser.error("--runs must be at least 2")

    sample = json.loads(args.input_sample.read_text(encoding="utf-8"))
    expected = [str(row["file"]) for row in sample]
    raw_runs: list[dict] = []
    maps: list[dict[str, dict]] = []
    validation_errors: list[list[str]] = []
    for number in range(1, args.runs + 1):
        answer, result = llm.call_json(
            [{"role": "system", "content": SYSTEM},
             {"role": "user", "content": json.dumps(sample, ensure_ascii=False)}],
            temperature=0.0,
            max_tokens=8000,
            task=f"104:master-equation-lineage-consensus:{number}",
            station="104_CANON_CLASSIFY",
        )
        mapping, errors = keyed(answer, expected)
        maps.append(mapping)
        validation_errors.append(errors)
        raw_runs.append({"run": number, "receipt": llm.receipt(result, files=len(sample)),
                         "answer": answer, "validation_errors": errors})
        print(f"run={number} ok={result.ok} placements={len(mapping)} errors={len(errors)}", flush=True)

    consensus = []
    for name in expected:
        rows = [mapping.get(name) for mapping in maps]
        sigs = [signature(row) for row in rows if row]
        counts = Counter(sigs)
        unanimous = len(sigs) == args.runs and len(counts) == 1
        winning, votes = counts.most_common(1)[0] if counts else (("", "", ""), 0)
        confidence_values = []
        for row in rows:
            if not row:
                continue
            for key in ("content_signal", "lineage_signal"):
                try:
                    confidence_values.append(float(row.get(key, {}).get("confidence", 0)))
                except (TypeError, ValueError):
                    confidence_values.append(0.0)
        minimum_confidence = min(confidence_values, default=0.0)
        status = "STABLE" if unanimous and minimum_confidence >= 0.5 else "HOLD"
        consensus.append({
            "file": name,
            "status": status,
            "votes": votes,
            "runs": args.runs,
            "content_destination": winning[0],
            "lineage_destination": winning[1],
            "era": winning[2],
            "minimum_confidence": round(minimum_confidence, 4),
            "signatures": [list(sig) for sig in sigs],
            "reason": "unanimous repeated judgment" if status == "STABLE" else
                      "model disagreement, missing output, or confidence below 0.5",
        })

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = FRONT / "OUTBOX" / "_lineage_consensus" / f"44_MASTER_EQUATION_{stamp}"
    out.mkdir(parents=True, exist_ok=False)
    payload = {
        "schema": "master-equation-lineage-consensus/1",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "proposal_only": True,
        "frozen_input": str(args.input_sample.resolve()),
        "runs": args.runs,
        "stable": sum(row["status"] == "STABLE" for row in consensus),
        "held": sum(row["status"] == "HOLD" for row in consensus),
        "consensus": consensus,
        "raw_runs": raw_runs,
    }
    (out / "CONSENSUS.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    lines = ["# Master Equation lineage repeatability", "", f"Frozen sample: `{args.input_sample.resolve()}`",
             f"Runs: **{args.runs}**", f"Stable: **{payload['stable']}**", f"Held: **{payload['held']}**", "",
             "No corpus files were changed. HOLD items cannot become routing proposals.", "", "## Held items", ""]
    lines.extend(f"- `{row['file']}` — {row['reason']}" for row in consensus if row["status"] == "HOLD")
    (out / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
