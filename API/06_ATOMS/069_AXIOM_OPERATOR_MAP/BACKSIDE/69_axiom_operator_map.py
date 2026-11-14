"""69_AXIOM_OPERATOR_MAP: one Axiom Node in, six bounded operator lenses out."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "_system").is_dir()) / "_system"))
from engine import inbox  # noqa: E402
from engine.output import markdown_to_html, page  # noqa: E402
from engine.paths import external  # noqa: E402
from engine.station import ItemResult, Station  # noqa: E402
from engine.ytnames import safe  # noqa: E402

LABEL = "69_AXIOM_OPERATOR_MAP"
HERE = Path(__file__).resolve().parent
FRONT = HERE.parent
EXTENSIONS = {".md", ".txt"}
LENSES = ("physics", "mathematics", "language", "consciousness", "emotion", "logic")
STATUSES = {"native_operation", "formal_analogue", "structural_correspondence", "interpretive_bridge", "no_mapping"}


def args(p):
    p.add_argument("--lane", choices=["priority", "series", "group"])
    p.add_argument("--group")


def normalize(reply, item, meta):
    warnings = []
    if not isinstance(reply, dict):
        return {}, ["API reply was not an object"]
    supplied_id = str(reply.get("node_id", "")).strip()
    title_match = re.match(r"^([A-Z]+[0-9]+(?:\.[0-9]+)?)\b", item.title, re.I)
    file_match = re.match(r"^\d{3}_([A-Z]+\d+)_([0-9]+)", meta.get("source_file", ""), re.I)
    canonical_id = title_match.group(1) if title_match else (f"{file_match.group(1)}.{file_match.group(2)}" if file_match else "")
    if canonical_id and (not supplied_id or re.fullmatch(r"[0-9A-Fa-f]{12,64}", supplied_id)):
        if supplied_id:
            warnings.append(f"node_id {supplied_id} -> {canonical_id} from source title")
        reply["node_id"] = canonical_id
    reply.setdefault("node_title", item.title)
    lenses = reply.setdefault("lenses", {})
    for name in LENSES:
        lens = lenses.get(name)
        if not isinstance(lens, dict):
            lens = {}
            lenses[name] = lens
            warnings.append(f"{name}: missing lens object")
        status = str(lens.get("mapping_status", "no_mapping"))
        if status not in STATUSES:
            warnings.append(f"{name}: invalid status {status!r} -> no_mapping")
            status = "no_mapping"
        lens["mapping_status"] = status
        lens.setdefault("confidence", "low")
        operations = lens.get("operations")
        if not isinstance(operations, list):
            operations = []
        if status == "no_mapping" and operations:
            warnings.append(f"{name}: operations removed because status is no_mapping")
            operations = []
        lens["operations"] = operations
        lens.setdefault("why_this_status", "")
        lens.setdefault("what_would_verify_it", [])
        lens.setdefault("nearest_overclaim", "")
    reply.setdefault("cross_lens", {})
    reply.setdefault("axiom_black", {})
    reply["review_status"] = "AI_ANALYSIS_FOR_REVIEW"
    return reply, warnings


def render(item, meta, r, provider, model, warnings):
    out = [f"# Axiom operator map: {r.get('node_id') or item.title}", "",
           f"> Source `{meta['source_file']}` · SHA-256 `{meta['source_hash']}` · {provider}:{model}", "",
           "**Status: AI analysis for review.** No canon, physical, mathematical, psychological, or theological claim is promoted by this output.", "",
           str(r.get("summary", "")), "", "## Lens map", ""]
    for name in LENSES:
        lens = r["lenses"][name]
        out += [f"### {name.title()}", "",
                f"- **Status:** `{lens['mapping_status']}`",
                f"- **Confidence:** {lens.get('confidence', '')}",
                f"- **Reason:** {lens.get('why_this_status', '')}", ""]
        for op in lens.get("operations", []):
            out += [f"#### {op.get('name', 'Operation')}", "",
                    f"- Symbol/equation: `{op.get('symbol_or_equation', '')}`",
                    f"- Input: {op.get('input', '')}",
                    f"- Transformation: {op.get('transformation', '')}",
                    f"- Output: {op.get('output', '')}",
                    f"- Invariant/constraint: {op.get('invariant_or_constraint', '')}",
                    f"- Domain/scale: {op.get('domain_and_scale', '')}",
                    f"- Source quote: “{op.get('source_quote', '')}”", ""]
        out += [f"**Nearest overclaim:** {lens.get('nearest_overclaim', '')}", ""]
    cross = r.get("cross_lens", {})
    out += ["## Cross-lens audit", ""]
    for key in ("direct_mappings", "proposed_bridges", "conflicts", "missing_definitions", "priority_tests"):
        vals = cross.get(key) or []
        out += [f"### {key.replace('_', ' ').title()}", ""] + [f"- {v}" for v in vals] + ([""] if vals else ["- None identified", ""])
    black = r.get("axiom_black", {})
    out += ["## Axiom Black fields", "",
            f"- Primary operation: {black.get('primary_operation', '')}",
            f"- Operation badges: {', '.join(map(str, black.get('operation_badges') or []))}",
            f"- Warning badges: {', '.join(map(str, black.get('warning_badges') or []))}",
            f"- Boundary: {black.get('one_sentence_boundary', '')}", ""]
    if warnings:
        out += ["## Code-enforced warnings", ""] + [f"- {w}" for w in warnings] + [""]
    return "\n".join(out)


def process(ctx):
    item, meta = ctx.item, ctx.item.meta
    prompt = (HERE / "PROMPT.md").read_text(encoding="utf-8")
    focus = (HERE / "FOCUS.md").read_text(encoding="utf-8")
    body = (f"{prompt}\n\n{focus}\n\nITEM: {item.id}\nSOURCE: {meta['source_file']}\n"
            f"SHA256: {meta['source_hash']}\n\nAXIOM NODE:\n{ctx.text}")
    reply = ctx.cached("operator_map", lambda: ctx.call_json("axiom_operator_map", body))
    if not isinstance(reply, dict):
        ctx.warnings.append("API reply was not valid JSON; item left failed for a clean retry")
        return None
    reply, warnings = normalize(reply, item, meta)
    for warning in warnings:
        ctx.step(f"rule: {warning}")
        ctx.warnings.append(warning)
    receipt = ctx.receipts[-1] if ctx.receipts else {}
    provider = receipt.get("provider") or ctx.args.provider
    model = receipt.get("model") or ctx.args.model
    md = render(item, meta, reply, provider, model, warnings)
    report = item.folder / "03_REPORT"
    report.mkdir(exist_ok=True)
    record = {**reply, "source_file": meta["source_file"], "source_hash": meta["source_hash"],
              "provider": provider, "model": model}
    (report / "AXIOM_OPERATOR_MAP.md").write_text(md, encoding="utf-8")
    (report / "axiom_operator_map.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    outbox = FRONT / "OUTBOX"
    outbox.mkdir(exist_ok=True)
    stem = safe(f"{reply.get('node_id') or item.title} {reply.get('node_title', '')}", 100)
    (outbox / f"{stem} · 69_OPERATOR_MAP.md").write_text(md, encoding="utf-8")
    (outbox / f"{stem} · 69_OPERATOR_MAP.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    return ItemResult(record, page(f"Axiom operator map: {item.title}", markdown_to_html(md)),
                      {"axiom_operator_map": [record]}, md, {"operator_map_status": "AI_ANALYSIS_FOR_REVIEW"})


def work_root():
    root = external("atoms_workspace", create=True) / "operator_maps_v1" / "layers" / LABEL
    root.mkdir(parents=True, exist_ok=True)
    return root


def selected_files(raw_items):
    paths = []
    for raw in raw_items:
        if raw.startswith("@"):
            listfile = Path(raw[1:])
            if listfile.is_file():
                paths.extend(Path(line.strip().strip('"')) for line in listfile.read_text(encoding="utf-8-sig").splitlines() if line.strip())
        else:
            paths.append(Path(raw))
    files = []
    for path in paths:
        if path.is_file() and path.suffix.lower() in EXTENSIONS:
            files.append(path)
        elif path.is_dir():
            files.extend(sorted(f for f in path.rglob("*") if f.suffix.lower() in EXTENSIONS
                                and not f.name.startswith(("_", ".")) and not {".git", "__pycache__"} & set(f.parts)))
    return list(dict.fromkeys(files))


def items(station):
    a = station.args
    box = FRONT / "INBOX"
    inbox.ensure_layout(box)
    out = work_root()
    picked = selected_files(a.items)
    if picked:
        entries = [inbox.Entry(path, "group", "Selected") for path in picked]
    else:
        entries = [e for e in inbox.scan(box, EXTENSIONS)
                   if (not a.lane or e.lane == a.lane) and (not a.group or e.group.lower() == a.group.lower())]
    entries = entries[:a.limit] if a.limit else entries
    return [inbox.ensure_item(entry, out, "paper") for entry in entries]


if __name__ == "__main__":
    station = Station(LABEL, kind="axiom_operator", extra_args=args, prompt_files=["PROMPT.md", "FOCUS.md"])
    found = items(station)
    if not found:
        print(f"{LABEL}: nothing selected. Use 2 RUN ON FOLDER or place .md/.txt notes in {FRONT / 'INBOX'}.")
        raise SystemExit(0)
    raise SystemExit(station.run(process, items=found))
