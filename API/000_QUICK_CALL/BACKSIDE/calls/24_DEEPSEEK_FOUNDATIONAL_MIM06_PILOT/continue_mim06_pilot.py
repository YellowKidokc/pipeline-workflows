from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
API_ROOT = next(parent for parent in HERE.parents if parent.name == "API")
sys.path.insert(0, str(API_ROOT))

from _system.engine import llm  # noqa: E402


ORIGINAL_RUN = HERE / "20261107T220150Z"
ORIGINAL_RESPONSE = ORIGINAL_RUN / "RESPONSE.md"
COVENANT = API_ROOT / "_system" / "config" / "THEOPHYSICS_WORK_COVENANT.md"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def main() -> int:
    prior = ORIGINAL_RESPONSE.read_text(encoding="utf-8-sig", errors="replace")
    covenant = COVENANT.read_text(encoding="utf-8-sig", errors="replace")
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = HERE / f"{timestamp}_CONTINUATION"
    run_dir.mkdir(parents=True, exist_ok=False)

    system = covenant + """

Continue a bounded, non-canonical DeepSeek pilot. Do not reopen or rewrite the
completed analysis. Supply only the missing closeout sections. Preserve
uncertainty and the distinction between formal results and bridge claims.
"""
    user = """The previous response hit its output limit during section 11.
Using the prior response below, return ONLY:

11. The completed recommended staged-call architecture, including the minimum
inputs and outputs for each stage and how final synthesis prevents drift.
12. Zero to five continuity notes. Each note must contain: note_id, claim,
evidence_reference, confidence, falsifier, and status=MODEL_NOTE_NOT_CANON.
Return CONTINUITY NOTES: NONE if none deserve preservation.
13. One compact, valid JSON object in a fenced `json` block containing:
paper_id, pilot_status, activated_coordinates, axiom_dependencies,
correspondences, formal_receipts, verdict, open_questions, continuity_notes.

Do not repeat sections 1-10. Keep the entire response under 3,500 tokens.

PRIOR TRUNCATED RESPONSE:

""" + prior

    record = {
        "system": system,
        "user": user,
        "prior_response_path": str(ORIGINAL_RESPONSE),
        "prior_response_sha256": sha256(ORIGINAL_RESPONSE),
    }
    (run_dir / "PROMPT.json").write_text(
        json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    result = llm.call(
        [{"role": "system", "content": system}, {"role": "user", "content": user}],
        provider="deepseek",
        model="deepseek-chat",
        temperature=0.1,
        max_tokens=3500,
        task="foundational-mim06-pilot-continuation",
        station="000_QUICK_CALL",
    )
    receipt = {
        "run_id": timestamp,
        "status": "BOUNDED_PILOT_CONTINUATION_NOT_CANON",
        "provider": result.provider,
        "model": result.model,
        "ok": result.ok,
        "error": result.error,
        "prompt_tokens": result.prompt_tokens,
        "completion_tokens": result.completion_tokens,
        "attempts": result.attempts,
        "elapsed_seconds": result.elapsed_seconds,
        "started_at": result.started_at,
        "extra": result.extra,
        "prior_response_sha256": record["prior_response_sha256"],
    }
    (run_dir / "RECEIPT.json").write_text(
        json.dumps(receipt, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    if result.text:
        (run_dir / "RESPONSE.md").write_text(result.text, encoding="utf-8")
    print(run_dir)
    print(json.dumps(receipt, indent=2, ensure_ascii=False))
    return 0 if result.ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
