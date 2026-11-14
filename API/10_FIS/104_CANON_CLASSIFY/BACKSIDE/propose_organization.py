"""ONE model call: propose an organization for a big folder from its folder_profile.py profile.

Proposes only. Writes OUTBOX/_proposals/<folder>_<stamp>/:
  PROPOSAL.md       readable proposal (target structure, every move with reason and confidence, splits, duplicates)
  move_plan.json    vault-transfer-plan/1 (the _FOLDER_SNAPSHOT.html format); every item status "PD" (pending David)
Nothing moves. apply_move_plan.py moves only items David changes to "APPROVED".

    python propose_organization.py <profile.json>
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SYSTEM_DIR = next(p for p in Path(__file__).resolve().parents if (p / "_system").is_dir()) / "_system"
sys.path.insert(0, str(SYSTEM_DIR))
from engine import llm  # noqa: E402

FRONT = Path(__file__).resolve().parents[1]
CAMPUS = Path(r"C:\Users\David\Documents\faiththruphysics.com\_FaiththruPhysics")
ALLOWED = ("40_VAULTS/41_WORKBENCH", "40_VAULTS/42_PROTOCANON", "40_VAULTS/43_CLAIMS_AND_PROOFS",
           "40_VAULTS/44_MASTER_EQUATION", "40_VAULTS/45_CROSS_DOMAIN", "40_VAULTS/46_FRAMEWORKS",
           "40_VAULTS/47_FAITH_THROUGH_PHYSICS", "40_VAULTS/48_PRODUCTION", "40_VAULTS/49_SOCIAL_MEDIA",
           "10_MEDIA", "20_SYSTEM", "30_SUPPORT", "60_DATA", "90_ARCHIVE")

SYSTEM = """You are organizing David Lowe's research workbench (Theophysics / Faith Through Physics). You see a
FOLDER-LEVEL profile: each top-level folder's file count, size, type mix, largest subfolders, and sample note titles,
plus the loose files. Propose the best organization. Return only JSON.

Where things may go (destinations are paths under the campus root; use ONLY these prefixes):
- 40_VAULTS/41_WORKBENCH/<subfolder>  active drafts, in-progress work (you may propose new subfolders here)
- 40_VAULTS/42_PROTOCANON            axioms, canon candidates, blue pages
- 40_VAULTS/43_CLAIMS_AND_PROOFS     hypotheses, falsifiability, evidence, protocols
- 40_VAULTS/44_MASTER_EQUATION       laws, equations, math, Lean proofs, theorems
- 40_VAULTS/45_CROSS_DOMAIN          cross-domain isomorphisms, coherence bridges, moral decline analysis
- 40_VAULTS/46_FRAMEWORKS            domain frameworks (consciousness, Trinity, God, psychology, apologetics)
- 40_VAULTS/47_FAITH_THROUGH_PHYSICS readable papers, article series, manuscripts
- 40_VAULTS/48_PRODUCTION            built HTML, site assets, production pipeline
- 40_VAULTS/49_SOCIAL_MEDIA          TikTok, short form, social research
- 10_MEDIA (audio/video), 20_SYSTEM (AI ops, tools, infrastructure), 30_SUPPORT (reference library),
  60_DATA (datasets), 90_ARCHIVE (dead ends, old versions, superseded snapshots)
Do NOT use 12_CANONIZATION. Do not rename folders: a move keeps the folder name and goes INSIDE the destination.

Principles: active work stays in the workbench, grouped so David can find it; finished or clearly-typed material
goes to its vault; superseded copies and import leftovers go to 90_ARCHIVE; when a folder is mixed, say so in
splits_needed instead of guessing. Prefer few, obvious groups over many clever ones. Confidence must be honest.

JSON shape:
{"summary": "3-5 sentences on what this workbench actually holds and the organizing idea",
 "target_structure": [{"path": "40_VAULTS/41_WORKBENCH/SERIES", "purpose": "..."}],
 "moves": [{"source": "<exact folder or loose file name>", "destination": "<prefix path>/<optional subfolder>",
            "action": "move|keep", "reason": "...", "confidence": 0.0}],
 "splits_needed": [{"source": "...", "why": "..."}],
 "duplicates_suspected": [{"sources": ["...", "..."], "why": "..."}],
 "first_steps": ["the three safest moves to make first"]}
Give a move or keep for EVERY top-level folder. Loose files: group them by destination with one entry per file."""


def main() -> int:
    prof_path = Path(sys.argv[1])
    profile = json.loads(prof_path.read_text(encoding="utf-8"))
    root = Path(profile["root"])
    # Two calls keep each answer under the output cap: folders (with the structure), then loose files.
    folders_only = {**profile, "loose_files": f"{len(profile['loose_files'])} loose files handled in a second call"}
    answer, result = llm.call_json(
        [{"role": "system", "content": SYSTEM + "\nKeep every reason under 20 words."},
         {"role": "user", "content": "PROFILE (folders):\n" + json.dumps(folders_only, ensure_ascii=False)}],
        temperature=0.2, max_tokens=8000, task="104:propose_organization", station="104_CANON_CLASSIFY")
    if isinstance(answer, dict) and profile["loose_files"]:
        structure = json.dumps(answer.get("target_structure", []), ensure_ascii=False)
        loose, r2 = llm.call_json(
            [{"role": "system", "content": SYSTEM + "\nThis call is ONLY the loose files. Use the target structure "
              "already proposed. Return {\"moves\": [...]} with reasons under 12 words."},
             {"role": "user", "content": "TARGET STRUCTURE:\n" + structure + "\n\nLOOSE FILES:\n"
              + json.dumps(profile["loose_files"], ensure_ascii=False)}],
            temperature=0.2, max_tokens=8000, task="104:propose_organization_loose", station="104_CANON_CLASSIFY")
        if isinstance(loose, dict):
            answer.setdefault("moves", []).extend(loose.get("moves", []))
        result.prompt_tokens += r2.prompt_tokens
        result.completion_tokens += r2.completion_tokens
        if not r2.ok:
            answer.setdefault("splits_needed", []).append({"source": "(loose files)",
                                                           "why": f"second call failed: {r2.error}"})
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = FRONT / "OUTBOX" / "_proposals" / f"{root.name}_{stamp}"
    out.mkdir(parents=True, exist_ok=True)
    (out / "receipt.json").write_text(json.dumps(llm.receipt(result, profile=str(prof_path)), indent=1), encoding="utf-8")
    if not isinstance(answer, dict):
        print(f"model call failed: {result.error}")
        return 1
    (out / "proposal_raw.json").write_text(json.dumps(answer, indent=1, ensure_ascii=False), encoding="utf-8")

    names = {f["folder"] for f in profile["folders"]} | {f["file"] for f in profile["loose_files"]}
    items, problems = [], []
    for m in answer.get("moves", []):
        src, dest = str(m.get("source", "")).strip(), str(m.get("destination", "")).strip().replace("\\", "/")
        if src not in names:
            problems.append(f"unknown source: {src}")
            continue
        if m.get("action") == "keep" or not dest:
            continue
        if not dest.startswith(ALLOWED) or "12_CANONIZATION" in dest:
            problems.append(f"destination not allowed: {src} -> {dest}")
            continue
        src_abs, dest_dir = root / src, CAMPUS / dest
        if src_abs.parent == dest_dir:
            continue
        items.append({"source_path": str(src_abs), "proposed_destination": str(dest_dir / src), "status": "PD",
                      "reason": m.get("reason", ""), "confidence": m.get("confidence", 0)})
    plan = {"schema": "vault-transfer-plan/1", "created_at": datetime.now(timezone.utc).isoformat(),
            "source_root": str(root), "proposed_by": f"104 propose_organization ({result.provider}:{result.model})",
            "how_to_approve": "Change an item's status from PD to APPROVED, then run apply_move_plan.py (dry run first).",
            "items": items}
    (out / "move_plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")

    covered = {m.get("source") for m in answer.get("moves", [])}
    missing = sorted(f["folder"] for f in profile["folders"] if f["folder"] not in covered)
    L = [f"# Organization proposal — `{root.name}`", "",
         f"*Proposed by {result.provider}:{result.model} from a folder-level profile ({profile['totals']['files']:,} files). "
         f"{result.tokens:,} tokens. Nothing has moved.*", "", "## The idea", "", answer.get("summary", ""), "",
         "## Proposed structure", ""]
    L += [f"- `{t.get('path')}` — {t.get('purpose', '')}" for t in answer.get("target_structure", [])]
    L += ["", f"## Moves ({len(items)} proposed, every one `PD` = pending David)", "",
          "| From | To | Conf. | Why |", "|---|---|---|---|"]
    for it in sorted(items, key=lambda x: -float(x["confidence"] or 0)):
        L.append(f"| {Path(it['source_path']).name} | {str(Path(it['proposed_destination']).parent.relative_to(CAMPUS))} "
                 f"| {float(it['confidence'] or 0):.2f} | {it['reason'][:120]} |")
    keeps = [m for m in answer.get("moves", []) if m.get("action") == "keep"]
    if keeps:
        L += ["", "## Stays where it is", ""] + [f"- `{m['source']}` — {m.get('reason', '')}" for m in keeps]
    for key, title in (("splits_needed", "Mixed folders that need splitting (not moved as a unit)"),
                       ("duplicates_suspected", "Suspected duplicates")):
        if answer.get(key):
            L += ["", f"## {title}", ""]
            for s in answer[key]:
                L.append(f"- `{s.get('source') or ', '.join(s.get('sources', []))}` — {s.get('why', '')}")
    if answer.get("first_steps"):
        L += ["", "## Safest first steps", ""] + [f"{i}. {s}" for i, s in enumerate(answer["first_steps"], 1)]
    if problems or missing:
        L += ["", "## Checks", ""] + [f"- {p}" for p in problems] + [f"- no answer for folder: `{m}`" for m in missing]
    L += ["", "## How to use this", "",
          "1. Read the table. 2. In `move_plan.json`, change `PD` to `APPROVED` for the moves you want.",
          "3. Run `python apply_move_plan.py <move_plan.json>` (dry run), then add `--apply`.",
          "Every applied move is logged with an undo plan."]
    (out / "PROPOSAL.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {out}  ({len(items)} proposed moves, {len(problems)} rejected, {len(missing)} folders unanswered)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
