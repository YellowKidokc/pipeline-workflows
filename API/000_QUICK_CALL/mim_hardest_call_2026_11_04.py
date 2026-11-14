"""One-off DeepSeek adversarial tribunal for the two load-bearing MIM papers."""
from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(r"C:\Users\David\Documents\faiththruphysics.com\Arguments\_THE_ARUGMENT\The Pages\_ALL_PAPERS_2026-11-04")
PAPERS = [ROOT / "MIM_06_Operations-Are-Acts.md", ROOT / "MIM_10_Commitment.md"]
METHODOLOGY = Path(r"\\192.168.2.50\h_hp\Desktop\lowe_theophysics_paper_a_methodology_master_v1.md")
OUT = Path(__file__).resolve().parent / "BACKSIDE" / "calls" / "20_MIM_HARDEST_CALL"
MODEL = os.environ.get("MIM_HARD_MODEL", "deepseek-reasoner")

SYSTEM = """You are an adversarial tribunal combining: a philosopher of mathematics, metaethicist,
category theorist, formal-methods reviewer, analytic theologian, and hostile-but-fair journal referee.
Your job is neither advocacy nor dismissal. Reconstruct the author's actual claim at maximum strength,
then try to destroy it. A narrow SURVIVES is a real outcome. Never confuse a compiled theorem with proof
of the interpretation assigned to its definitions. Never substitute the easier claim that mathematical
reasoning merely requires intellectual honesty."""

TASK = r"""THE ATTACHED LOWE METHODOLOGY IS THE REQUIRED AUDIT PROTOCOL

Run the supplied papers all the way through it at full strength. Do not merely summarize or praise the
methodology. Execute its Page Zero disclosure, dual definitions, claim classification, CLEAR-8 gates,
/PROBE correspondence test, inference-strength cap, 13 attack vectors, kill conditions, LOWE FACTS return
audit, and exact verdict discipline. Audit the methodology itself wherever it would pre-decide the outcome,
mistake a checklist for evidence, or allow self-grading. The methodology governs the examination but is not
immune from the examination.

THE CLAIM TO TEST

Mathematics and morality instantiate the same core operation under two realization regimes. A determinate
state plus a governing relation fixes a correct completion. In mathematics the consequence is necessary once
inputs and rule are fixed. In morality that same owed/correct completion passes through a conscious realization
gate: an agent may carry it through or refuse it. Consciousness, intention, knowledge, will, permission,
relationship, harm, emotion, and history are additional coordinates of the occupied regime, not evidence that
the core operation changed. Refusal changes the record, not the correct answer.

Do not attack a straw man. The author is NOT claiming that moral wrongness is merely making an arithmetic
mistake, that numbers possess agency, or that the two domains contain identical total information. The proposed
identity is at the operational core:

  state + governing relation -> correct completion -> realization/refusal -> delta and record

The claimed difference is enforcement/realization, not law. The critic must locate a break in the core mapping,
not merely list the extra person-bearing coordinates predicted by the moral branch.

THE TRIBUNAL — PERFORM ALL PASSES

1. Principle of charity: reconstruct the strongest precise thesis in ordinary language and typed notation.
   Explicitly distinguish operation type, operation token, executor, rule, correctness relation, realization,
   and enriched coordinates. Decide whether "operator slot" should instead be "realization gate."

2. Identity conditions: state necessary and sufficient criteria for calling two domain operations "the same."
   Test four candidates separately: literal identity, structural isomorphism, homomorphism/projection, and
   enriched implementation of one abstract schema. Do not use terminological disagreement as a refutation.

3. Full correspondence table: map every mathematical component to its proposed moral counterpart. For each
   row classify EXACT / STRUCTURE-PRESERVING / ANALOGICAL / UNMAPPED and justify the classification.

4. Hardest countermodels: construct at least eight, including mathematical choice without moral agency;
   moral obligation without a uniquely determined act; supererogation; tragic dilemmas; conflicting duties;
   morally permissible alternatives; correct harmful acts such as surgery; wrong acts with no discovered harm;
   deterministic but responsible agency; and non-classical/paraconsistent logics. State exactly which version
   of the thesis each countermodel kills, narrows, or leaves intact.

5. Univocity audit: determine whether mathematical correctness, logical validity, practical correctness,
   obligation, goodness, and moral rightness share one relation or merely one word. Give the strongest account
   of their common genus if one exists. Test whether logic binds only conditionally on an aim at truth.

6. Operation audit: distinguish selecting inputs/rules, executing a fixed operation, accepting a consequence,
   and enacting an obligation. Test the author's answer that moral agency occupies only the realization stage.

7. Formalization audit: propose the smallest honest typed model. Identify what Lean could prove, what would be
   stipulated in definitions, and what remains a bridge. Specifically audit the ledger projection, event-history
   monoid, commitment-consequence schema, and delta. Do not call a fiber a kernel without algebraic structure.

8. Rival explanations: steelman naturalist moral realism, non-natural realism, constructivism, expressivism,
   error theory, Platonism, and theistic realism. Ask whether the machine discriminates among them or is
   compatible with several.

9. Self-defeat audit: test exactly what is presupposed by denying truth, norms, agency, or the correspondence.
   Do not infer moral realism from epistemic normativity without showing the bridge.

10. Paper audit: draw each supplied paper as premise -> warrant -> conclusion. Mark every bridge SURVIVES,
    NARROW, FAILS, or UNRESOLVED. Quote short phrases and cite the source filename.

11. No-overreach verdict: provide separate findings for formal result, philosophical result, cumulative
    inference, and Christian interpretation. State what has been proven, argued, suggested, and not shown.

12. Rebuild: formulate the strongest version that survives every countermodel without becoming trivial.
    Then write the strongest 800-1200 word defense of that version, followed by the strongest 500-word rebuttal.

13. Decision: choose exactly one — LITERAL_IDENTITY_SURVIVES, STRUCTURAL_ISOMORPHISM_SURVIVES,
    ENRICHED_CORE_SURVIVES, ANALOGY_ONLY, or FAILS. Give confidence 0-100 and the one discovery that most changed
    your verdict.

The response must be rigorous but readable. Do not spend tokens praising ambition. Put the hardest issue in the
center. If the supplied papers do not contain enough support, say precisely what theorem, premise, or argument
would be needed next.
"""


def key() -> str:
    value = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if value:
        return value
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as handle:
        return str(winreg.QueryValueEx(handle, "DEEPSEEK_API_KEY")[0]).strip()


def main() -> None:
    packet = []
    manifest = []
    for path in PAPERS:
        raw = path.read_bytes()
        manifest.append({"path": str(path), "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)})
        packet.append(f"\n\n===== SOURCE: {path.name} =====\n" + raw.decode("utf-8", errors="replace"))
    method_raw = METHODOLOGY.read_bytes()
    manifest.append({"path": str(METHODOLOGY), "sha256": hashlib.sha256(method_raw).hexdigest(),
                     "bytes": len(method_raw), "role": "required_audit_protocol"})
    prompt = (TASK + "\n\n===== REQUIRED AUDIT PROTOCOL: LOWE METHODOLOGY MASTER =====\n"
              + method_raw.decode("utf-8", errors="replace") + "".join(packet))
    body = json.dumps({
        "model": MODEL,
        "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}],
        "max_tokens": 8192,
    }, ensure_ascii=False).encode("utf-8")
    run = OUT / datetime.now().strftime("%Y%m%dT%H%M%S")
    run.mkdir(parents=True, exist_ok=False)
    (run / "SOURCE_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    (run / "PROMPT.md").write_text(prompt, encoding="utf-8")
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/") + "/chat/completions",
                body, {"Authorization": "Bearer " + key(), "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=1800) as response:
                data = json.loads(response.read())
            choice = data["choices"][0]
            message = choice["message"]
            receipt = {
                "created_at": datetime.now(timezone.utc).isoformat(), "model": MODEL,
                "finish_reason": choice.get("finish_reason"), "usage": data.get("usage", {}),
                "request_sha256": hashlib.sha256(body).hexdigest(),
                "reasoning_content": message.get("reasoning_content", ""), "answer": message.get("content", ""),
            }
            (run / "RAW_RECEIPT.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False), encoding="utf-8")
            (run / "TRIBUNAL.md").write_text(message.get("content", "") + "\n", encoding="utf-8")
            print(f"finish_reason={choice.get('finish_reason')} model={MODEL} usage={data.get('usage', {})}")
            print(run)
            return
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"DeepSeek tribunal failed: {last}")


if __name__ == "__main__":
    main()
