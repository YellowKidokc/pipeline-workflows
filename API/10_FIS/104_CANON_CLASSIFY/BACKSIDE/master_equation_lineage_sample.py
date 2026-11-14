"""Run one representative, proposal-only DeepSeek lineage sample.

Reads compact_digest output and writes one receipt under OUTBOX. It never moves
or edits corpus files.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SYSTEM_DIR = next(p for p in HERE.parents if (p / "_system").is_dir()) / "_system"
sys.path.insert(0, str(SYSTEM_DIR))
from engine import llm  # noqa: E402

FRONT = HERE.parent
DIGESTS = FRONT / "OUTBOX" / "_digests" / "44_MASTER_EQUATION" / "digests.jsonl"

SYSTEM = """You are auditing Master Equation document lineage. This is proposal-only.
For each exact file, make TWO independent judgments:
1. content_signal: ignore dates and version words; infer the functional home from title, headings, and sampled content.
2. lineage_signal: use only explicit supersedes/canonical/current/retired declarations, version family, internal dates,
path dates, and path version tokens. Never treat filesystem time as evidence.

Allowed destinations for each signal:
CURRENT_MASTER_EQUATION, PRIOR_MASTER_EQUATION, SYSTEM_SUPPORT, SOURCE_REFERENCE, REVIEW.
Era must be CURRENT, PRIOR, RETIRED, SYSTEM, SOURCE, or UNRESOLVED.
Mandatory lineage mapping: PRIOR or RETIRED -> PRIOR_MASTER_EQUATION; SYSTEM -> SYSTEM_SUPPORT;
SOURCE -> SOURCE_REFERENCE; UNRESOLVED -> REVIEW. CURRENT may map to CURRENT_MASTER_EQUATION only with
explicit current/supersedes evidence. A path explicitly containing ARCHIVE_PRE_V3 is RETIRED, never SOURCE.
Do not declare theological or scientific truth and do not canonize anything.
Return only JSON:
{"placements":[{"file":"exact value","content_signal":{"destination":"...","confidence":0.0,"evidence":["..."]},
"lineage_signal":{"destination":"...","era":"...","confidence":0.0,"evidence":["..."]},
"agreement":"AGREE|CONFLICT|WEAK|UNRESOLVED","reason":"short explanation"}]}
One entry per input, in order."""


def representative(rows: list[dict], limit: int = 30) -> list[dict]:
    chosen: list[dict] = []
    seen: set[str] = set()

    def add(row: dict) -> None:
        if row["file"] not in seen and len(chosen) < limit:
            chosen.append(row)
            seen.add(row["file"])

    by_top: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_top[Path(row["file"]).parts[0]].append(row)
    declaration_groups: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        if row.get("lineage", {}).get("declarations"):
            declaration_groups[Path(row["file"]).parts[0]].append(row)
    # Round-robin rather than letting the first alphabetic archive family fill the sample.
    while len(chosen) < limit // 2 and any(declaration_groups.values()):
        for top in sorted(declaration_groups):
            if declaration_groups[top]:
                add(declaration_groups[top].pop(0))
                if len(chosen) >= limit // 2:
                    break
    while len(chosen) < limit:
        changed = False
        for top in sorted(by_top):
            if by_top[top]:
                add(by_top[top].pop(len(by_top[top]) // 2))
                changed = True
                if len(chosen) == limit:
                    break
        if not changed:
            break
    return chosen


def main() -> int:
    rows = [json.loads(line) for line in DIGESTS.read_text(encoding="utf-8").splitlines() if line]
    sample = representative(rows)
    answer, result = llm.call_json(
        [{"role": "system", "content": SYSTEM},
         {"role": "user", "content": json.dumps(sample, ensure_ascii=False)}],
        temperature=0.1,
        max_tokens=8000,
        task="104:master-equation-lineage-sample",
        station="104_CANON_CLASSIFY",
    )
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = FRONT / "OUTBOX" / "_lineage_samples" / f"44_MASTER_EQUATION_{stamp}"
    out.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema": "master-equation-lineage-sample/1",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "proposal_only": True,
        "source_digest": str(DIGESTS),
        "sample_size": len(sample),
        "receipt": llm.receipt(result, files=len(sample)),
        "answer": answer,
    }
    (out / "LINEAGE_SAMPLE.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    (out / "INPUT_SAMPLE.json").write_text(json.dumps(sample, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ok={result.ok} provider={result.provider} model={result.model} tokens={result.tokens}")
    if result.error:
        print(f"error={result.error}")
    print(out)
    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
