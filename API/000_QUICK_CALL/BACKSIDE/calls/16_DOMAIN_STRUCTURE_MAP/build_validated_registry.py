#!/usr/bin/env python3
"""Consolidate run 16 while preventing paraphrases from appearing as verified quotes."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


DOMAINS = ("physics", "mathematics", "logic", "language", "consciousness", "emotion")
COMPONENTS = ("state", "state_space", "operator", "dynamics", "boundary_conditions", "constraints", "inputs_outputs", "stability")
CLASSES = ("precise_correspondence", "structural_similarity", "unresolved")
AGENCY_CLASSES = ("defined_model", "interpretive_claim", "unresolved", "absent")


def source_for_answer(answer: Path, source_root: Path) -> Path:
    stem = answer.name.split(" - answer ", 1)[0]
    candidate = source_root / f"{stem}.md"
    if not candidate.is_file():
        raise FileNotFoundError(candidate)
    return candidate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--answers", required=True, type=Path)
    parser.add_argument("--source-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    records = []
    class_counts = {domain: Counter() for domain in DOMAINS}
    agency_counts = Counter()
    quote_counts = Counter()
    failures = []

    for answer in sorted(args.answers.glob("*.md")):
        try:
            record = json.loads(answer.read_text(encoding="utf-8"))
            source = source_for_answer(answer, args.source_root)
            source_bytes = source.read_bytes()
            source_text = source_bytes.decode("utf-8-sig", errors="replace")
            record["source_file"] = source.name
            record["source_hash"] = hashlib.sha256(source_bytes).hexdigest()
            record["api_answer_file"] = answer.name

            for domain in DOMAINS:
                domain_data = record["domains"][domain]
                for component_name in COMPONENTS:
                    component = domain_data[component_name]
                    classification = component["classification"]
                    if classification not in CLASSES:
                        raise ValueError(f"bad classification {domain}.{component_name}: {classification}")
                    class_counts[domain][classification] += 1
                    quote = component.get("source_quote")
                    if quote:
                        quote_counts["populated"] += 1
                        if quote in source_text:
                            quote_counts["exact"] += 1
                            component["quote_status"] = "EXACT_CONTIGUOUS_SOURCE_MATCH"
                        else:
                            quote_counts["unverified"] += 1
                            component["unverified_source_quote"] = quote
                            component["source_quote"] = None
                            component["quote_status"] = "UNVERIFIED_NOT_FOR_DISPLAY_AS_QUOTE"
                    else:
                        component["quote_status"] = "NO_QUOTE_SUPPLIED"

            agency_class = record["agency"]["classification"]
            if agency_class not in AGENCY_CLASSES:
                raise ValueError(f"bad agency classification: {agency_class}")
            agency_counts[agency_class] += 1
            agency_quote = record["agency"].get("source_quote")
            if agency_quote:
                quote_counts["populated"] += 1
                if agency_quote in source_text:
                    quote_counts["exact"] += 1
                    record["agency"]["quote_status"] = "EXACT_CONTIGUOUS_SOURCE_MATCH"
                else:
                    quote_counts["unverified"] += 1
                    record["agency"]["unverified_source_quote"] = agency_quote
                    record["agency"]["source_quote"] = None
                    record["agency"]["quote_status"] = "UNVERIFIED_NOT_FOR_DISPLAY_AS_QUOTE"
            else:
                record["agency"]["quote_status"] = "NO_QUOTE_SUPPLIED"
            records.append(record)
        except Exception as exc:
            failures.append({"answer": answer.name, "error": str(exc)})

    generated = datetime.now(timezone.utc).isoformat()
    registry = {
        "schema": "domain-structure-map-v1-validated",
        "generated_utc": generated,
        "review_status": "AI_ANALYSIS_FOR_REVIEW",
        "display_rule": "Only source_quote values with EXACT_CONTIGUOUS_SOURCE_MATCH may be displayed as quotations.",
        "domains": list(DOMAINS),
        "components": list(COMPONENTS),
        "coverage": {"expected": 191, "valid": len(records), "failed": len(failures), "failures": failures},
        "classification_counts": {domain: dict(class_counts[domain]) for domain in DOMAINS},
        "agency_counts": dict(agency_counts),
        "quote_validation": dict(quote_counts),
        "nodes": records,
    }

    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "DOMAIN_STRUCTURE_REGISTRY_VALIDATED.json").write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    lines = [
        "# Domain Structure Map — Validation Receipt",
        "",
        f"Generated: `{generated}`",
        "",
        f"- Expected nodes: **191**",
        f"- Valid structured maps: **{len(records)}**",
        f"- Failed maps: **{len(failures)}**",
        f"- Populated quotation fields: **{quote_counts['populated']}**",
        f"- Exact contiguous source matches: **{quote_counts['exact']}**",
        f"- Withheld as unverified quotations: **{quote_counts['unverified']}**",
        "",
        "## Structural classifications",
        "",
        "Each domain has 1,528 component judgments: eight questions across 191 nodes.",
        "",
        "| Domain | Precise correspondence | Structural similarity | Unresolved |",
        "| --- | ---: | ---: | ---: |",
    ]
    for domain in DOMAINS:
        counts = class_counts[domain]
        lines.append(f"| {domain.title()} | {counts['precise_correspondence']} | {counts['structural_similarity']} | {counts['unresolved']} |")
    lines.extend([
        "",
        "## Agency classifications",
        "",
        "| Classification | Nodes |",
        "| --- | ---: |",
    ])
    for classification in AGENCY_CLASSES:
        lines.append(f"| {classification} | {agency_counts[classification]} |")
    lines.extend([
        "",
        "## Display boundary",
        "",
        "The registry preserves nonmatching model text under `unverified_source_quote`, but sets `source_quote` to null. It must not be displayed with quotation styling. Classifications remain AI analysis for review and do not promote any axiom, bridge, or domain identity.",
        "",
    ])
    (args.output / "DOMAIN_STRUCTURE_VALIDATION.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(registry["coverage"] | {"quote_validation": registry["quote_validation"]}, indent=2))
    return 0 if len(records) == 191 and not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
