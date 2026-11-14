"""Adapt a saved API Deep run into the individual-paper HTML contract. No API calls.

python analytics_packet.py RUN --out NEW_DIRECTORY --template-dir PAPER_ANALYTICS
"""
from __future__ import annotations

import argparse
import hashlib
import html
import importlib.util
import json
import math
import os
import tempfile
import uuid
from pathlib import Path

import reports

VERSION = "api-deep-adapter/1"


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def numeric(value):
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) else None


def metric(mid, label, value, origin="computed", maximum=None, definition=""):
    value = numeric(value)
    if maximum and value is not None and not 0 <= value <= maximum:
        value = None
    return {"id": mid, "label": label, "value": value, "origin": origin if value is not None else "unavailable",
            "maximum": maximum, "definition": definition}


def build_packet(run: Path):
    run = run.resolve()
    receipt = read(run / "API_DEEP.run.json")
    bundle = read(run / "API_DEEP.json")
    sha = receipt["source_sha256"]
    files = {"API_DEEP.json": digest(run / "API_DEEP.json")}
    data = {}
    parse_errors = {}
    names = ("atoms", "axiom_nodes", "fruits", "fruits_sentences", "lean4", "master_equation", "coherence", "love_truth", "stories")
    for name in names:
        path = run / f"{name}.json"
        if path.is_file():
            files[path.name] = digest(path)
            try:
                value = read(path)
                if value is not None and not isinstance(value, dict):
                    raise ValueError("Expected an object or null")
                data[name] = value
            except (ValueError, OSError) as exc:
                parse_errors[name] = str(exc)
                data[name] = None
        else:
            data[name] = None
    calls = receipt.get("calls", [])
    errors = {**receipt.get("errors", {}), **parse_errors}
    issues = []
    sections = {}

    def section(key, dependencies, summary):
        failed = [name for name in dependencies if name in errors or any(c.get("error") and c.get("name", "").startswith(name) for c in calls)]
        missing = [name for name in dependencies if data.get(name) is None]
        status = "failed" if failed else "missing" if missing else "complete"
        recs = []
        for name in dependencies:
            if data.get(name) is None:
                continue
            matched = [c for c in calls if c.get("name") == name or c.get("name", "").startswith(name + "_")]
            recs.append({"station": receipt.get("station", "57_API_DEEP") + "/" + name,
                         "run_id": run.name, "source_sha256": sha,
                         "prompt_version": ";".join(c["prompt_sha256"] for c in matched if c.get("prompt_sha256")) or "UNRECORDED",
                         "template_version": VERSION, "output_sha256": files[name + ".json"],
                         "output_file": name + ".json", "provider": receipt.get("provider"), "model": receipt.get("model"),
                         "finished_at": receipt.get("finished_at"), "legacy_calls": matched,
                         "receipt_sha256": digest(run / "API_DEEP.run.json"),
                         "warrant": "Saved run metadata and current output-byte hash; not independent substantive verification"})
        result = {"status": status, "summary": summary, "metrics": [], "items": [], "findings": [], "receipts": recs}
        if failed or missing:
            result["reason"] = "; ".join((["Failed: " + ", ".join(failed)] if failed else []) + (["Missing: " + ", ".join(missing)] if missing else []))
        sections[key] = result
        return result

    overview = section("overview", ["atoms", "fruits_sentences", "love_truth"],
                       "Counts are computed from saved output objects. Historical model assessments remain separate from those counts.")
    atoms = (data["atoms"] or {}).get("atoms", [])
    sentences = (data["fruits_sentences"] or {}).get("sentences", [])
    summary = (data["fruits_sentences"] or {}).get("summary", {})
    overview["metrics"] = [metric("atom-count", "Extracted atoms", len(atoms) if data["atoms"] is not None else None),
                           metric("sentence-rows", "Sentence rows", len(sentences) if data["fruits_sentences"] is not None else None),
                           metric("scored-sentences", "Reported scored sentences", summary.get("scored"), "ai_proposed", definition="Saved summary; not independently recomputed by this adapter."),
                           metric("call-errors", "Recorded call errors", len(errors))]
    original = Path(receipt.get("source", ""))
    source_verification = "Original source path unavailable; source hash is taken from the saved run receipt."
    if original.is_file():
        # The legacy runner hashes decoded UTF-8 text, not necessarily raw bytes.
        actual = hashlib.sha256(original.read_text(encoding="utf-8", errors="replace").encode("utf-8")).hexdigest()
        source_verification = "Current source text matches the saved run hash." if actual == sha else "Current source differs from this historical run."
        verified_source = actual == sha
    else:
        verified_source = False
    overview["items"].append({"title": "Source identity", "text": source_verification + " Path recorded: " + str(original)})
    if not verified_source:
        overview["findings"].append({"title": "Historical source identity requires confirmation", "detail": source_verification,
                                     "status": "open", "blocking": True})

    eq = section("equation", ["master_equation"], "Two saved Master Equation readings and their agreement are retained. A fit is a mapping assessment, not proof of identity.")
    me = data["master_equation"] or {}
    slots = me.get("slots", [])
    eq["metrics"] = [metric("slots-recorded", "Slots recorded", len(slots) if data["master_equation"] is not None else None),
                     metric("slots-agreed-direct", "Direct in both readings", sum(s.get("fit_1") == s.get("fit_2") == "direct" for s in slots) if slots else None),
                     metric("analogy-strength", "Saved analogy strength", me.get("analog_strength"), "ai_proposed", 5)]
    eq["items"] = [{"title": str(s.get("slot", "Slot")) + " · " + str(s.get("status", "unassessed")),
                    "text": str(s.get("plays_role", "")) + "\nReadings: " + str(s.get("fit_1")) + " / " + str(s.get("fit_2")),
                    "source_span": s.get("quote", "")} for s in slots]

    ax = section("axioms", ["atoms", "axiom_nodes", "lean4"], "Axiom engagements, claim records and Lean candidates remain distinct. Candidate counts do not count as compiled proofs.")
    nodes = (data["axiom_nodes"] or {}).get("axiom_nodes", [])
    lean = (data["lean4"] or {}).get("formal_candidates", [])
    ax["metrics"] = [metric("axiom-engagements", "Axiom engagements", len(nodes) if data["axiom_nodes"] is not None else None),
                     metric("lean-candidates", "Lean candidates", len(lean) if data["lean4"] is not None else None),
                     metric("compiled-proofs", "Independently checked proofs", None, definition="This adapter does not execute Lean or validate proof receipts.")]
    ax["items"] = [{"title": str(n.get("node_id", "")) + " · " + str(n.get("name", "")),
                    "text": str(n.get("mode", "")) + " · " + str(n.get("alignment", "")), "source_span": n.get("evidence_quote", "")} for n in nodes]

    fruits = section("fruits", ["fruits", "fruits_sentences"], "Saved rubric-based assessments with their original rationales. Sentence means and verdict scores are different measures.")
    fr = data["fruits"] or {}
    for index, fruit in enumerate(fr.get("fruit_profile", [])):
        name = fruit.get("fruit_id", "fruit").split(".")[-1]
        fruits["metrics"].append(metric("fruit-" + str(index), name.replace("_", " ").title(), fruit.get("score"), "ai_proposed", 4,
                                        "Saved v0.3 verdict, not newly computed. Confidence: " + str(fruit.get("confidence", "unrecorded"))))
        fruits["items"].append({"title": name.replace("_", " ").title() + " · rationale and evidence", "text": fruit.get("rationale", "") + "\n" + json.dumps({"positive_evidence": fruit.get("positive_evidence"), "counterevidence": fruit.get("counterevidence")}, ensure_ascii=False)})

    coherence = section("coherence", ["coherence"], "This is the saved argumentative coherence assessment. It is not automatically a measure of physical, moral or spiritual coherence.")
    coh = data["coherence"] or {}
    overall = coh.get("overall", {})
    coherence["metrics"] = [metric("argument-coherence", "Argument coherence", overall.get("score"), "ai_proposed", overall.get("score_ceiling", 10), overall.get("summary", "")),
                            metric("information-coherence", "Information coherence", None), metric("spiritual-coherence", "Spiritual coherence", None)]
    for i, dimension in enumerate(coh.get("dimensions", [])):
        coherence["items"].append({"title": dimension.get("name", "Dimension"), "text": "Saved score: " + str(dimension.get("score")) + "\n" + "\n".join(dimension.get("reasons", []))})

    anomaly = section("anomalies", ["coherence", "fruits"], "Saved tensions and failed rubric gates are review proposals, not independently adjudicated findings. No separate anomaly-detection pass is asserted.")
    for kind in ("contradictions", "tensions"):
        for i, finding in enumerate(coh.get(kind, [])):
            anomaly["findings"].append({"title": f"Saved {kind[:-1]} {i + 1}", "detail": finding.get("description", json.dumps(finding)), "status": "unreviewed", "blocking": False})
    for gate in fr.get("gate_results", []):
        if gate.get("status") == "FAIL":
            anomaly["findings"].append({"title": "Saved failed gate: " + gate.get("gate_id", "unnamed"), "detail": gate.get("rationale", ""), "status": "unreviewed", "blocking": bool(gate.get("hard"))})
    for name, error in errors.items():
        anomaly["findings"].append({"title": "Run error: " + name, "detail": str(error), "status": "open", "blocking": True})
    if errors:
        anomaly["status"] = "failed"
    anomaly["metrics"] = [metric("tension-count", "Saved tensions", len(coh.get("tensions", [])) if data["coherence"] is not None else None),
                          metric("contradiction-count", "Saved contradictions", len(coh.get("contradictions", [])) if data["coherence"] is not None else None)]

    # Reuse existing renderers as embedded detail views; never call build_all on the original run.
    renderers = {key: (title, fn) for key, title, fn in reports.REPORTS}
    for key, report_keys in {"equation": ["master_equation"], "axioms": ["ledger", "axioms", "lean"], "fruits": ["fruits"]}.items():
        docs = []
        for report_key in report_keys:
            title, fn = renderers[report_key]
            try:
                docs.append((report_key, title, fn(run, bundle.get("title", run.parent.name))))
            except Exception as exc:
                issues.append(f"{report_key} legacy detail unavailable: {type(exc).__name__}: {exc}")
        if docs:
            sections[key]["report_html"] = reports.combined(docs, bundle.get("title", "Paper"), None)
    for issue in issues:
        anomaly["findings"].append({"title": "Detail renderer warning", "detail": issue, "status": "open", "blocking": False})

    return {"schema_version": "paper-analytics/1", "demo": False,
            "paper": {"id": "source-" + sha[:16], "title": bundle.get("title", run.parent.name),
                      "source_sha256": sha, "source_version": sha,
                      "description": "Saved API Deep run " + run.name + ". Historical AI outputs are shown with their provenance; no new model calls were made."},
            "sections": sections, "reviews": [],
            "adapter": {"version": VERSION, "adapter_sha256": digest(Path(__file__)),
                        "detail_renderer_sha256": digest(Path(reports.__file__)),
                        "source_run": str(run), "source_verified": verified_source,
                        "run_receipt_sha256": digest(run / "API_DEEP.run.json"), "input_files": files,
                        "paper_id_basis": "Temporary source-hash identity; replace with the paper's permanent Forge UID when registered."}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--out", required=True, type=Path, help="New output directory; cannot already exist")
    parser.add_argument("--template-dir", type=Path, help="Directory containing the existing PAPER_ANALYTICS assemble.py")
    args = parser.parse_args()
    packet = build_packet(args.run)
    rendered = None
    if args.template_dir:
        spec = importlib.util.spec_from_file_location("paper_analytics_assembler", args.template_dir / "assemble.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        rendered, _ = module.render(packet)
    args.out.mkdir(parents=True, exist_ok=False)
    (args.out / "paper-analytics.json").write_text(json.dumps(packet, ensure_ascii=False, indent=2), encoding="utf-8")
    if rendered:
        (args.out / "paper-analytics.html").write_text(rendered, encoding="utf-8")
    print(args.out.resolve())


def assemble_checkpoint(run: Path, template_dir: Path) -> dict:
    """Publish a complete immutable local preview, then atomically update its pointer."""
    packet = build_packet(run)
    spec = importlib.util.spec_from_file_location("paper_analytics_assembler", template_dir / "assemble.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rendered, prepared = module.render(packet)
    version = prepared["assembly"]["report_sha256"]
    root = run / "analytics"
    root.mkdir(exist_ok=True)
    destination = root / version
    expected = {"paper-analytics.json": json.dumps(packet, ensure_ascii=False, indent=2),
                "paper-analytics.html": rendered}
    if destination.exists():
        for name, text in expected.items():
            if (destination / name).read_text(encoding="utf-8") != text:
                raise ValueError("Existing immutable analytics version differs: " + str(destination))
    else:
        with tempfile.TemporaryDirectory(prefix=".assembly-", dir=root) as temp:
            stage = Path(temp) / "version"
            stage.mkdir()
            for name, text in expected.items():
                (stage / name).write_text(text, encoding="utf-8")
            stage.rename(destination)
    result = {"status": "complete", "report_sha256": version,
              "html": (destination / "paper-analytics.html").relative_to(run).as_posix(),
              "json": (destination / "paper-analytics.json").relative_to(run).as_posix(),
              "recorded_website_ready": prepared["assembly"]["recorded_website_ready"],
              "readiness_reasons": prepared["assembly"]["reasons"]}
    atomic_json(run / "ANALYTICS.latest.json", result)
    landing = run / "ANALYTICS.html"
    marker = "<!-- generated:paper-analytics-landing -->"
    if landing.exists() and marker not in landing.read_text(encoding="utf-8"):
        raise ValueError("Refusing to replace an unrecognized ANALYTICS.html")
    url = html.escape(result["html"], quote=True)
    pending = landing.with_name(landing.name + ".tmp-" + uuid.uuid4().hex)
    try:
        pending.write_text(f'<!doctype html>{marker}<meta charset="utf-8"><meta http-equiv="refresh" content="0;url={url}"><title>Paper analytics</title><a href="{url}">Open latest paper analytics report</a>', encoding="utf-8")
        os.replace(pending, landing)
    finally:
        if pending.exists():
            pending.unlink()
    result["landing"] = landing.name
    return result


def atomic_json(path: Path, value: dict):
    pending = path.with_name(path.name + ".tmp-" + uuid.uuid4().hex)
    try:
        pending.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")
        os.replace(pending, path)
    finally:
        if pending.exists():
            pending.unlink()


if __name__ == "__main__":
    main()
