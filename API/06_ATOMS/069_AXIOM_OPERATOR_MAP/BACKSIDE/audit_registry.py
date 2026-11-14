#!/usr/bin/env python3
"""Audit-only checks for the Axiom Operator registry against original source nodes."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path


LENSES = ("physics", "mathematics", "language", "consciousness", "emotion", "logic")


def norm(value: str) -> str:
    value = unicodedata.normalize("NFKC", value)
    value = value.replace("“", '"').replace("”", '"').replace("’", "'").replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", value).strip().casefold()


def source_quotes(node: dict):
    for lens in LENSES:
        for index, operation in enumerate(node.get("lenses", {}).get(lens, {}).get("operations", []), 1):
            quote = operation.get("source_quote")
            if quote:
                yield lens, index, str(quote)
    for section in ("direct_mappings",):
        for index, item in enumerate(node.get("cross_lens", {}).get(section, []), 1):
            quote = item.get("quote") if isinstance(item, dict) else None
            if quote:
                yield f"cross_lens.{section}", index, str(quote)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--registry", required=True, type=Path)
    parser.add_argument("--source-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    registry = json.loads(args.registry.read_text(encoding="utf-8"))
    findings = []
    quote_counts = Counter()
    structural_counts = Counter()
    hash_matches = 0

    for node in registry["nodes"]:
        source = args.source_root / node["source_file"]
        if not source.exists():
            findings.append({"severity": "P0", "type": "missing_source", "node": node["node_id"], "detail": str(source)})
            continue
        raw = source.read_bytes()
        text = raw.decode("utf-8-sig", errors="replace")
        if hashlib.sha256(raw).hexdigest() == node.get("source_hash"):
            hash_matches += 1
        else:
            findings.append({"severity": "P1", "type": "hash_mismatch", "node": node["node_id"], "detail": node["source_file"]})

        normalized_source = norm(text)
        for lens, index, quote in source_quotes(node):
            quote_counts["total"] += 1
            if quote in text:
                quote_counts["exact"] += 1
            elif norm(quote) in normalized_source:
                quote_counts["normalized"] += 1
            else:
                quote_counts["unmatched"] += 1
                findings.append({
                    "severity": "P1",
                    "type": "unmatched_source_quote",
                    "node": node["node_id"],
                    "lens": lens,
                    "operation": index,
                    "quote": quote,
                })

        for lens in LENSES:
            lens_data = node["lenses"][lens]
            operations = lens_data.get("operations", [])
            if lens_data.get("mapping_status") == "no_mapping" and operations:
                findings.append({"severity": "P1", "type": "no_mapping_has_operations", "node": node["node_id"], "lens": lens, "count": len(operations)})
            if lens_data.get("mapping_status") != "no_mapping" and not operations:
                findings.append({"severity": "P1", "type": "mapped_without_operations", "node": node["node_id"], "lens": lens})
            for operation in operations:
                structural_counts["operations"] += 1
                for field in ("name", "input", "transformation", "output", "invariant_or_constraint", "domain_and_scale", "source_quote"):
                    if not operation.get(field):
                        findings.append({"severity": "P1", "type": "missing_operation_field", "node": node["node_id"], "lens": lens, "field": field, "operation": operation.get("name", "")})
                boundaries = operation.get("boundary_conditions")
                if boundaries is None:
                    structural_counts["missing_boundary_field"] += 1
                    findings.append({"severity": "P1", "type": "missing_boundary_field", "node": node["node_id"], "lens": lens, "operation": operation.get("name", "")})
                elif not boundaries:
                    structural_counts["empty_boundaries"] += 1
        for required in ("direct_mappings", "proposed_bridges", "conflicts", "missing_definitions", "priority_tests"):
            if required not in node.get("cross_lens", {}):
                findings.append({"severity": "P1", "type": "missing_cross_lens_field", "node": node["node_id"], "field": required})

    summary = {
        "audit_mode": "AUDIT_ONLY_NO_SOURCE_OR_MAP_EDITS",
        "nodes": len(registry["nodes"]),
        "source_hash_matches": hash_matches,
        "quotes": dict(quote_counts),
        "structure": dict(structural_counts),
        "findings_by_severity": dict(Counter(item["severity"] for item in findings)),
        "findings_by_type": dict(Counter(item["type"] for item in findings)),
        "findings": findings,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in summary.items() if key != "findings"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
