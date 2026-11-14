"""One-off, read-only DeepSeek audit and synthesis of the Math Is Moral paper packet.

The source packet is never modified. Every run writes a timestamped folder containing
the SHA-256 source manifest, per-paper audits, raw API receipts, an adversarial corpus
verdict, and a defensive synthesis built only from claims that survived the audit.

Usage:
  python mim_defensibility_2026_11_04.py --inventory-only
  python mim_defensibility_2026_11_04.py
  python mim_defensibility_2026_11_04.py --workers 4 --redo
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

SOURCE_DEFAULT = Path(r"C:\Users\David\Documents\faiththruphysics.com\Arguments\_THE_ARUGMENT\The Pages\_ALL_PAPERS_2026-11-04")
RUNS_DEFAULT = Path(__file__).resolve().parent / "BACKSIDE" / "calls" / "19_MIM_DEFENSIBILITY"
MODEL = "deepseek-chat"
BASE_URL = "https://api.deepseek.com"

SYSTEM = """You are an adversarial philosopher of mathematics, metaethicist, and argument editor.
Your commission is not to make the author sound proven. Break every bridge before preserving it.
Allow SURVIVES as a real result, but never turn analogy, resonance, or theological interpretation
into deduction. Separate formal result, philosophical argument, abductive/cumulative inference,
and Christian interpretation. Steelman naturalist, Platonist, nominalist/fictionalist,
constructivist, evolutionary-debunking, error-theory, and expressivist replies where relevant.
Use only the supplied packet. A source title is not evidence. Preserve source-file provenance."""

CENTRAL_HYPOTHESIS = """Audit the author's actual operation-level hypothesis, not the weaker claim that
mathematics merely resembles morality or that doing mathematics creates a duty to be honest. The proposed
isomorphism is: both mathematical and moral judgment present distinguishable possibilities; a knower/agent
selects or actualizes one; the selection creates a delta between alternatives and the chosen result; logic
binds the selection to a correctness relation; and the result can be evaluated as correct/incorrect. On the
mathematical side this structure is externally visible and tightly constrained; on the moral side the same
operation includes lived agency and consequence. Determine exactly which components really are identical,
isomorphic, analogous, or importantly different. In particular, do not confuse (a) choosing which operation
or answer to perform with (b) the deterministic result of a fixed mathematical operation. Test whether logic
alone supplies normativity, whether correctness is univocal across both domains, and whether the moral delta
contains facts absent from mathematical error. The task is to find the strongest formalizable version of this
same-operation claim and its decisive counterexample, if one exists."""

PAPER_SCHEMA = {
    "paper": "filename",
    "development_status": "FULL_PAPER or OUTLINE",
    "thesis": "best exact reconstruction",
    "indispensable_contribution": "what disappears if this paper disappears",
    "claims": [{
        "claim": "one proposition", "epistemic_class": "FORMAL|PHILOSOPHICAL|CUMULATIVE|ANALOGICAL|THEOLOGICAL|SPECULATIVE",
        "verdict": "SURVIVES|NARROW|FAILS|UNRESOLVED", "reason": "why", "defensible_version": "narrowest surviving form",
        "strongest_objection": "steelman objection", "kill_condition": "what would defeat or seriously weaken it"
    }],
    "argument_chain": [{"from": "premise/result", "to": "conclusion", "bridge_verdict": "SURVIVES|NARROW|FAILS|UNRESOLVED", "missing_warrant": "if any"}],
    "sources_or_results_to_verify": ["named theorem, empirical claim, quotation, or historical assertion"],
    "overall_verdict": "SURVIVES|NARROW|FAILS|UNRESOLVED",
    "confidence": 0.0
}


def load_key() -> str:
    key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not key and sys.platform == "win32":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h:
                key = str(winreg.QueryValueEx(h, "DEEPSEEK_API_KEY")[0]).strip()
        except OSError:
            pass
    return key


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def source_files(root: Path) -> list[Path]:
    return sorted(p for p in root.glob("MIM_*.md") if p.is_file())


def call_api(key: str, messages: list[dict], max_tokens: int, json_mode: bool, temperature: float, receipt: Path) -> str:
    body = {"model": MODEL, "messages": messages, "max_tokens": max_tokens, "temperature": temperature}
    if json_mode:
        body["response_format"] = {"type": "json_object"}
    encoded = json.dumps(body, ensure_ascii=False).encode("utf-8")
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(
                os.environ.get("DEEPSEEK_BASE_URL", BASE_URL).rstrip("/") + "/chat/completions",
                encoded,
                {"Authorization": "Bearer " + key, "Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=900) as response:
                data = json.loads(response.read())
            choice = data["choices"][0]
            finish = choice.get("finish_reason")
            if finish == "length":
                raise RuntimeError("DeepSeek reply hit the output limit; rejected")
            text = choice["message"]["content"]
            if json_mode:
                json.loads(text)
            receipt.parent.mkdir(parents=True, exist_ok=True)
            safe = {
                "created_at": datetime.now(timezone.utc).isoformat(), "model": MODEL,
                "finish_reason": finish, "usage": data.get("usage", {}),
                "request_sha256": hashlib.sha256(encoded).hexdigest(), "response": text,
            }
            receipt.write_text(json.dumps(safe, indent=2, ensure_ascii=False), encoding="utf-8")
            return text
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"DeepSeek failed after four attempts: {last}")


def paper_prompt(path: Path) -> str:
    status = "OUTLINE" if "OUTLINE" in path.name.upper() else "FULL_PAPER"
    return f"""{CENTRAL_HYPOTHESIS}

Audit this {status} as one link in a cumulative argument sometimes called Math Is Moral.
Do not reward ambition. Test the actual entailments. Pay special attention to equivocation between
truth and goodness, mathematical normativity and moral normativity, operation and agency, choice
functions and free will, description and causation, intelligibility and divine mind, corruption and
privation. Return JSON exactly matching this shape (arrays may contain as many entries as needed):
{json.dumps(PAPER_SCHEMA, ensure_ascii=False)}

SOURCE FILE: {path.name}
DEVELOPMENT STATUS: {status}
--- BEGIN SOURCE ---
{path.read_text(encoding="utf-8", errors="replace")}
--- END SOURCE ---"""


def validate_paper(obj: dict, expected: str) -> None:
    required = {"paper", "development_status", "thesis", "claims", "argument_chain", "overall_verdict", "confidence"}
    missing = required - obj.keys()
    if missing:
        raise ValueError(f"{expected}: missing keys {sorted(missing)}")
    if obj["development_status"] not in {"FULL_PAPER", "OUTLINE"}:
        raise ValueError(f"{expected}: invalid development_status")
    for c in obj["claims"]:
        if c.get("verdict") not in {"SURVIVES", "NARROW", "FAILS", "UNRESOLVED"}:
            raise ValueError(f"{expected}: invalid claim verdict")


def audit_one(path: Path, out: Path, key: str, redo: bool) -> tuple[str, str]:
    dest = out / "paper_audits" / f"{path.stem}.json"
    if dest.exists() and not redo:
        validate_paper(json.loads(dest.read_text(encoding="utf-8")), path.name)
        return path.name, "cached"
    text = call_api(key, [{"role": "system", "content": SYSTEM}, {"role": "user", "content": paper_prompt(path)}],
                    7500, True, 0.0, out / "receipts" / f"paper_{path.stem}.json")
    obj = json.loads(text)
    obj["paper"] = path.name
    obj["source_sha256"] = sha256(path)
    validate_paper(obj, path.name)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")
    return path.name, obj["overall_verdict"]


def corpus_prompt(records: list[dict]) -> str:
    return CENTRAL_HYPOTHESIS + "\n\n" + """These are adversarial per-paper audits of one cumulative corpus. Adjudicate the corpus, not the author's confidence.
Return one JSON object with:
- candidate_theses: at least six, ordered strongest-to-boldest; each has thesis, tier
  (FORMAL/PHILOSOPHICAL/CUMULATIVE/CHRISTIAN_INTERPRETATION), verdict (SURVIVES/NARROW/FAILS/UNRESOLVED),
  confidence_0_to_1, what_it_establishes, what_it_does_not_establish, strongest_rival, decisive_reason.
- strongest_defensible_claim: exact wording and why this is the ceiling.
- operation_isomorphism_verdict: define the proposed operation as precisely as possible; map every component math-to-morals;
  identify what is identical, structurally isomorphic, merely analogous, or non-matching; give the strongest counterexample.
- math_is_moral_literal_verdict: verdict, strongest defensible interpretation, and why identity is or is not established.
- cumulative_chain: ordered links with sources, verdict, and repaired wording.
- fatal_bridges: every bridge that must not appear in a final defense.
- live_bridges: surviving links and their scope.
- rival_worldview_test: Platonism, nominalism/fictionalism, constructivism, naturalism, and theistic realism,
  giving what each explains, its cost, and whether this corpus defeats it.
- falsifiers_and_weakeners.
- unresolved_research.
- final_assessment: proven, supported, suggested, and not shown.
Do not call a philosophical premise a proof. Do not infer Christianity merely because reductive naturalism has difficulty.

AUDIT RECORDS:
""" + json.dumps(records, ensure_ascii=False)


def defense_prompt(verdict: dict, records: list[dict], critique: dict | None = None, draft: str | None = None) -> str:
    repair = ""
    if critique is not None and draft is not None:
        repair = f"\nFIRST DRAFT:\n{draft}\n\nRED-TEAM CRITIQUE:\n{json.dumps(critique, ensure_ascii=False)}\n"
    return f"""{CENTRAL_HYPOTHESIS}

Write the best defensible cumulative argument this packet can honestly support. This is a defense under cross-examination,
not a victory speech. Use only SURVIVES claims and explicitly narrowed NARROW claims. Exclude failed bridges. The title must not claim
more than the conclusion. State the strongest defensible claim in the introduction. Distinguish demonstration from interpretation.
Include: argument map; strongest rival explanations; what 'Math Is Moral' can defensibly mean and cannot mean; objections and answers;
Christian interpretation as a labeled abductive/theological layer; kill conditions; unresolved work; final compact claim.
Cite source filenames in parentheses. Treat outlines as proposals, not completed support. Use direct prose and no invented quotations.
Aim for 3,000-4,000 words. Do not say 'proven' unless the verdict explicitly supports it.

CORPUS VERDICT:
{json.dumps(verdict, ensure_ascii=False)}

PAPER AUDITS:
{json.dumps(records, ensure_ascii=False)}
{repair}"""


def critique_prompt(verdict: dict, draft: str) -> str:
    return f"""Red-team this proposed defense against the adjudicated ceiling. Return JSON with overclaims, hidden premises,
equivocations, strongest unanswered objection, source-provenance problems, outline-dependence, required repairs, and publishability
(SURVIVES/NARROW/FAILS/UNRESOLVED). Quote only short phrases from the draft when locating a problem.

VERDICT: {json.dumps(verdict, ensure_ascii=False)}
DRAFT:\n{draft}"""


def write_manifest(root: Path, files: list[Path], out: Path) -> list[dict]:
    rows = [{"source_path": str(p), "source_sha256": sha256(p), "bytes": p.stat().st_size,
             "development_status": "OUTLINE" if "OUTLINE" in p.name.upper() else "FULL_PAPER"} for p in files]
    out.mkdir(parents=True, exist_ok=True)
    with (out / "SOURCE_MANIFEST.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (out / "RUN_METADATA.json").write_text(json.dumps({
        "created_at": datetime.now(timezone.utc).isoformat(), "source_root": str(root), "model": MODEL,
        "source_count": len(rows), "full_papers": sum(r["development_status"] == "FULL_PAPER" for r in rows),
        "outlines": sum(r["development_status"] == "OUTLINE" for r in rows),
        "source_bytes": sum(r["bytes"] for r in rows), "source_mutation": "NONE; read-only",
    }, indent=2), encoding="utf-8")
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, default=SOURCE_DEFAULT)
    ap.add_argument("--runs", type=Path, default=RUNS_DEFAULT)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--redo", action="store_true")
    ap.add_argument("--inventory-only", action="store_true")
    args = ap.parse_args()
    files = source_files(args.source)
    if not files:
        print(f"No MIM_*.md files found in {args.source}", file=sys.stderr); return 2
    run_id = datetime.now().strftime("%Y%m%dT%H%M%S")
    out = args.runs / run_id
    write_manifest(args.source, files, out)
    print(f"Inventory: {len(files)} sources -> {out}", flush=True)
    if args.inventory_only:
        return 0
    key = load_key()
    if not key:
        print("DEEPSEEK_API_KEY was not found", file=sys.stderr); return 2
    print(f"Auditing {len(files)} papers with {args.workers} workers", flush=True)
    failures = []
    with ThreadPoolExecutor(max_workers=max(1, min(args.workers, 8))) as pool:
        jobs = {pool.submit(audit_one, p, out, key, args.redo): p for p in files}
        for future in as_completed(jobs):
            try:
                name, status = future.result(); print(f"  {status:10} {name}", flush=True)
            except Exception as exc:  # noqa: BLE001
                failures.append((jobs[future].name, str(exc))); print(f"  FAILED     {jobs[future].name}: {exc}", flush=True)
    if failures:
        (out / "FAILURES.json").write_text(json.dumps(failures, indent=2), encoding="utf-8")
        print("Per-paper audit incomplete; corpus synthesis not run.", file=sys.stderr); return 1
    records = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((out / "paper_audits").glob("*.json"))]
    verdict_text = call_api(key, [{"role": "system", "content": SYSTEM}, {"role": "user", "content": corpus_prompt(records)}],
                            8000, True, 0.0, out / "receipts" / "corpus_verdict.json")
    verdict = json.loads(verdict_text)
    (out / "01_CORPUS_DEFENSIBILITY_VERDICT.json").write_text(json.dumps(verdict, indent=2, ensure_ascii=False), encoding="utf-8")
    draft = call_api(key, [{"role": "system", "content": SYSTEM}, {"role": "user", "content": defense_prompt(verdict, records)}],
                     8000, False, 0.2, out / "receipts" / "defense_draft.json")
    (out / "02_DEFENSIVE_SYNTHESIS_DRAFT.md").write_text(draft + "\n", encoding="utf-8")
    critique_text = call_api(key, [{"role": "system", "content": SYSTEM}, {"role": "user", "content": critique_prompt(verdict, draft)}],
                             6000, True, 0.0, out / "receipts" / "red_team.json")
    critique = json.loads(critique_text)
    (out / "03_RED_TEAM_AUDIT.json").write_text(json.dumps(critique, indent=2, ensure_ascii=False), encoding="utf-8")
    final = call_api(key, [{"role": "system", "content": SYSTEM}, {"role": "user", "content": defense_prompt(verdict, records, critique, draft)}],
                     8000, False, 0.1, out / "receipts" / "defense_final.json")
    (out / "04_BEST_DEFENSIBLE_SYNTHESIS.md").write_text(final + "\n", encoding="utf-8")
    print(f"Complete: {out}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
