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


PAPER = Path(r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\50_PRODUCTION_AND_PUBLICATION\MIM_Math-Is-Moral\01_MIM.01_Objective-Truth\MIM.01.TRUTH.md")
CONTRACT = API_ROOT / "_system" / "templates" / "CKG_FOUNDATIONAL_FULL_CALL_TEMPLATE_v1.md"
COVENANT = API_ROOT / "_system" / "config" / "THEOPHYSICS_WORK_COVENANT.md"
AXIOM_MASTER = Path(r"D:\GitHub\theophysics-axiom-chain\docs\canonical\AXIOM_CHAIN_MASTER_v3.md")
FIREWALL = Path(r"D:\GitHub\theophysics-axiom-chain\lean\EpistemicFirewall.lean")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def call(stage: str, system: str, user: str, run_dir: Path, max_tokens: int = 7000):
    prompt_path = run_dir / f"{stage}_PROMPT.json"
    prompt_path.write_text(
        json.dumps({"system": system, "user": user}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    result = llm.call(
        [{"role": "system", "content": system}, {"role": "user", "content": user}],
        provider="deepseek",
        model="deepseek-chat",
        temperature=0.15,
        max_tokens=max_tokens,
        task=f"ckg-foundational-mim01-{stage.lower()}",
        station="01_CKG",
    )
    receipt = {
        "stage": stage,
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
        "prompt_sha256": digest(prompt_path),
    }
    (run_dir / f"{stage}_RECEIPT.json").write_text(
        json.dumps(receipt, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    text = result.text or ""
    if text:
        (run_dir / f"{stage}_RESPONSE.md").write_text(text, encoding="utf-8")
    return result, receipt, text


def main() -> int:
    required = [PAPER, CONTRACT, COVENANT, AXIOM_MASTER, FIREWALL]
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        raise FileNotFoundError("Missing inputs: " + "; ".join(missing))

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = HERE / timestamp
    run_dir.mkdir(parents=True, exist_ok=False)

    paper = read(PAPER)
    contract = read(CONTRACT)
    covenant = read(COVENANT)
    axiom_master = read(AXIOM_MASTER)
    firewall = read(FIREWALL)
    input_manifest = {
        "run_id": timestamp,
        "status": "AI_PROPOSED_BOUNDED_PILOT_NOT_CANON",
        "paper_id": "MIM.01.TRUTH",
        "inputs": [
            {"path": str(path), "sha256": digest(path), "bytes": path.stat().st_size}
            for path in required
        ],
    }
    (run_dir / "INPUT_MANIFEST.json").write_text(
        json.dumps(input_manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    base_system = covenant + """

This is a bounded CKG-foundational pilot. The result is AI_PROPOSED and cannot
change source files, registry identities, workbook authority, publication
status, or canon. Preserve the distinction between source, premise, formal
consequence, model, empirical claim, cross-domain bridge, theology, and human
ruling. You may return I DO NOT KNOW, REQUEST SOURCE, NO WARRANTED MAPPING,
FRAMEWORK_NOT_ACTIVATED, or RULING_REQUIRED. Give what survives the same
seriousness as what fails. Do not flatter the paper or the framework.
"""

    paper_block = f"""
SOURCE PAPER
PATH: {PAPER}
SHA256: {digest(PAPER)}

{paper}
"""

    stage_a = """STAGE A — OWN-TERMS READABLE CKG

Analyze MIM.01.TRUTH without activating the Master Equation or Axiom Chain.
Return these sections in order:

1. Packet and identity status.
2. Detailed own-terms synopsis following the whole paper in order.
3. Governing question and a four-level question ladder.
4. One early-life-familiar anchor analogy that can carry the paper; show its
   mapping across the paper and exactly where it breaks.
5. Atomic object ledger for load-bearing CLAIM, DEFINITION, AXIOM_OR_PREMISE,
   EVIDENCE, OBJECTION, COUNTERMODEL, PREDICTION, and OPEN_QUESTION objects.
   Give stable keys and exact quotations only when they are exact substrings.
6. Every serious leg of the issue, not merely two sides. State the strongest
   leg against the paper.
7. The paper's argument in numbered steps, historical witnesses that can be
   named safely, and what appears new in this presentation.

Be faithful before evaluating. Mark uncertain attributions UNVERIFIED.
""" + paper_block

    a_result, a_receipt, a_text = call("A_OWN_TERMS", base_system, stage_a, run_dir)

    stage_b = f"""STAGE B — FOUNDATIONAL AND FORMAL CROSSWALK

Use the source paper and Stage A below. Do not repeat its synopsis.

Return:

1. Operators/maps, domains, codomains, inputs, outputs, composition rules,
   invariants, information preserved/discarded, and boundary conditions.
2. Math Translation Layer entries: symbolic, word, common-sense, anchor
   analogy, Theophysics reading, and boundary.
3. Only materially activated Master Equation coordinates. Because no governing
   ME compact record is supplied, mark all assignments PROVISIONAL and use
   FRAMEWORK_NOT_ACTIVATED freely.
4. Semantic axiom dependency neighborhood with exact IDs, dependency paths,
   weakest-premise ceilings, unregistered premise candidates, and mismatches.
5. Grade every cross-domain mapping: METAPHOR, ANALOGY,
   STRUCTURAL_CORRESPONDENCE, HOMOMORPHISM_CANDIDATE/WITNESSED,
   EMBEDDING_CANDIDATE/WITNESSED, ISOMORPHISM_CANDIDATE/WITNESSED,
   IDENTITY_CLAIM, or NO_WARRANTED_MAPPING. Explain why each is not higher.
6. Formal/Lean status. No MIM.01-specific Lean receipt is supplied; say exactly
   what would need formalization and what the general epistemic firewall does
   and does not establish.

The Axiom Chain and firewall are framework evidence, not independent proof of
the paper.

STAGE A
{a_text}

AXIOM CHAIN MASTER V3
SHA256: {digest(AXIOM_MASTER)}
{axiom_master}

LEAN EPISTEMIC FIREWALL
SHA256: {digest(FIREWALL)}
{firewall}

{paper_block}
"""
    b_result, b_receipt, b_text = call("B_FOUNDATIONAL", base_system, stage_b, run_dir)

    stage_c = f"""STAGE C — ADVERSARIAL, READER, AND TRANSLATION REVIEW

Use the source and prior stages below. Return:

1. Strongest rival accounts, internal counterexamples, external countermodels,
   category errors, alternative explanations, and evidence that would change
   the verdict.
2. Concrete kill conditions with INERT, LOCAL, or STRUCTURAL blast radius.
3. Claim discipline: STRONGEST, MUST DEFEND, and PROBABLY WRONG OR OVERSTATED,
   at most five each. Give narrow defensible replacements in David's voice.
4. Evidence audit: best, weakest, missing, and up to eight check-before-publish
   facts. Never invent a citation.
5. Paragraph/section walk: job, handoff, payoff, strongest line, reader loss,
   and whether the anchor analogy still works.
6. Definitions for necessary terms above ordinary eighth-grade level: plain,
   disciplinary, common-sense, anchor analogy, and separated Theophysics
   reading. Mark source needs.
7. Three synchronized projections: early-life/everyday, general educated, and
   academic/formal. Preserve exactly the same verdict across all three.

STAGE A
{a_text}

STAGE B
{b_text}

{paper_block}
"""
    c_result, c_receipt, c_text = call("C_ADVERSARIAL_READER", base_system, stage_c, run_dir)

    stage_d = f"""STAGE D — FINAL RECONCILIATION

Reconcile the three upstream analyses. Do not introduce a claim not produced
upstream. You may lower a confidence or correspondence grade but may not raise
one without a new witness. Propagate every missing source and uncertainty.

Return:

1. One-page overview.
2. What held, what broke, and what was overstated.
3. Strongest argument against the paper and whether the paper answers it.
4. Technical verdict and plain-language verdict.
5. Exactly three build-next actions with completion criteria.
6. Zero to five continuity notes, each with evidence_reference, confidence,
   falsifier, and status MODEL_NOTE_NOT_CANON.
7. A final valid JSON object in a fenced json block using schema
   theophysics.ckg_foundational/1.0 with identity, packet, objects, edges,
   question_ladder, anchor_analogy, argument_legs, operators,
   math_translation, master_equation, axiom_dependencies, correspondences,
   formal_receipts, rivals, kill_conditions, definitions, verdicts,
   open_questions, next_build, continuity_notes, and provenance.

UPSTREAM A
{a_text}

UPSTREAM B
{b_text}

UPSTREAM C
{c_text}
"""
    d_result, d_receipt, d_text = call("D_SYNTHESIS", base_system, stage_d, run_dir, 7800)

    assembled = (
        "# MIM.01.TRUTH — CKG Foundational Full Pilot\n\n"
        "**Status:** AI_PROPOSED — BOUNDED PILOT — NOT CANON  \n"
        f"**Run:** `{timestamp}`  \n"
        f"**Source SHA-256:** `{digest(PAPER)}`\n\n"
        "---\n\n## Stage A — Own Terms\n\n" + a_text
        + "\n\n---\n\n## Stage B — Foundational Crosswalk\n\n" + b_text
        + "\n\n---\n\n## Stage C — Adversarial and Reader Review\n\n" + c_text
        + "\n\n---\n\n## Stage D — Final Reconciliation\n\n" + d_text
    )
    (run_dir / "MIM.01.TRUTH__CKG_FOUNDATIONAL_FULL.md").write_text(assembled, encoding="utf-8")
    all_receipts = [a_receipt, b_receipt, c_receipt, d_receipt]
    final_receipt = {
        **input_manifest,
        "stages": all_receipts,
        "complete": all(r["ok"] for r in all_receipts),
        "truncated_stages": [r["stage"] for r in all_receipts if r.get("extra", {}).get("finish_reason") == "length"],
        "output": str(run_dir / "MIM.01.TRUTH__CKG_FOUNDATIONAL_FULL.md"),
    }
    (run_dir / "FINAL_RECEIPT.json").write_text(
        json.dumps(final_receipt, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(run_dir)
    print(json.dumps(final_receipt, indent=2, ensure_ascii=False))
    return 0 if final_receipt["complete"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
