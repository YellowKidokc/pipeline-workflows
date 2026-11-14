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


TEMPLATE = API_ROOT / "_system" / "templates" / "DEEPSEEK_FOUNDATIONAL_CALL_TEMPLATE_v1.md"
COVENANT = API_ROOT / "_system" / "config" / "THEOPHYSICS_WORK_COVENANT.md"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def main() -> int:
    template = TEMPLATE.read_text(encoding="utf-8")
    covenant = COVENANT.read_text(encoding="utf-8")
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = HERE / timestamp
    run_dir.mkdir(parents=True, exist_ok=False)

    system = covenant + """

You are reviewing a proposed DeepSeek call contract before it is activated.
Be candid. You may disagree, decline, state uncertainty, or identify missing
evidence. Mistakes are allowed if corrected transparently. Do not flatter the
designers and do not treat this review as canon approval.
"""
    user = """Review the proposed template below. Do not analyze a paper yet.

Answer these questions:

1. Is the reasoning order usable, and what should change before a bounded test?
2. Does the non-answer and mistake-correction contract give you genuine
   epistemic freedom? What wording is missing?
3. Would the proposed continuity notebook help future DeepSeek calls? Propose
   the smallest useful design and safeguards against self-confirming bias,
   prompt drift, duplicated notes, and false authority.
4. Should paper analysis be one call or staged calls with synthesis? Give a
   practical design under an approximately 8k-output-token limit.
5. Which inputs should always be present, and which should be retrieved only
   when relevant?
6. Name anything you would refuse to infer from the Master Equation, Axiom
   Chain, or Lean receipts.
7. Provide up to five continuity notes worth preserving from this review, or
   explicitly return `CONTINUITY NOTES: NONE`.

PROPOSED TEMPLATE

""" + template

    prompt_record = {
        "system": system,
        "user": user,
        "template_path": str(TEMPLATE),
        "template_sha256": sha256(TEMPLATE),
        "covenant_path": str(COVENANT),
        "covenant_sha256": sha256(COVENANT),
    }
    (run_dir / "PROMPT.json").write_text(
        json.dumps(prompt_record, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    result = llm.call(
        [{"role": "system", "content": system}, {"role": "user", "content": user}],
        provider="deepseek",
        model="deepseek-chat",
        temperature=0.2,
        max_tokens=7800,
        task="foundational-template-review",
        station="000_QUICK_CALL",
    )

    receipt = {
        "run_id": timestamp,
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
        "template_sha256": prompt_record["template_sha256"],
        "covenant_sha256": prompt_record["covenant_sha256"],
    }
    (run_dir / "RECEIPT.json").write_text(
        json.dumps(receipt, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    if result.text:
        (run_dir / "RESPONSE.md").write_text(result.text, encoding="utf-8")

    print(run_dir)
    print(json.dumps(receipt, indent=2))
    return 0 if result.ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
