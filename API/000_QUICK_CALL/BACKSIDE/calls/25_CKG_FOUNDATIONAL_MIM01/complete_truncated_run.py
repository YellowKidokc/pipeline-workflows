from __future__ import annotations

import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
API_ROOT = next(parent for parent in HERE.parents if parent.name == "API")
sys.path.insert(0, str(API_ROOT))

from _system.engine import llm  # noqa: E402


RUN = HERE / "20261107T221820Z"
COVENANT = API_ROOT / "_system" / "config" / "THEOPHYSICS_WORK_COVENANT.md"


def invoke(stage: str, instruction: str, max_tokens: int) -> dict:
    prior = (RUN / f"{stage}_RESPONSE.md").read_text(encoding="utf-8-sig")
    system = COVENANT.read_text(encoding="utf-8-sig") + """

This is a continuation of an AI_PROPOSED bounded pilot. Do not alter identity,
canon, source files, or registries. Distinguish mathematical entailment,
empirical evidence, philosophical argument, cross-domain correspondence, and
theological interpretation. Lean can verify only the stated formal skeleton,
never the moral or theological bridge.
"""
    user = f"""The response below was cut off only because it reached the output limit.
Continue the unfinished work without repeating completed material. Be compact.
Do not begin again. If the cutoff is mid-item, restart that one item cleanly.

SPECIAL COMPLETION INSTRUCTION
{instruction}

PRIOR PARTIAL RESPONSE
{prior}
"""
    prompt_file = RUN / f"{stage}_CONTINUATION_PROMPT.json"
    prompt_file.write_text(
        json.dumps({"system": system, "user": user}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    result = llm.call(
        [{"role": "system", "content": system}, {"role": "user", "content": user}],
        provider="deepseek",
        model="deepseek-chat",
        temperature=0.1,
        max_tokens=max_tokens,
        task=f"ckg-foundational-mim01-{stage.lower()}-continuation",
        station="01_CKG",
    )
    text = result.text or ""
    (RUN / f"{stage}_CONTINUATION.md").write_text(text, encoding="utf-8")
    receipt = {
        "stage": stage + "_CONTINUATION",
        "ok": result.ok,
        "error": result.error,
        "prompt_tokens": result.prompt_tokens,
        "completion_tokens": result.completion_tokens,
        "elapsed_seconds": result.elapsed_seconds,
        "finish_reason": result.extra.get("finish_reason") if result.extra else None,
    }
    (RUN / f"{stage}_CONTINUATION_RECEIPT.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return receipt


def main() -> int:
    specs = [
        (
            "A_OWN_TERMS",
            "Finish Section 6, then complete Section 7: numbered argument, safely named historical witnesses, and what is genuinely new in this presentation. End with a one-paragraph own-terms verdict.",
            3500,
        ),
        (
            "B_FOUNDATIONAL",
            "Finish the cross-domain mapping grades, then provide operators, boundary conditions, Master Equation activation status, axiom dependencies, Lean receipt scope, bridge classifications, and explicit no-overreach verdict. Use compact tables.",
            4500,
        ),
        (
            "C_ADVERSARIAL_READER",
            "Finish the evidence audit, then complete rivals/countermodels/kill conditions, reader companion, definitions with plain analogy and Theophysics lens, and translation-layer tags. Keep every claim narrow.",
            4500,
        ),
        (
            "D_SYNTHESIS",
            "Do not continue the broken JSON fragment. Produce a fresh, complete, compact, valid fenced JSON object using schema name theophysics.ckg_foundational and schema_version 1.0. Include identity, status, claims, definitions, arguments, operators, boundaries, axiom links, bridge grades, evidence, rivals, kill conditions, verdict, open questions, and provenance. Then add a five-bullet human summary. JSON must parse and must be the first block.",
            6000,
        ),
    ]
    receipts = [invoke(*spec) for spec in specs]
    (RUN / "CONTINUATION_RECEIPT.json").write_text(
        json.dumps(receipts, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(receipts, ensure_ascii=False, indent=2))
    return 0 if all(item["ok"] for item in receipts) else 1


if __name__ == "__main__":
    raise SystemExit(main())
