"""One-off DeepSeek job: build the best Landauer Boundary paper from the full crew packet.

Call A writes the paper from every crew section, addendum and correction (input/ combined packet).
Call B is a BUILD pass on that paper: strengthen it, do not tear it down.
Sources are read-only. Every call leaves a hash-linked receipt in receipts/.
Copies of the source papers live in input/; the originals stay in D:/GitHub/AI-CREW/PAPERS/LANDAUER_BOUNDARY/.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACKET = HERE / "input" / "LANDAUER_BOUNDARY_COMBINED_2026-11-06.md"
OUT = HERE / "output"
RECEIPTS = HERE / "receipts"
MODEL = os.environ.get("LANDAUER_MODEL", "deepseek-chat")

SYSTEM = """You are the lead author assembling a research paper from a crew of AI collaborators (Claude/Fable,
Opus, Codex, Gemini) working with David Lowe (POF 2828) on the Theophysics framework. Your register is BUILD:
make the strongest true paper the material supports. You are not a hostile reviewer in this job.

Rules you keep while building:
- Use the crew's LATEST corrected position wherever an earlier section was corrected. The packet is in time order;
  later files correct earlier ones. Do not resurrect claims the crew retired (say once, briefly, that they were retired).
- Keep the Book Zero grades on load-bearing claims: VERIFIED, TESTED, DERIVED, MAPPED, BRIDGE, OPEN.
  Keep the firewall: correspondence is not identity unless demonstrated; a failed physical bridge does not
  collapse the theology.
- Never invent measurements, citations, theorems, or compilation receipts. Only LedgerSettlement.lean was
  compiled; say so and do not claim more Lean than that.
- Where the crew disagreed and did not resolve it, show both positions in one or two sentences and move on.
- It may be a little uneven. Finished and honest beats polished and inflated."""

PAPER_TASK = """Write the best single paper this whole packet supports.

What the crew converged on (use this as the spine, verify every point against the packet, and build on it):
1. Theology of dependence (Augustine, Aquinas primary/secondary causation, Athanasius, Maximus): created order is
   real and continuously dependent; divine action is non-competitive with physical causes.
2. The corrected thermodynamic asymmetry: corruption is downhill/free (Szilard); erasing distinctions costs at
   least kT ln 2 (Landauer, Berut 2012); correction costs free energy (Hopfield). The original slogan "Landauer
   applies only to closed systems / grace is Landauer-free" is retired (KC-3 met; C vs O vocabulary).
3. Redemption as provenance-preserving settlement, not erasure (Codex): history kept, liability cleared, receipt
   kept. The Lean results (wipe/waive lossy, settle injective, finite memory forces erasure) and the
   memory/omniscience + non-imputation reading (zakar).
4. Free will as test/disclosure/formation (Deut 13:3, Ramban), with the quantum-measurement analogy repaired or
   narrowed per the crew, the underdetermination firewall (signs do not authenticate source/authority), and the
   heaven-as-stable-outcome point.
5. The isomorphic-event search: the criteria repair (3'/5'), QEC with an external log-keeping controller as the
   structural witness, Sun-Earth as the large-scale witness with the missing-sink lesson, the Past Hypothesis as
   the boundary condition (BRIDGE), one-way prediction honesty, and any other candidates the crew proposed
   (exchange cooling, ancilla injection) weighed fairly.
6. Incarnation, cross and resurrection as theology; the Shroud/ENEA material as a conditional appendix (energy
   ~0.3-0.8 MJ, 34 TW is a scaling figure, single-pulse question open), never as a receipt of resurrection.
7. Kill conditions: collect the live ones from every file into one table with status.

Required structure (adapt titles if the material demands it):
- Title (decide the best honest title; the crew suggested the Landauer boundary is "where Landauer stops
  applying" and "Thermodynamics of Repair"), abstract (200-300 words), one-paragraph statement of what the
  paper does NOT claim.
- Numbered sections covering 1-6 above, each ending with a short "Grade" line.
- A kill-condition table; a "what was retired and why" table (short); an open-work list with owners if named.
- Appendix A: the Lean statements in prose plus the exact theorem names. Appendix B: Shroud/ENEA conditional
  analogue. References: only works the crew actually cited, flagged "verify" where the crew flagged it.

Write the full paper now. Markdown. Aim for depth: this is the canonical assembly of a full day's work."""

BUILD_TASK = """Here is the assembled paper. Do a BUILD pass, not a teardown.
The project cannot be finished if it is broken again now. Your job is to make it stand up better.

Return, in Markdown:
1. The five places where the paper is strongest, and how to make each one stronger still (concrete text or
   derivations, not advice).
2. The five weakest load-bearing joints, and for each one a BUILD repair: a narrower claim that still carries the
   weight, a missing definition, a derivation sketch, or the exact evidence that would carry it. Do not just
   downgrade; show what would let it stand.
3. Three new results the material is close to but has not stated: write each as a claim with a grade, a short
   argument, and a kill condition.
4. A revised abstract (200-300 words) incorporating 1-3.
5. The next three build tasks, small enough for one AI each, with a definition of done.
Do not invent citations, measurements, or proofs. Keep the Book Zero grades."""


def load_key() -> str:
    value = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if value:
        return value
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as handle:
        return str(winreg.QueryValueEx(handle, "DEEPSEEK_API_KEY")[0]).strip()


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def call(key: str, messages: list[dict], receipt: Path, max_tokens: int = 8000, max_chunks: int = 4) -> str:
    """One logical call; continues automatically when the output cap is hit."""
    conversation = list(messages)
    chunks, calls = [], []
    for chunk_number in range(1, max_chunks + 1):
        body = json.dumps({"model": MODEL, "messages": conversation, "max_tokens": max_tokens,
                           "temperature": 0.3}, ensure_ascii=False).encode("utf-8")
        last = None
        for attempt in range(4):
            try:
                req = urllib.request.Request(
                    os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/") + "/chat/completions",
                    body, {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=1800) as response:
                    data = json.loads(response.read())
                choice = data["choices"][0]
                answer = choice["message"].get("content", "").strip()
                if not answer:
                    raise RuntimeError("empty answer")
                chunks.append(answer)
                calls.append({"chunk": chunk_number, "created_at": datetime.now(timezone.utc).isoformat(),
                              "finish_reason": choice.get("finish_reason"), "usage": data.get("usage", {}),
                              "request_sha256": digest(body)})
                receipt.write_text(json.dumps({"model": MODEL, "complete": choice.get("finish_reason") != "length",
                                               "calls": calls}, indent=2), encoding="utf-8")
                print(f"  chunk {chunk_number}: finish={choice.get('finish_reason')} usage={data.get('usage', {})}",
                      flush=True)
                if choice.get("finish_reason") != "length":
                    return "\n\n".join(chunks)
                conversation += [{"role": "assistant", "content": answer}, {"role": "user", "content":
                                  "Continue exactly where you stopped. Do not repeat earlier material."}]
                break
            except Exception as exc:  # noqa: BLE001
                last = exc
                print(f"  attempt {attempt + 1} failed: {exc}", flush=True)
                time.sleep(10 * (attempt + 1))
        else:
            raise RuntimeError(f"DeepSeek call failed: {last}")
    print("  WARNING: reached chunk limit; output may be cut short", flush=True)
    return "\n\n".join(chunks)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    RECEIPTS.mkdir(exist_ok=True)
    packet = PACKET.read_text(encoding="utf-8")
    print(f"packet {PACKET.name}: {len(packet):,} chars, sha256 {digest(packet.encode())[:16]}", flush=True)
    if "--dry-run" in sys.argv:
        print("dry run: nothing sent")
        return
    key = load_key()
    stamp = datetime.now().strftime("%Y%m%d_%H%M")

    paper_path = OUT / f"LANDAUER_BEST_PAPER_DEEPSEEK_{stamp}.md"
    print("CALL A: writing the paper", flush=True)
    paper = call(key, [{"role": "system", "content": SYSTEM},
                       {"role": "user", "content": PAPER_TASK + "\n\n=== FULL CREW PACKET ===\n\n" + packet}],
                 RECEIPTS / f"A_paper_{stamp}.json")
    paper_path.write_text(paper, encoding="utf-8")
    print(f"  wrote {paper_path.name} ({len(paper):,} chars)", flush=True)

    build_path = OUT / f"LANDAUER_BUILD_PASS_DEEPSEEK_{stamp}.md"
    print("CALL B: build pass", flush=True)
    build = call(key, [{"role": "system", "content": SYSTEM},
                       {"role": "user", "content": BUILD_TASK + "\n\n=== THE PAPER ===\n\n" + paper}],
                 RECEIPTS / f"B_build_{stamp}.json")
    build_path.write_text(build, encoding="utf-8")
    print(f"  wrote {build_path.name} ({len(build):,} chars)", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
