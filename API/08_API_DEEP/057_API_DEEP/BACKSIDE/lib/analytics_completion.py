"""Local completion hook; failure is recorded separately from successful API outputs."""
from __future__ import annotations

from pathlib import Path
from datetime import datetime, timezone
import sys
import hashlib
import importlib.util

from analytics_packet import assemble_checkpoint, atomic_json
AUTO = object()


def finish_analytics(run: Path, template_dir: Path | None = None, *, handoff_dir=AUTO) -> dict:
    assembled = None
    try:
        if template_dir is None or handoff_dir is AUTO:
            system = next(p / "_system" for p in Path(__file__).resolve().parents if (p / "_system").is_dir())
            if str(system) not in sys.path:
                sys.path.insert(0, str(system))
            from engine.paths import external
            if template_dir is None:
                template_dir = external("analytics_template_dir")
            if handoff_dir is AUTO:
                handoff_dir = external("analytics_handoff_dir")
        result = assemble_checkpoint(run, template_dir)
        assembled = dict(result)
        if handoff_dir is not None:
            spec = importlib.util.spec_from_file_location("paper_handoff_packager", handoff_dir / "BACKSIDE/package.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            content = (run / result["json"]).read_bytes()
            inbox = handoff_dir / "INBOX"
            inbox.mkdir(parents=True, exist_ok=True)
            queued = inbox / (hashlib.sha256(content).hexdigest() + ".json")
            if queued.exists() and queued.read_bytes() != content:
                raise ValueError("Conflicting queued packet; input preserved")
            if not queued.exists():
                with queued.open("xb") as stream:
                    stream.write(content)
            result["handoff"] = module.process_packet(queued, handoff_dir)
    except Exception as exc:
        result = {"status": "failed", "error": f"{type(exc).__name__}: {exc}",
                  "assembly": assembled,
                  "action": "Check analytics_template_dir and analytics_handoff_dir, then rerun locally; no API retry needed."}
    result["attempted_at"] = datetime.now(timezone.utc).isoformat()
    atomic_json(run / "ANALYTICS.status.json", result)
    return result


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--template-dir", type=Path)
    parser.add_argument("--no-handoff", action="store_true", help="Only assemble a local run preview")
    args = parser.parse_args()
    outcome = finish_analytics(args.run, args.template_dir, handoff_dir=None if args.no_handoff else AUTO)
    print(json.dumps(outcome, indent=2, ensure_ascii=False))
    raise SystemExit(0 if outcome["status"] == "complete" else 1)
