"""Apply a vault-transfer-plan/1 move plan — ONLY the items David marked "APPROVED".

    python apply_move_plan.py <move_plan.json>            dry run: shows exactly what would move
    python apply_move_plan.py <move_plan.json> --apply    moves the APPROVED items

Rules:
  - Items with status PD (pending David) or anything else are never touched.
  - Same-volume rename only; never copies-then-deletes, never overwrites. A destination that already exists is skipped.
  - Every run with --apply writes, next to the plan: a receipt (what moved, what was skipped, why) and an UNDO plan
    in the same format, with every reversed move already APPROVED, so `apply_move_plan.py <undo> --apply` puts it back.
  - Moved items get status "DONE" in the plan; skipped ones get "SKIPPED: <reason>".
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    plan_path = Path(sys.argv[1])
    apply = "--apply" in sys.argv
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    approved = [it for it in plan["items"] if it.get("status") == "APPROVED"]
    pending = sum(1 for it in plan["items"] if it.get("status") == "PD")
    print(f"{plan_path.name}: {len(plan['items'])} items | APPROVED {len(approved)} | still PD {pending}")
    if not approved:
        print("Nothing approved. Change PD to APPROVED in the plan for the moves you want.")
        return 0
    # PREFLIGHT (refuse the whole run, move nothing): duplicate targets and lost-UNC-prefix paths
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from path_guard import check as guard, PathGuardError
    targets = [str(it["proposed_destination"]).lower() for it in approved]
    dupes = sorted({t for t in targets if targets.count(t) > 1})
    if dupes:
        print(f"REFUSED: {len(dupes)} destinations are targeted by more than one item, e.g. {dupes[0]}")
        return 2
    try:
        for it in approved:
            guard(it["proposed_destination"])
            guard(it["source_path"])
    except PathGuardError as exc:
        print(f"REFUSED: {exc}")
        return 2
    moved, skipped, undo = [], [], []
    for it in approved:
        src, dst = Path(it["source_path"]), Path(it["proposed_destination"])
        if not src.exists():
            reason = "source no longer exists"
        elif dst.exists():
            reason = "destination already exists (never overwrite)"
        elif src.drive.lower() != dst.drive.lower():
            reason = "different drive (rename only)"
        else:
            reason = ""
        if reason:
            skipped.append((it, reason))
            print(f"  SKIP  {src.name}: {reason}")
            continue
        print(f"  {'MOVE' if apply else 'would move'}  {src}  ->  {dst}")
        if apply:
            try:
                dst.parent.mkdir(parents=True, exist_ok=True)
                os.rename(src, dst)
            except OSError as exc:
                skipped.append((it, f"rename failed: {exc}"))
                print(f"  SKIP  {src.name}: rename failed: {exc}")
                continue
            moved.append(it)
            undo.append({"source_path": str(dst), "proposed_destination": str(src), "status": "APPROVED",
                         "reason": f"undo of {plan_path.name}"})
    if not apply:
        print("Dry run. Add --apply to move the APPROVED items.")
        return 0
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    for it in moved:
        it["status"] = "DONE"
    for it, reason in skipped:
        it["status"] = f"SKIPPED: {reason}"
    plan_path.write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
    (plan_path.parent / f"UNDO_{stamp}.json").write_text(json.dumps(
        {"schema": "vault-transfer-plan/1", "created_at": datetime.now(timezone.utc).isoformat(),
         "source_root": plan.get("source_root", ""), "items": undo}, indent=2, ensure_ascii=False), encoding="utf-8")
    (plan_path.parent / f"RECEIPT_{stamp}.json").write_text(json.dumps(
        {"moved": [{"from": i["source_path"], "to": i["proposed_destination"]} for i in moved],
         "skipped": [{"from": i["source_path"], "reason": r} for i, r in skipped]}, indent=2, ensure_ascii=False),
        encoding="utf-8")
    print(f"moved {len(moved)}, skipped {len(skipped)}. Undo plan: UNDO_{stamp}.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
