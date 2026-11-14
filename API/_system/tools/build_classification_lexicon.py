"""Build the Classification 2.0 controlled vocabulary (PROPOSAL) and save it as a NEW VERSION of the lexicon workbook.

Inputs (read-only):
  config/classification_2_0.json            the schema
  config/lexicon_ambiguity_groups.json       hand-written ambiguity senses + negative controls (the judgment layer)
  \\\\192.168.2.50\\h_hp\\Desktop\\Folders\\Master EXCEL\\lexicons_master_enhanced.xlsx   existing lexicon (never modified)
  104 digests of 43_CLAIMS_AND_PROOFS        a real corpus sample (titles, headings, paths)

Process:
  1. API expansion per axis, ~6 values per call (engine/llm.call_json), using David's lexicon prompt verbatim.
  2. Validation: unknown axis/value dropped; weights clamped to -10..10; duplicates merged; 'admitted' entries blocked;
     the 17 ambiguous words may never classify without a sense cue (requires_any filled from the ambiguity groups).
  3. Conflicts: the same term with positive weight for two values of an exclusive axis.
  4. Negative controls (hand-written + API) run through a simple rules matcher; PASS/FAIL recorded.
  5. Outputs: config/classification_lexicon_proposal.json and a NEW workbook next to the original:
     lexicons_master_enhanced_v2_classification_<date>.xlsx (original sheets kept; CL2_* sheets added).

ADVISORY ONLY: nothing here moves, renames, deletes, canonizes, or archives any file.

    python build_classification_lexicon.py [--dry-run]
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from pathlib import Path

SYSTEM_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SYSTEM_DIR))
sys.path.insert(0, str(SYSTEM_DIR.parent / "10_FIS" / "104_CANON_CLASSIFY" / "BACKSIDE"))
from engine import llm  # noqa: E402
from path_guard import check as guard  # noqa: E402

CONFIG = SYSTEM_DIR / "config"
WORKBOOK = Path(guard(r"\\192.168.2.50\h_hp\Desktop\Folders\Master EXCEL\lexicons_master_enhanced.xlsx", network_intended=True))
NEW_BOOK = WORKBOOK.with_name(f"lexicons_master_enhanced_v2_classification_{date.today():%Y-%m-%d}.xlsx")
NEW_BOOK_OUT = NEW_BOOK            # becomes <name>_r2.xlsx when the v2 file is open in Excel
DIGESTS = SYSTEM_DIR.parent / "10_FIS" / "104_CANON_CLASSIFY" / "OUTBOX" / "_digests" / "43_CLAIMS_AND_PROOFS" / "digests.jsonl"
OUT_JSON = CONFIG / "classification_lexicon_proposal.json"
CHUNK = 2   # 6 values per call overflowed the 8,000-token reply cap on 19 of 20 calls (2026-11-06)
LOOKUP = Path(guard(r"\\192.168.2.50\h_hp\Desktop\Lexicon Lookup\UNIFIED_LEXICON_CLASSIFIER.json", network_intended=True))
AXIS_SHEETS = {   # which existing workbook sheets inform which axis
    "chi_primary": ["LAW_KEYWORDS", "ME_VARS"],
    "document_type": ["DOC_TYPE_PATTERNS", "NAMING_TAXONOMY"],
    "epistemic_roles": ["CLAIM_TERMS", "EVIDENCE_TERMS", "FALSIFY_TERMS", "DEPENDENCY_TERMS", "BRIDGE_TERMS", "SEMANTIC_BUCKETS"],
    "subject_domains": ["NAMING_TAXONOMY", "LAW_KEYWORDS"],
    "physical_home": ["NAMING_TAXONOMY"], "lifecycle": ["NAMING_TAXONOMY"], "canon_status": ["SEMANTIC_BUCKETS"],
}

PROMPT = """You are building a controlled vocabulary for the Faith Through Physics File Intelligence System (FIS).

OBJECTIVE
Expand each classification value into a machine-readable lexical profile that can help FIS, scanners, and classifiers
identify likely classifications before consulting an AI model. This is a classification-assistance task only. Do not
move, rename, delete, canonize, archive, or modify any files.

CRITICAL RULES
1. A lexical match proposes a classification; it never proves or authorizes one.
2. One document has one physical home but may have multiple metadata classifications.
3. Keep these axes independent: physical_home, document_type, epistemic_roles, subject_domains, lifecycle, canon_status,
   series, active_effort, chi_primary, chi_secondary.
4. Never assign canon_status: admitted. Only David can admit material to canon.
5. Do not treat one generic word as sufficient evidence.
6. Include negative terms, exclusions, ambiguity warnings, and required context.
7. Separate literal synonyms from related concepts, filename patterns, path hints, abbreviations, contextual phrases,
   negative indicators.
8. Preserve distinctions between mathematical or formal proof, empirical evidence, philosophical argument, theological
   interpretation, metaphor or analogy.
9. Do not assume that words such as "proof," "claim," "registry," "canon," "Daniel," "prophecy," "quantum," or "AI"
   determine classification by themselves.
10. Prefer precision over vocabulary volume. Flag uncertain suggestions instead of silently including them.

FOR EACH CLASSIFICATION VALUE, GENERATE canonical terms, close synonyms, abbreviations, spelling variants, common
misspellings, multiword phrases, filename patterns, path or folder hints, related-but-not-equivalent terms, required
contextual terms, exclusion terms, negative-control examples, ambiguity notes, matching locations (filename, path, title,
heading, body, extension, metadata), a weight from -10 to +10, minimum independent signals, confidence, and a reason.

WEIGHT GUIDANCE: +10 nearly unique explicit identifier; +7..+9 strong phrase or diagnostic combination; +4..+6 useful
supporting evidence; +1..+3 weak contextual clue; 0 related but not classifying; -1..-5 evidence against;
-6..-10 explicit exclusion or contradictory evidence.

AMBIGUITY GROUPS (AUTHORITATIVE, hand-written by the project): the words below have several senses. Any entry using one
of these words MUST put that sense's cue words in requires_any, and MUST NOT give it a positive weight without them.
{ambiguity}

OUTPUT: valid JSON only, no fences. Shape:
{{"entries": [{{"axis": "...", "value_id": "...", "canonical_label": "...", "term": "...", "normalized_term": "...",
  "term_type": "canonical|synonym|abbreviation|variant|misspelling|multiword_phrase|filename_pattern|path_hint|related_not_equivalent|contextual_phrase|negative_indicator",
  "match_scopes": ["filename","path","title","heading","body","extension","metadata"], "weight": 0, "whole_word": true,
  "case_sensitive": false, "requires_any": [], "requires_all": [], "excludes_any": [], "related_not_equivalent": [],
  "ambiguity_group": "", "minimum_independent_signals": 1, "confidence": 0.0, "review_status": "UNREVIEWED",
  "reason": "...", "source": "API-generated from Classification 2.0"}}],
 "negative_controls": [{{"test_text": "...", "must_not_assign": [{{"axis": "...", "value_id": "..."}}],
  "may_propose": [{{"axis": "...", "value_id": "..."}}], "reason": "..."}}],
 "coverage_report": [{{"axis": "...", "value_id": "...", "entry_count": 0, "remaining_ambiguities": [],
  "recommended_human_questions": []}}]}}

CLASSIFICATION 2.0 SCHEMA:
{schema}
"""


def load_workbook_slices() -> dict[str, str]:
    import openpyxl
    wb = openpyxl.load_workbook(WORKBOOK, read_only=True, data_only=True)
    out = {}
    for ws in wb.worksheets:
        rows = [[str(c) for c in r if c is not None] for r in ws.iter_rows(values_only=True)]
        rows = [r for r in rows if r]
        out[ws.title] = "\n".join(" | ".join(x[:60] for x in r[-4:]) for r in rows[:120])
    return out


def corpus_sample(n: int = 40) -> str:
    if not DIGESTS.exists():
        return ""
    rows = [json.loads(x) for x in DIGESTS.read_text(encoding="utf-8").splitlines() if x][:n]
    return "\n".join(f"- {r['file']} | {r['title']} | {'; '.join(r['headings'][:4])}" for r in rows)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", str(s)).strip().lower()


def matcher_hits(text: str, entries: list[dict]) -> dict[tuple, dict]:
    """Rules-first matcher used for negative controls: sum weights of matching entries whose cues are satisfied."""
    t, tl = text, text.lower()
    scores: dict[tuple, dict] = defaultdict(lambda: {"score": 0, "signals": 0, "min": 1})
    for e in entries:
        term = e["term"] if e.get("case_sensitive") else e["normalized_term"]
        hay = t if e.get("case_sensitive") else tl
        if not term:
            continue
        pat = rf"(?<!\w){re.escape(term)}(?!\w)" if e.get("whole_word", True) else re.escape(term)
        if not re.search(pat, hay):
            continue
        if e.get("requires_any") and not any(c.lower() in tl for c in e["requires_any"]):
            continue
        if e.get("requires_all") and not all(c.lower() in tl for c in e["requires_all"]):
            continue
        if any(x.lower() in tl for x in e.get("excludes_any", [])):
            continue
        s = scores[(e["axis"], e["value_id"])]
        s["score"] += e["weight"]
        s["signals"] += 1 if e["weight"] > 0 else 0
        s["min"] = max(s["min"], e.get("minimum_independent_signals", 1))
    return {k: v for k, v in scores.items() if v["score"] >= 6 and v["signals"] >= v["min"]}


def main() -> int:
    schema = json.loads((CONFIG / "classification_2_0.json").read_text(encoding="utf-8"))
    amb = json.loads((CONFIG / "lexicon_ambiguity_groups.json").read_text(encoding="utf-8"))
    axes = {a: list(v["values"]) for a, v in schema["axes"].items() if "values" in v}
    amb_text = "\n".join(
        f"- {g['word']}: " + " || ".join(f"{s['sense']} -> {s['axis']}:{s['value_id']} needs any of {s['cues_any'][:8]}"
                                         for s in g["senses"]) for g in amb["groups"])
    system = PROMPT.format(ambiguity=amb_text, schema=json.dumps(schema, ensure_ascii=False))
    slices = load_workbook_slices()
    sample = corpus_sample()
    jobs = [(a, vals[i:i + CHUNK]) for a, vals in axes.items() for i in range(0, len(vals), CHUNK)]
    retry = "--retry-missing" in sys.argv
    seed_entries, seed_controls = [], []
    if retry:   # keep everything already built; ask only for the values that came back empty, one per call, terse
        prev = json.loads(OUT_JSON.read_text(encoding="utf-8"))
        seed_entries = prev["entries"]
        seed_controls = [{"test_text": c["test_text"], "reason": c["reason"],
                          "must_not_assign": [{"axis": a, "value_id": v} for a, v in c["must_not_assign"]],
                          "may_propose": [{"axis": a, "value_id": v} for a, v in c["may_propose"]]}
                         for c in prev["negative_controls"] if c["origin"] == "API"]
        missing = [x.split(":", 1) for x in prev["summary"]["values_without_entries"]]
        jobs = [(a, [v]) for a, v in missing]
    print(f"axes {list(axes)} | {sum(map(len, axes.values()))} values | {len(jobs)} calls | workbook sheets {len(slices)}"
          f"{' | RETRY of empty values' if retry else ''}")
    if "--dry-run" in sys.argv:
        return 0

    def run(job):
        axis, vals = job
        existing = "\n\n".join(f"[{s}]\n{slices[s]}" for s in AXIS_SHEETS.get(axis, []) if s in slices)
        terse = (" HARD LIMITS: at most 12 entries, every reason under 12 words, at most 2 negative_controls, "
                 "related_not_equivalent at most 3 items. " if retry else "")
        user = (f"Generate entries ONLY for axis '{axis}', values {vals}.{terse} Aim for 8-15 precise entries per value, "
                f"including negative indicators. Add 2-4 negative_controls for these values. coverage_report for exactly "
                f"these values.\n\nEXISTING LEXICON DATA (from lexicons_master_enhanced.xlsx):\n{existing or '(none for this axis)'}"
                f"\n\nCORPUS SAMPLE (real filenames | titles | headings):\n{sample}")
        return llm.call_json([{"role": "system", "content": system}, {"role": "user", "content": user}],
                             temperature=0.2, max_tokens=8000, task=f"lexicon:{axis}", station="lexicon_builder")

    raw_entries, api_controls, coverage, receipts, failed = list(seed_entries), list(seed_controls), [], [], []
    with ThreadPoolExecutor(max_workers=6) as pool:
        for job, (ans, res) in zip(jobs, pool.map(run, jobs)):
            receipts.append(llm.receipt(res, axis=job[0], values=job[1]))
            print(f"  {job[0]} {job[1]} ok={res.ok} tokens={res.tokens}", flush=True)
            if not isinstance(ans, dict):
                failed.append({"axis": job[0], "values": job[1], "error": res.error})
                continue
            raw_entries += ans.get("entries", [])
            api_controls += ans.get("negative_controls", [])
            coverage += ans.get("coverage_report", [])

    # ---- David's Lexicon Lookup (UNIFIED_LEXICON_CLASSIFIER.json) joins as a base layer, same validation applies.
    # Only labels that are real Classification 2.0 axis values are taken; polarity/weight/semantic_bucket labels are
    # scoring metadata, not classifications, and are left in his file.
    if LOOKUP.exists():
        for row in json.loads(LOOKUP.read_text(encoding="utf-8")):
            for axis, vals in row.get("axes", {}).items():
                for v in (vals if isinstance(vals, list) else [vals]):
                    if axis in axes and v in axes[axis]:
                        conf = float(row.get("confidence", 0.7) or 0.7)
                        raw_entries.append({
                            "axis": axis, "value_id": v, "canonical_label": v, "term": row["term"],
                            "term_type": "synonym", "match_scopes": ["title", "heading", "body"],
                            "weight": max(1, round(conf * 8)), "whole_word": True, "case_sensitive": False,
                            "minimum_independent_signals": 2, "confidence": conf, "review_status": "UNREVIEWED",
                            "reason": f"From David's Lexicon Lookup (sources: {', '.join(row.get('sources', []))})",
                            "lookup_origin": True})

    # ---- validation
    amb_words = {g["word"].lower(): g for g in amb["groups"]}
    merged, dropped = {}, []
    for e in raw_entries:
        axis, val = e.get("axis"), e.get("value_id")
        if axis not in axes or val not in axes[axis]:
            dropped.append({**e, "drop_reason": "unknown axis/value_id"})
            continue
        e["normalized_term"] = norm(e.get("normalized_term") or e.get("term", ""))
        if not e["normalized_term"]:
            dropped.append({**e, "drop_reason": "empty term"})
            continue
        try:
            w = int(round(float(e.get("weight", 0))))
        except (TypeError, ValueError):
            w = 0
        e["weight"] = max(-10, min(10, w))
        from_lookup = e.pop("lookup_origin", False) or "Lexicon Lookup" in str(e.get("source", "")) \
            or str(e.get("reason", "")).startswith("From David's Lexicon Lookup")
        e["source"] = ("David's Lexicon Lookup, validated by build_classification_lexicon.py" if from_lookup
                       else "API-generated from Classification 2.0 (DeepSeek), validated by build_classification_lexicon.py")
        e.setdefault("review_status", "UNREVIEWED")
        if axis == "canon_status" and val == "admitted" and e["weight"] > 0:
            e["weight"], e["review_status"] = 0, "BLOCKED_REQUIRES_RULING"
            e["reason"] = "Advisory detection only; admission requires David's ruling_id. " + e.get("reason", "")
        g = amb_words.get(e["normalized_term"])
        if g and e["weight"] > 0:
            senses = [s for s in g["senses"] if s["axis"] == axis and s["value_id"] == val]
            if senses:
                e["requires_any"] = sorted(set(e.get("requires_any") or []) | set(senses[0]["cues_any"]))
            else:
                e["weight"], e["review_status"] = 0, "AMBIGUOUS_NO_MATCHING_SENSE"
            e["ambiguity_group"] = g["word"]
        key = (axis, val, e["normalized_term"])
        if key not in merged or float(e.get("confidence", 0) or 0) > float(merged[key].get("confidence", 0) or 0):
            merged[key] = e
    entries = sorted(merged.values(), key=lambda e: (e["axis"], e["value_id"], -e["weight"], e["normalized_term"]))

    exclusive = {a for a, v in schema["axes"].items() if v.get("exclusive")}
    by_term = defaultdict(list)
    for e in entries:
        if e["weight"] > 0 and e["axis"] in exclusive and not e.get("requires_any"):
            by_term[(e["axis"], e["normalized_term"])].append(e)
    conflicts = [{"axis": a, "term": t, "values": sorted({x["value_id"] for x in xs}),
                  "weights": [x["weight"] for x in xs], "status": "UNRESOLVED"}
                 for (a, t), xs in by_term.items() if len({x["value_id"] for x in xs}) > 1]

    controls = [{"id": c["id"], "origin": "hand-written", "test_text": c["test_text"],
                 "must_not_assign": [list(x) for x in c["must_not_assign"]],
                 "may_propose": [list(x) for x in c.get("may_propose", [])], "reason": c["reason"]}
                for c in amb["negative_controls"]]
    for i, c in enumerate(api_controls, 1):
        controls.append({"id": f"NC-API-{i:03d}", "origin": "API", "test_text": c.get("test_text", ""),
                         "must_not_assign": [[x.get("axis"), x.get("value_id")] for x in c.get("must_not_assign", [])],
                         "may_propose": [[x.get("axis"), x.get("value_id")] for x in c.get("may_propose", [])],
                         "reason": c.get("reason", "")})
    results = []
    for c in controls:
        hits = matcher_hits(c["test_text"], entries)
        violations = [f"{a}:{v}" for a, v in c["must_not_assign"] if (a, v) in hits]
        results.append({"id": c["id"], "origin": c["origin"], "result": "FAIL" if violations else "PASS",
                        "violations": violations, "proposed": [f"{a}:{v} ({h['score']})" for (a, v), h in hits.items()],
                        "test_text": c["test_text"]})
    covered = defaultdict(int)
    for e in entries:
        covered[(e["axis"], e["value_id"])] += 1
    cov_rows = [{"axis": a, "value_id": v, "entry_count": covered[(a, v)],
                 "api_notes": next((json.dumps(c.get("remaining_ambiguities", []) + c.get("recommended_human_questions", []),
                                               ensure_ascii=False) for c in coverage if c.get("axis") == a and c.get("value_id") == v), "")}
                for a, vals in axes.items() for v in vals]
    registry_axes = [a for a, v in schema["axes"].items() if v.get("type") == "registry_lookup"]
    summary = {"entries": len(entries), "dropped": len(dropped), "conflicts": len(conflicts),
               "negative_controls": len(controls), "nc_pass": sum(r["result"] == "PASS" for r in results),
               "nc_fail": sum(r["result"] == "FAIL" for r in results),
               "values_without_entries": [f"{r['axis']}:{r['value_id']}" for r in cov_rows if r["entry_count"] == 0],
               "registry_axes_not_generated": registry_axes, "failed_calls": failed,
               "tokens": sum(r.get("tokens", 0) for r in receipts)}
    payload = {"schema": "theophysics-lexicon-proposal/1.0", "source_classification_schema": schema["schema"],
               "status": "PROPOSAL_ONLY", "generated_at": datetime.now(timezone.utc).isoformat(), "summary": summary,
               "entries": entries, "negative_controls": controls, "negative_control_results": results,
               "conflicts": conflicts, "coverage_report": cov_rows, "dropped": dropped}
    OUT_JSON.write_text(json.dumps(payload, indent=1, ensure_ascii=False), encoding="utf-8")
    write_workbook(payload, amb)
    print(json.dumps(summary, indent=1))
    print(f"wrote {OUT_JSON}\nwrote {NEW_BOOK_OUT}")
    return 0


def write_workbook(p: dict, amb: dict) -> None:
    global NEW_BOOK_OUT
    import openpyxl
    from openpyxl.styles import Font
    if NEW_BOOK.exists():
        if "--retry-missing" not in sys.argv:
            raise SystemExit(f"STOP: {NEW_BOOK} already exists; not overwriting")
        # retry mode replaces ONLY this script's own generated version (identified by its CL2_README sheet)
        import openpyxl as _ox
        if "CL2_README" not in _ox.load_workbook(NEW_BOOK, read_only=True).sheetnames:
            raise SystemExit(f"STOP: {NEW_BOOK} was not generated by this builder; not overwriting")
        try:
            NEW_BOOK.unlink()
        except PermissionError:          # open in Excel: never force it; write a revision beside it instead
            NEW_BOOK_OUT = NEW_BOOK.with_name(NEW_BOOK.stem + "_r2" + NEW_BOOK.suffix)
            if NEW_BOOK_OUT.exists():
                raise SystemExit(f"STOP: {NEW_BOOK} is open and {NEW_BOOK_OUT} already exists")
            print(f"  {NEW_BOOK.name} is open in another program; writing {NEW_BOOK_OUT.name} instead")
    shutil.copy2(WORKBOOK, NEW_BOOK_OUT)                  # original stays untouched
    wb = openpyxl.load_workbook(NEW_BOOK_OUT)

    def sheet(name, header, rows):
        ws = wb.create_sheet(name)
        ws.append(header)
        for c in ws[1]:
            c.font = Font(bold=True)
        for r in rows:
            ws.append([json.dumps(x, ensure_ascii=False) if isinstance(x, (list, dict)) else x for x in r])
        ws.freeze_panes = "A2"

    s = p["summary"]
    sheet("CL2_README", ["item", "value"], [
        ["what", "Classification 2.0 controlled vocabulary — PROPOSAL_ONLY. Advisory: a match proposes, never authorizes."],
        ["source schema", p["source_classification_schema"]], ["generated", p["generated_at"]],
        ["original workbook", str(WORKBOOK) + " (unchanged)"],
        ["judgment layer", "CL2_AMBIGUITY + hand-written negative controls (Claude). Bulk terms: DeepSeek, validated."],
        ["entries", s["entries"]], ["conflicts (unresolved)", s["conflicts"]],
        ["negative controls", f"{s['negative_controls']} ({s['nc_pass']} pass / {s['nc_fail']} fail)"],
        ["values with no entries", ", ".join(s["values_without_entries"]) or "none"],
        ["registry axes not generated", ", ".join(s["registry_axes_not_generated"]) + " (need series_registry.csv / active_efforts)"],
        ["canon rule", "canon_status 'admitted' entries are weight 0 / BLOCKED_REQUIRES_RULING. Only David admits."],
        ["usable?", "Only after every negative control passes and David reviews UNREVIEWED rows."]])
    cols = ["axis", "value_id", "canonical_label", "term", "normalized_term", "term_type", "match_scopes", "weight",
            "whole_word", "case_sensitive", "requires_any", "requires_all", "excludes_any", "related_not_equivalent",
            "ambiguity_group", "minimum_independent_signals", "confidence", "review_status", "reason", "source"]
    sheet("CL2_LEXICON", cols, [[e.get(c, "") for c in cols] for e in p["entries"]])
    sheet("CL2_AMBIGUITY", ["word", "sense", "axis", "value_id", "weight", "cues_any", "note"],
          [[g["word"], s["sense"], s["axis"] or "(none)", s["value_id"] or "(none)", s["weight"], s["cues_any"],
            g.get("note", "") or g.get("hard_rule", "")] for g in amb["groups"] for s in g["senses"]])
    sheet("CL2_NEG_CONTROLS", ["id", "origin", "test_text", "must_not_assign", "may_propose", "reason"],
          [[c["id"], c["origin"], c["test_text"], c["must_not_assign"], c["may_propose"], c["reason"]] for c in p["negative_controls"]])
    sheet("CL2_NC_RESULTS", ["id", "origin", "result", "violations", "proposed", "test_text"],
          [[r["id"], r["origin"], r["result"], r["violations"], r["proposed"], r["test_text"]] for r in p["negative_control_results"]])
    sheet("CL2_COVERAGE", ["axis", "value_id", "entry_count", "api_notes"],
          [[c["axis"], c["value_id"], c["entry_count"], c["api_notes"]] for c in p["coverage_report"]])
    sheet("CL2_CONFLICTS", ["axis", "term", "values", "weights", "status"],
          [[c["axis"], c["term"], c["values"], c["weights"], c["status"]] for c in p["conflicts"]])
    sheet("CL2_DROPPED", ["axis", "value_id", "term", "drop_reason"],
          [[d.get("axis"), d.get("value_id"), d.get("term"), d.get("drop_reason")] for d in p["dropped"]])
    wb.save(NEW_BOOK_OUT)


if __name__ == "__main__":
    raise SystemExit(main())
