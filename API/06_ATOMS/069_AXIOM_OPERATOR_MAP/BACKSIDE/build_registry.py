#!/usr/bin/env python3
"""Build a reviewable registry from the latest successful report per Axiom Node."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


LENSES = ("physics", "mathematics", "language", "consciousness", "emotion", "logic")
VALID_STATUSES = {
    "native_operation",
    "formal_analogue",
    "structural_correspondence",
    "interpretive_bridge",
    "no_mapping",
}


def load_reports(root: Path) -> tuple[list[dict], list[dict]]:
    records: dict[str, tuple[int, Path, dict]] = {}
    rejected: list[dict] = []
    for path in root.rglob("03_REPORT/axiom_operator_map.json"):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            source_hash = str(data["source_hash"])
            source_file = str(data["source_file"])
            lenses = data["lenses"]
            invalid = {
                lens: lenses.get(lens, {}).get("mapping_status")
                for lens in LENSES
                if lenses.get(lens, {}).get("mapping_status") not in VALID_STATUSES
            }
            if invalid:
                raise ValueError(f"invalid or missing lens statuses: {invalid}")
            stamp = path.stat().st_mtime_ns
            key = source_hash or source_file.casefold()
            current = records.get(key)
            if current is None or stamp > current[0]:
                records[key] = (stamp, path, data)
        except Exception as exc:
            rejected.append({"path": str(path), "reason": str(exc)})
    ordered = [item[2] for item in records.values()]
    ordered.sort(key=lambda row: (str(row.get("source_file", "")).casefold(), str(row.get("node_id", ""))))
    return ordered, rejected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--expected-list", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    records, rejected = load_reports(args.root)
    expected_paths = [Path(line.strip()) for line in args.expected_list.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    expected_names = {path.name.casefold(): str(path) for path in expected_paths}
    actual_names = {str(row["source_file"]).casefold() for row in records}
    missing = [path for name, path in expected_names.items() if name not in actual_names]
    unexpected = [row["source_file"] for row in records if str(row["source_file"]).casefold() not in expected_names]

    status_counts = {lens: Counter() for lens in LENSES}
    operation_counts = Counter()
    for row in records:
        for lens in LENSES:
            lens_data = row["lenses"][lens]
            status_counts[lens][lens_data["mapping_status"]] += 1
            operation_counts[lens] += len(lens_data.get("operations", []))

    generated = datetime.now(timezone.utc).isoformat()
    coverage = {
        "expected_nodes": len(expected_names),
        "successful_nodes": len(records),
        "missing_nodes": len(missing),
        "unexpected_nodes": len(unexpected),
        "coverage_percent": round(100 * len(records) / len(expected_names), 2) if expected_names else 0,
        "missing": missing,
        "unexpected": unexpected,
        "rejected_reports": rejected,
    }
    registry = {
        "schema": "axiom-operator-registry-v1",
        "generated_utc": generated,
        "review_status": "AI_ANALYSIS_FOR_REVIEW",
        "seventh_lens": "RESERVED_PENDING_DAVID",
        "lenses": list(LENSES),
        "coverage": coverage,
        "status_counts": {lens: dict(status_counts[lens]) for lens in LENSES},
        "operation_counts": dict(operation_counts),
        "nodes": records,
    }

    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "AXIOM_OPERATOR_REGISTRY.json").write_text(
        json.dumps(registry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    with (args.output / "AXIOM_OPERATOR_REGISTRY.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        fields = ["source_file", "node_id", "node_title", "node_kind", *[f"{lens}_status" for lens in LENSES], *[f"{lens}_operations" for lens in LENSES], "primary_operation", "boundary", "source_hash"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in records:
            flat = {
                "source_file": row["source_file"],
                "node_id": row.get("node_id", ""),
                "node_title": row.get("node_title", ""),
                "node_kind": row.get("node_kind", ""),
                "primary_operation": row.get("axiom_black", {}).get("primary_operation", ""),
                "boundary": row.get("axiom_black", {}).get("one_sentence_boundary", ""),
                "source_hash": row.get("source_hash", ""),
            }
            for lens in LENSES:
                flat[f"{lens}_status"] = row["lenses"][lens]["mapping_status"]
                flat[f"{lens}_operations"] = len(row["lenses"][lens].get("operations", []))
            writer.writerow(flat)

    lines = [
        "# Axiom Operator Registry - Coverage Receipt",
        "",
        f"Generated (UTC): `{generated}`",
        "",
        f"- Expected Axiom Nodes: **{len(expected_names)}**",
        f"- Successful API maps: **{len(records)}**",
        f"- Missing: **{len(missing)}**",
        f"- Coverage: **{coverage['coverage_percent']}%**",
        "- Review status: **AI_ANALYSIS_FOR_REVIEW**",
        "- Seventh lens: **reserved pending David's label**",
        "",
        "## Mapping Status Counts",
        "",
        "| Lens | Native | Formal analogue | Structural correspondence | Interpretive bridge | No mapping | Operations |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for lens in LENSES:
        counts = status_counts[lens]
        lines.append(
            f"| {lens.title()} | {counts['native_operation']} | {counts['formal_analogue']} | "
            f"{counts['structural_correspondence']} | {counts['interpretive_bridge']} | "
            f"{counts['no_mapping']} | {operation_counts[lens]} |"
        )
    lines.extend(["", "## Missing Nodes", "", *(f"- `{item}`" for item in missing)] if missing else ["", "## Missing Nodes", "", "None."])
    lines.extend(["", "## Interpretation Boundary", "", "These are API-generated candidate mappings for review. A structural resemblance, formal analogue, or interpretive bridge is not a proof that two domains are identical, nor does it establish a physical or theological claim.", ""])
    (args.output / "AXIOM_OPERATOR_COVERAGE.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(coverage, indent=2))
    return 0 if not missing and len(records) == len(expected_names) else 1


if __name__ == "__main__":
    raise SystemExit(main())
