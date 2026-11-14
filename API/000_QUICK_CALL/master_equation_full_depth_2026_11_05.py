"""Run the complete Lowe Methodology over the Master Equation in staged DeepSeek calls.

Staging prevents the model's output cap from silently abbreviating the methodology. It does
not reduce the audit: every section and gate is assigned to a saved, hash-linked receipt.
Sources are read-only.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

METHOD = Path(r"\\192.168.2.50\h_hp\Desktop\lowe_theophysics_paper_a_methodology_master_v1.md")
VAULT = Path(r"C:\Users\David\Documents\faiththruphysics.com\10_VAULTS\_Theophysics_v5\MASTER_EQUATION")
SOURCES = [
    VAULT / "[26.5] MA-00_Master-Equation.md",
    VAULT / "_CANONICAL_REWRITE_LLC_v2.md",
    VAULT / "_LOSSLESS_SUMMARY" / "MA-00_Master-Equation__lossless_packet.md",
]
OUT_ROOT = Path(__file__).resolve().parent / "BACKSIDE" / "calls" / "21_MASTER_EQUATION_FULL_DEPTH"
MODEL = os.environ.get("ME_FULL_DEPTH_MODEL", "deepseek-chat")

SYSTEM = """You are executing the Lowe Methodology as a hostile-but-fair multidisciplinary tribunal.
Complete every assigned gate. Do not reward the framework for containing a checklist. The checklist is not
evidence and self-grades are not independent validation. Separate source fact, formal consequence, empirical
result, cross-domain mapping, metaphysical interpretation, and Christian theology. A real SURVIVES verdict is
allowed; so are NARROW, UNRESOLVED, and FAILS. Never invent measurements, citations, compilation receipts,
or formal results. Treat equations as proposed models until their variables, units, domains, and evidence are
specified. Preserve exact source provenance in every important finding."""

PRECEDENCE = """SOURCE PRECEDENCE AND STATUS
1. The Lowe Methodology is the required audit protocol, but it is itself auditable and may not pre-decide results.
2. MA-00 supplies the whole conceptual overview and historical formulation.
3. LLC v2 explicitly supersedes earlier LLC equations wherever they conflict.
4. The lossless packet supplies a compact claim/dependency map, not independent evidence.
5. No source is canonical merely because its prose says canonical. Report conflicts rather than harmonizing silently.
"""

STAGES = [
    ("01_INVENTORY_PAGE_ZERO", """Execute Methodology Sections 0-4 completely for the Master Equation:
source/version conflict ledger; axiom declaration; Page Zero and bias audit; discovery-vs-justification separation;
exhaustive atomic claim inventory with IDs; claim class (formal, empirical, systems, philosophical, analogical,
metaphysical, theological); evidence actually supplied; missing evidence; three strongest rival explanations;
and pre-registered kill conditions. Do not accept the source's self-confidence ratings. End with a dependency graph
showing which later claims collapse when an earlier claim fails."""),
    ("02_PRECISION_REASONING_MATH", """Execute Methodology Sections 5-8 completely. Produce dual definitions for
every key symbol and cross-domain term (native meaning, framework extension, preserved properties, properties not
preserved). Reconstruct numbered premises and inference rules. Audit causal mechanisms and system boundaries.
Audit every displayed equation for variable definition, units/dimensions, domain/codomain, normalization, sign,
boundary behavior, identifiability, parameter estimation, initial conditions, and whether the expression is a
definition, model, identity, Lagrangian, or metaphor. Generate counterexamples and degenerate cases. State exactly
what Lean, symbolic algebra, simulation, and empirical data could each establish—and could not establish."""),
    ("03_PROBE_CORRESPONDENCE", """Execute Methodology Section 9 and the full /PROBE gate. For every physics-to-
theology, information-to-Logos, entropy-to-corruption, coherence-to-salvation, free-will coupling, Christ-source,
and Adversary-sink mapping, classify it as IDENTITY, FORMAL ISOMORPHISM, HOMOMORPHISM/PROJECTION, EMPIRICAL
CORRELATION, ANALOGY, THEOLOGICAL INTERPRETATION, or UNMAPPED. An isomorphism requires explicit structures and a
bijection preserving all named operations and relations; test this, do not infer it from similar vocabulary.
Identify novel predictions, discriminating observations, and rival models. Give a property-preservation table and
the strongest counterexample to every claimed bridge."""),
    ("04_DESTRUCTION", """Execute Methodology Section 10 at maximum depth. Fire all thirteen attack vectors:
counterexample, reductio, undercutting defeater, rebutting defeater, competing explanation, scope, equivocation,
category error, unfalsifiability, circularity, historical/empirical, theological, and mathematical. Add strongest
objections from a mathematical physicist, statistician, philosopher of science, systems theorist, analytic
theologian, and skeptical naturalist. For each: target claim IDs, diagnosis, blast radius, SURVIVES/NARROW/
UNRESOLVED/FAILS, required repair, and evidence that would reverse the verdict. Produce a terminal kill table with
measurable thresholds rather than rhetorical off-ramps."""),
    ("05_CALIBRATION_LADDER", """Select and fully specify three calibration claims from the framework:
(A) the strongest hard-test claim suitable for formal/numerical verification now; (B) a middle claim requiring
operationalized proxies and empirical model comparison; (C) a boundary claim that is barely directly testable and
must be assessed abductively/theologically. For each give the exact claim, why it belongs at that level, protocol,
data/artifacts needed, baseline and rival models, predicted result, falsifier, uncertainty, permitted verdict
language, and a minimum viable experiment. This stage must reveal whether the methodology correctly changes its
epistemic standard across levels rather than forcing everything into laboratory science."""),
    ("06_VERDICT_RETURN_AUDIT", """Execute Methodology Section 11 and the Return to Page Zero. Give separate
verdicts for the mathematical skeleton, empirical model, cross-domain bridges, metaphysical thesis, and Christian
interpretation. For each state: proven, supported, suggested, unresolved, or not shown; confidence with reasons;
what was not established; what changed under audit; which starting priors drove the conclusion; whether an
opposite-worldview reviewer could reproduce it; and the smallest defensible Master Equation claim remaining.
Audit the methodology itself for rigor theater, self-certification, checklist fatigue, biased kill conditions,
and grading by the claimant. End with exact promotion requirements, not a celebratory summary."""),
]


def load_key() -> str:
    value = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if value:
        return value
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as handle:
        return str(winreg.QueryValueEx(handle, "DEEPSEEK_API_KEY")[0]).strip()


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def call(key: str, messages: list[dict], receipt: Path, max_tokens: int = 7500) -> str:
    conversation = list(messages)
    chunks, calls = [], []
    for chunk_number in range(1, 6):
        body = json.dumps({"model": MODEL, "messages": conversation, "max_tokens": max_tokens,
                           "temperature": 0.1}, ensure_ascii=False).encode("utf-8")
        last = None
        for attempt in range(4):
            try:
                req = urllib.request.Request(
                    os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/") + "/chat/completions",
                    body, {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=1200) as response:
                    data = json.loads(response.read())
                choice = data["choices"][0]
                answer = choice["message"].get("content", "").strip()
                if not answer:
                    raise RuntimeError("empty final answer; rejected")
                chunks.append(answer)
                calls.append({"chunk": chunk_number, "created_at": datetime.now(timezone.utc).isoformat(),
                              "finish_reason": choice.get("finish_reason"), "usage": data.get("usage", {}),
                              "request_sha256": digest(body), "answer": answer})
                receipt.write_text(json.dumps({"model": MODEL, "complete": choice.get("finish_reason") != "length",
                                               "calls": calls}, indent=2, ensure_ascii=False), encoding="utf-8")
                if choice.get("finish_reason") != "length":
                    return "\n\n".join(chunks)
                print(f"  continuation {chunk_number}: output cap reached; preserving and continuing", flush=True)
                conversation += [{"role": "assistant", "content": answer}, {"role": "user", "content":
                    "Continue exactly where you stopped. Complete every remaining assigned gate. Do not repeat earlier material."
                }]
                break
            except Exception as exc:  # noqa: BLE001
                last = exc
                time.sleep(5 * (attempt + 1))
        else:
            raise RuntimeError(f"DeepSeek call failed: {last}")
    raise RuntimeError("stage exceeded five full output chunks; partial receipt preserved")


def main() -> None:
    run = OUT_ROOT / datetime.now().strftime("%Y%m%dT%H%M%S")
    (run / "receipts").mkdir(parents=True)
    method_raw = METHOD.read_bytes()
    manifest = [{"path": str(METHOD), "role": "audit_protocol", "bytes": len(method_raw),
                 "sha256": digest(method_raw)}]
    source_blocks = []
    for index, path in enumerate(SOURCES, 1):
        raw = path.read_bytes()
        manifest.append({"path": str(path), "role": f"master_equation_source_{index}",
                         "bytes": len(raw), "sha256": digest(raw)})
        source_blocks.append(f"\n\n===== MASTER EQUATION SOURCE {index}: {path.name} =====\n"
                             + raw.decode("utf-8", errors="replace"))
    (run / "SOURCE_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    fixed = (PRECEDENCE + "\n\n===== COMPLETE LOWE METHODOLOGY =====\n"
             + method_raw.decode("utf-8", errors="replace") + "".join(source_blocks))
    key = load_key()
    outputs = []
    for number, (name, task) in enumerate(STAGES, 1):
        print(f"[{number}/{len(STAGES)}] {name}", flush=True)
        answer = call(key, [{"role": "system", "content": SYSTEM},
                            {"role": "user", "content": fixed + "\n\n===== ASSIGNED STAGE =====\n" + task}],
                      run / "receipts" / f"{name}.json")
        path = run / f"{name}.md"
        path.write_text(answer + "\n", encoding="utf-8")
        outputs.append(f"\n\n===== {name} =====\n{answer}")
    integration_task = """Integrate the six completed tribunal stages below into one final decision document.
Do not rerun or soften them. Reconcile contradictions explicitly. Required sections: executive verdict; strongest
surviving claim; claim-status ledger; mathematical status; empirical status; correspondence status; theology
status; three-level calibration plan; fatal weaknesses; repair roadmap in dependency order; methodology verdict;
and exact language permitted in public. End with one paragraph answering: What really holds?"""
    print("[7/7] FINAL_INTEGRATED_REPORT", flush=True)
    final = call(key, [{"role": "system", "content": SYSTEM},
                       {"role": "user", "content": integration_task + "".join(outputs)}],
                 run / "receipts" / "07_FINAL_INTEGRATED_REPORT.json", max_tokens=8000)
    (run / "07_FINAL_INTEGRATED_REPORT.md").write_text(final + "\n", encoding="utf-8")
    (run / "RUN_COMPLETE.json").write_text(json.dumps({
        "completed_at": datetime.now(timezone.utc).isoformat(), "model": MODEL,
        "source_mutation": "NONE", "stages": [name for name, _ in STAGES] + ["07_FINAL_INTEGRATED_REPORT"],
    }, indent=2), encoding="utf-8")
    print(f"COMPLETE {run}", flush=True)


if __name__ == "__main__":
    main()
