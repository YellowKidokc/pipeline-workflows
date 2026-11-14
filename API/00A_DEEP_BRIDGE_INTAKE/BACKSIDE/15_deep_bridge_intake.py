"""Source-preserving bridge-factor intake through the shared pipeline engine."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "_system").is_dir()) / "_system"))
from engine.output import markdown_to_html, page  # noqa: E402
from engine.station import Context, ItemResult, Station  # noqa: E402

LABEL = "15_DEEP_BRIDGE_INTAKE"
HERE = Path(__file__).resolve().parent
ALLOWED = {"PROPOSED", "WEAK", "OPEN", "REJECT"}


def validate(data):
    if not isinstance(data, dict):
        return ["response is not a JSON object"]
    errors = []
    for key in ("mathematical_operator", "hard_boundary", "moral_destination", "person_at_seam"):
        if not isinstance(data.get(key), str):
            errors.append(f"{key} must be a string")
    factors = data.get("bridge_factors")
    if not isinstance(factors, list) or not 1 <= len(factors) <= 5:
        errors.append("bridge_factors must contain one to five entries")
    else:
        required = ("source_structure", "destination_claim", "correspondence", "source_evidence", "limits", "strongest_counterreading", "status")
        for i, factor in enumerate(factors, 1):
            if not isinstance(factor, dict):
                errors.append(f"bridge factor {i} is not an object")
                continue
            missing = [k for k in required if not isinstance(factor.get(k), str) or not factor[k].strip()]
            if missing:
                errors.append(f"bridge factor {i} missing: {', '.join(missing)}")
            if factor.get("status") not in ALLOWED:
                errors.append(f"bridge factor {i} has invalid status")
    for key in ("open_questions", "overreach_risks"):
        if not isinstance(data.get(key), list):
            errors.append(f"{key} must be a list")
    return errors


def main() -> int:
    station = Station(LABEL, prompt_files=["PROMPT.md"])
    items = station.items()
    if station.args.dry_run or not items:
        return station.run(lambda ctx: None, items)
    instructions = (HERE / "PROMPT.md").read_text(encoding="utf-8")

    def process(ctx: Context):
        identity = {k: ctx.item.meta.get(k) for k in ("root_uuid", "short_uuid") if ctx.item.meta.get(k)}
        prompt = instructions + "\n\nEXISTING IDENTITY (read-only):\n" + json.dumps(identity or {"status": "MISSING"}) + "\n\nSOURCE PAPER:\n" + ctx.text
        data = ctx.cached("bridge_factor_intake", lambda: ctx.call_json("bridge_factor_intake", prompt, temperature=0.1))
        errors = validate(data)
        if errors:
            ctx.errors.extend(errors)
            return None
        result = {
            "review_status": "PROPOSED_REVIEW",
            "identity": identity or {"status": "MISSING_REQUIRES_SHARED_REGISTRY"},
            "source_hash": ctx.item.source_hash,
            **data,
        }
        lines = [f"# Deep bridge intake: {ctx.item.title}", "", "**Status:** PROPOSED_REVIEW", "", f"**Identity:** `{json.dumps(result['identity'])}`", "", f"## Operator\n\n{data['mathematical_operator']}", f"## Hard boundary\n\n{data['hard_boundary']}", f"## Moral destination\n\n{data['moral_destination']}", "## Bridge factors"]
        rows = []
        for i, factor in enumerate(data["bridge_factors"], 1):
            lines.extend(["", f"### {i}. {factor['status']}", "", factor["correspondence"], "", f"- Source: {factor['source_structure']}", f"- Destination: {factor['destination_claim']}", f"- Evidence: {factor['source_evidence']}", f"- Limits: {factor['limits']}", f"- Counterreading: {factor['strongest_counterreading']}"])
            rows.append({"paper_id": ctx.item.id, "source_hash": ctx.item.source_hash, "factor": i, **factor})
        md = "\n".join(lines) + "\n"
        return ItemResult(result, page("Deep bridge intake", markdown_to_html(md)), {"bridge_factors": rows}, md)

    return station.run(process, items)


if __name__ == "__main__":
    raise SystemExit(main())
