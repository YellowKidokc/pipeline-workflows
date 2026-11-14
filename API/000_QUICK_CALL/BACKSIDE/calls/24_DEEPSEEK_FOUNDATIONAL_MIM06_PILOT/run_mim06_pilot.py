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
PAPER = Path(r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\50_PRODUCTION_AND_PUBLICATION\MIM_Math-Is-Moral\06_MIM.06_Operations-Are-Acts\MIM.06.ACTS.md")
LEAN_RECEIPT = Path(r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics\50_PRODUCTION_AND_PUBLICATION\MIM_Math-Is-Moral\API_RUNS\MIM.06.ACTS__26.api.11_07.LEAN.0001.json")
AXIOM_MASTER = Path(r"D:\GitHub\theophysics-axiom-chain\docs\canonical\AXIOM_CHAIN_MASTER_v3.md")
EPISTEMIC_FIREWALL = Path(r"D:\GitHub\theophysics-axiom-chain\lean\EpistemicFirewall.lean")
GRACE_SEMANTICS = Path(r"D:\GitHub\theophysics-axiom-chain\lean\T3GraceSemantics.lean")
IRON_CHAIN = Path(r"D:\GitHub\Faith-through-physics-atoms-LOSSLESS\_INBOX_HARVEST_TRUTH_CARDS\AXIOM_DERIVATION_CHAIN__SPLIT\Axiom_Hierarchy_Derivation_Chain__P004-OF-011__The_Derivation_Chain_Iron_Chain.md")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def source_block(label: str, path: Path) -> str:
    return (
        f"\n\n===== {label} =====\n"
        f"PATH: {path}\nSHA256: {sha256(path)}\n"
        f"STATUS: supplied evidence; authority remains subject to audit\n\n"
        + path.read_text(encoding="utf-8-sig", errors="replace")
    )


def main() -> int:
    sources = [
        TEMPLATE,
        COVENANT,
        PAPER,
        LEAN_RECEIPT,
        AXIOM_MASTER,
        EPISTEMIC_FIREWALL,
        GRACE_SEMANTICS,
        IRON_CHAIN,
    ]
    missing = [str(path) for path in sources if not path.is_file()]
    if missing:
        raise FileNotFoundError("Missing pilot inputs: " + "; ".join(missing))

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = HERE / timestamp
    run_dir.mkdir(parents=True, exist_ok=False)

    covenant = COVENANT.read_text(encoding="utf-8-sig", errors="replace")
    system = covenant + """

This is a bounded pilot, not a canon or publication decision. You may pause,
disagree, return no mapping, request missing evidence, or correct the supplied
framework. The theological premise is part of the project's interpretive
frame, but it does not convert an analogy, formal model, or compiled theorem
into empirical or theological proof. Preserve the distinction between source,
premise, formal consequence, physical claim, bridge, interpretation, and canon.
"""

    user = """Run the proposed foundational paper-analysis contract on MIM.06.ACTS,
Operations Are Acts.

PILOT CONFIGURATION (temporary, not ratified):
- Understand the paper on its own terms before framework mapping.
- Create the early-life-familiar anchor analogy after technical extraction,
  then test whether one analogy can carry the full paper.
- Activate only materially relevant Master Equation coordinates.
- Retrieve axiom dependencies semantically from the supplied evidence; do not
  default to the first twenty axioms.
- Treat supplied Lean files and receipts as constraints and attack surfaces,
  not as proof of the paper's moral or theological bridge.
- Use one integrated call because this is the first bounded pilot. Recommend a
  staged design if the result reveals that one call is inadequate.

REQUIRED OUTPUT ORDER:
1. Source identity and an own-terms summary.
2. Claim ledger: exact or faithfully paraphrased claim, claim type, premises,
   and current support.
3. Operators, domains, codomains, invariants, information discarded, and
   boundary conditions.
4. One early-life-familiar anchor analogy intended to carry the whole paper;
   state exactly where it breaks.
5. Only materially activated Master Equation coordinates. Return
   FRAMEWORK_NOT_ACTIVATED for coordinates not warranted.
6. Relevant axiom dependency neighborhood with exact IDs and an explanation
   of why each dependency is relevant. Do not treat graph registration as
   truth.
7. Candidate correspondences graded strictly as analogy, homomorphism,
   embedding, structural correspondence, or isomorphism. For any isomorphism,
   specify structures, maps, inverses, operation preservation, and witness.
8. Lean/formal audit: what the supplied receipt and source establish, what is
   not established, and what must be rerun or located.
9. Strongest rival readings, countermodels, kill conditions, and no-overreach
   audit. Try to break the central claims before strengthening them.
10. Narrow technical verdict and plain-language verdict.
11. Recommended staged-call architecture after learning from this pilot.
12. Zero to five continuity notes, each with evidence reference and falsifier,
    or CONTINUITY NOTES: NONE.
13. A compact JSON object in a fenced code block containing paper_id,
    activated_coordinates, axiom_dependencies, correspondences,
    formal_receipts, verdict, open_questions, and continuity_notes.

Pay special attention to these claims in the manuscript:
- arithmetic projection forgets moral content;
- balances have inverses while history does not;
- description and performance share structure but are not the same event;
- category-theoretic arrows may be read as possible acts;
- Noether supplies a non-metaphorical bridge from symmetry to conservation;
- a human choice supplies morally relevant information not contained in a
  bare numerical state transition.

Do not silently repair the manuscript. If a claim is false, overstated,
underspecified, or category-confused, say so and provide the narrowest
defensible replacement.

The complete proposed template and bounded evidence packet follow.
"""
    user += source_block("PROPOSED FOUNDATIONAL CALL TEMPLATE", TEMPLATE)
    user += source_block("SOURCE PAPER", PAPER)
    user += source_block("EXISTING MIM.06 LEAN RECEIPT", LEAN_RECEIPT)
    user += source_block("AXIOM CHAIN MASTER V3", AXIOM_MASTER)
    user += source_block("LEAN EPISTEMIC FIREWALL", EPISTEMIC_FIREWALL)
    user += source_block("LEAN T3 GRACE SEMANTICS", GRACE_SEMANTICS)
    user += source_block("HISTORICAL LOSSLESS IRON CHAIN EXCERPT", IRON_CHAIN)

    prompt_record = {
        "system": system,
        "user": user,
        "pilot_configuration": "MIM.06 integrated bounded pilot v1",
        "inputs": [
            {"path": str(path), "sha256": sha256(path), "bytes": path.stat().st_size}
            for path in sources
        ],
    }
    (run_dir / "PROMPT.json").write_text(
        json.dumps(prompt_record, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    result = llm.call(
        [{"role": "system", "content": system}, {"role": "user", "content": user}],
        provider="deepseek",
        model="deepseek-chat",
        temperature=0.15,
        max_tokens=7800,
        task="foundational-mim06-pilot",
        station="000_QUICK_CALL",
    )

    receipt = {
        "run_id": timestamp,
        "status": "BOUNDED_PILOT_NOT_CANON",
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
        "inputs": prompt_record["inputs"],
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
