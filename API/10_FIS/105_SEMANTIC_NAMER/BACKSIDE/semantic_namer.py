"""105_SEMANTIC_NAMER v2 — metadata-only Semantic Namer (pilot rulings of 2026-11-06 applied).

  python semantic_namer.py <folder> [--dry-run] [--compare <previous OUTBOX run>]

Pass 1  every .md is read WHOLE (INPUT_TRUNCATED is pipeline metadata if it ever has to be cut) and named per
        NAMER_PROMPT.md + amendments A-E.
Pass 2  every file in "_previous versions" is compared with its current version -> identity_status.
Code    builds the short filename [SERIES]__[SEQUENCE]__[SHORT_TITLE]__[TYPE]__[VERSION].md from the series
        registry (Series_Multimedia_Master.xlsx), verifies dates (never invented), computes the evidence score
        (only BLOCKING ambiguities and contradictions count; lexicon agreement is diagnostic only), assigns
        provisional persistent IDs per lineage, and writes the three-address sidecar:
          physical   = where it lives (the only address that could ever propose a move; moves are off)
          canonical  = what argumentative work it performs (+ canon status; ADMITTED is David-only)
          navigation = every way it can be found (series, subjects, people, worldviews, Ten-Law emphasis)

METADATA ONLY: nothing in <folder> is moved, renamed, or edited.
"""
from __future__ import annotations

import csv
import difflib
import hashlib
import json
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
SYSTEM_DIR = next(p for p in HERE.parents if (p / "_system").is_dir()) / "_system"
sys.path.insert(0, str(SYSTEM_DIR))
sys.path.insert(0, str(SYSTEM_DIR / "tools"))
from engine import llm  # noqa: E402
import series_registry  # noqa: E402

FRONT = HERE.parent
PROMPT = (HERE / "NAMER_PROMPT.md").read_text(encoding="utf-8")
VERSION = "namer-v2"
PREV = "_previous versions"
MAX_CHARS = 200_000
NAMER_KEYS = ["ground", "mechanism", "disorder", "identity", "temporality", "knowledge", "relation", "experience", "trust", "coherence"]
TIE = ["disorder", "coherence", "ground", "knowledge", "mechanism", "temporality", "relation", "trust", "identity", "experience"]
LAW_OF = {"G": 1, "M": 2, "E": 3, "S": 4, "T": 5, "K": 6, "Q": 7, "R": 8, "F": 9, "C": 10}
HOMES = {"00_ORIENTATION", "10_ACTIVE_EFFORTS", "20_KNOWLEDGE_ATLAS", "30_SOURCES", "40_CANONIZATION", "50_PRODUCTION",
         "60_MEDIA_DATA", "70_PEOPLE_WORLDVIEWS", "80_SYSTEM", "90_ARCHIVE", "99_REVIEW"}
FLATTERY = {"definitive", "revolutionary", "proven", "complete", "universal", "ultimate", "groundbreaking"}
INFLATED = {"LEAN_VERIFIED_WITH_ASSUMPTIONS", "COMPUTATIONALLY_TESTED", "EMPIRICALLY_TESTED", "EXTERNALLY_REVIEWED"}
VERSION_TAGS = re.compile(r"\s*(\((before|after)[^)]*\)|-pre-[a-z]+|\(\d{4}-\d{2}-\d{2}\))\s*$", re.I)


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def token(s: str, words: int = 4) -> str:
    w = re.sub(r"[^A-Za-z0-9 ]+", " ", str(s)).upper().split()
    return "_".join(w[:words])


def semantic_hash(vec: dict) -> str:
    order = sorted(NAMER_KEYS, key=lambda k: (-int(vec.get(k, 0) or 0), TIE.index(k)))
    return "".join(f"[{order[i]}·{order[9 - i]}]" for i in range(5))


def verify_date(rec: dict, raw: str, path: Path) -> dict:
    d = rec.get("date") or {}
    val, src, quote = str(d.get("value", "") or ""), str(d.get("source", "none")), str(d.get("quote", "") or "")
    front = re.match(r"(?s)^﻿?---\n(.*?)\n---\n", raw)
    if val and quote and src == "frontmatter" and front and quote in front.group(1):
        return {"value": val, "source": "frontmatter", "verified": True}
    if val and quote and src == "document" and quote in raw:
        return {"value": val, "source": "document", "verified": True}
    ts = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")
    out = {"value": f"FILE_TIMESTAMP_{ts}", "source": "filesystem", "verified": True}
    if val:
        out["rejected_model_date"] = {"value": val, "source": src, "reason": "quote not found in the stated source"}
    return out


def evidence_score(rec: dict, raw: str, deps_found: bool, lineage_ok: bool) -> dict:
    ev, body, notes, score = rec.get("evidence") or {}, norm(raw), [], 0
    for k in ("type_evidence", "function_evidence", "title_heading_support"):
        q = str(ev.get(k, "") or "")
        if q and norm(q) and norm(q) in body:
            score += 2
        elif q:
            notes.append(f"{k} quote not found verbatim")
    score += int(deps_found) + int(lineage_ok)
    amb = [a for a in (rec.get("ambiguities") or ev.get("ambiguities") or []) if isinstance(a, dict)]
    blocking = [a for a in amb if str(a.get("class", "")).upper() == "BLOCKING"]
    contra = ev.get("contradictions") or []
    score -= 2 * min(len(blocking), 2) + 3 * min(len(contra), 2)
    strength = "STRONG" if score >= 6 else "MODERATE" if score >= 4 else "WEAK"
    return {"evidence_score": score, "evidence_possible": 8, "classification_strength": strength, "score_notes": notes,
            "ambiguity_counts": dict(Counter(str(a.get("class", "?")).upper() for a in amb)),
            "blocking_ambiguities": [a.get("text") for a in blocking], "contradictions": contra}


def call_namer(path: Path, rel: str, text: str):
    user = f"SOURCE PATH: {rel}\nORIGINAL FILENAME: {path.name}\n\nDOCUMENT:\n{text}"
    return llm.call_json([{"role": "system", "content": PROMPT}, {"role": "user", "content": user}],
                         temperature=0.1, max_tokens=5000, station="105_SEMANTIC_NAMER",
                         task="105:name:" + path.stem.encode("ascii", "ignore").decode()[:60])


LINEAGE_SYSTEM = """Two versions of one document are given: an EARLIER version and the CURRENT version, with a diff summary.
Apply the Namer's Section 6 rules. Decide identity_status:
- same_knowledge_object: wording, polish, hooks, trims, formatting; same claim, same role.
- correctable_revision: corrections that do not change what knowledge object it is.
- review_required: version uncertain, types reversed, a correction that may or may not keep the central claim.
- identity_displaced: primary claim changed, support became opposition, proof became analogy, governing equation
  changed materially, merged/split, or the logical role changed.
Return only JSON: {"identity_status": "...", "reason": "under 40 words", "changed_claim": "empty, or what changed"}"""


def call_lineage(prev_rel, cur_rel, prev_raw, cur_raw, prev_rec, cur_rec):
    pw, cw = prev_raw.split(), cur_raw.split()
    ratio = difflib.SequenceMatcher(None, pw[:6000], cw[:6000], autojunk=False).ratio()
    diff = [l for l in difflib.unified_diff(prev_raw.splitlines(), cur_raw.splitlines(), lineterm="", n=0)
            if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))][:80]
    user = json.dumps({
        "earlier": {"path": prev_rel, "words": len(pw), "primary_claim": prev_rec.get("primary_claim"),
                    "type": (prev_rec.get("classification") or {}).get("primary_document_type"), "function": prev_rec.get("primary_function")},
        "current": {"path": cur_rel, "words": len(cw), "primary_claim": cur_rec.get("primary_claim"),
                    "type": (cur_rec.get("classification") or {}).get("primary_document_type"), "function": cur_rec.get("primary_function")},
        "word_similarity": round(ratio, 3), "changed_lines_sample": [l[:200] for l in diff]}, ensure_ascii=False)
    ans, res = llm.call_json([{"role": "system", "content": LINEAGE_SYSTEM}, {"role": "user", "content": user}],
                             temperature=0.1, max_tokens=600, task="105:lineage", station="105_SEMANTIC_NAMER")
    return ans, res, ratio


def main() -> int:
    folder = Path(sys.argv[1])
    compare_to = Path(sys.argv[sys.argv.index("--compare") + 1]) if "--compare" in sys.argv else None
    files = sorted(folder.rglob("*.md"))
    rels = {p: str(p.relative_to(folder)) for p in files}
    current = [p for p in files if PREV not in p.parts]
    previous = [p for p in files if PREV in p.parts]
    by_title = {norm(VERSION_TAGS.sub("", p.stem)): p for p in current}
    pairs = [(p, by_title.get(norm(VERSION_TAGS.sub("", p.stem)))) for p in previous]
    registry = series_registry.load()
    print(f"{folder.name}: {len(current)} current + {len(previous)} previous | {len(registry)} registered series | "
          f"~{len(files) + len(pairs)} calls")
    if "--dry-run" in sys.argv:
        return 0

    raw = {p: p.read_text(encoding="utf-8", errors="replace") for p in files}
    truncated = {p: len(raw[p]) > MAX_CHARS for p in files}
    sent = {p: raw[p] if not truncated[p] else raw[p][: MAX_CHARS - 8000] + "\n[...]\n" + raw[p][-8000:] for p in files}
    recs, receipts = {}, []
    with ThreadPoolExecutor(max_workers=8) as pool:
        for p, (ans, res) in zip(files, pool.map(lambda p: call_namer(p, rels[p], sent[p]), files)):
            receipts.append(llm.receipt(res, file=rels[p]))
            recs[p] = ans if isinstance(ans, dict) else {"error": res.error or "no JSON"}
    lineage = {}
    jobs = [(p, c) for p, c in pairs if c and "error" not in recs[p] and "error" not in recs[c]]
    with ThreadPoolExecutor(max_workers=8) as pool:
        for (p, c), (ans, res, ratio) in zip(jobs, pool.map(
                lambda pc: call_lineage(rels[pc[0]], rels[pc[1]], raw[pc[0]], raw[pc[1]], recs[pc[0]], recs[pc[1]]), jobs)):
            receipts.append(llm.receipt(res, file=rels[p], against=rels[c]))
            lineage[p] = {"current": rels[c], "word_similarity": round(ratio, 3),
                          **(ans if isinstance(ans, dict) else {"identity_status": "review_required", "reason": f"call failed: {res.error}"})}
    for p, c in pairs:
        lineage.setdefault(p, {"current": rels[c] if c else None, "identity_status": "review_required",
                               "reason": "no matching current version" if not c else "naming failed for one side"})

    ids = {p: f"TP-PILOT-{i:04d}" for i, p in enumerate(current, 1)}
    for p in previous:
        cur = next((c for c in current if rels[c] == lineage[p].get("current")), None)
        ids[p] = ids[cur] if cur and lineage[p]["identity_status"] in ("same_knowledge_object", "correctable_revision") \
            else f"TP-PILOT-{len(ids) + 1:04d}"

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = FRONT / "OUTBOX" / f"{folder.name}_{VERSION}_{stamp}"
    rows, ledger = [], []
    for p in files:
        r = recs[p]
        if "error" in r:
            rows.append({"file": rels[p], "error": r["error"]})
            continue
        lin = lineage.get(p)
        lineage_ok = bool(lin and lin["identity_status"] in ("same_knowledge_object", "correctable_revision")) or any(
            lineage.get(q, {}).get("current") == rels[p] and lineage[q]["identity_status"] in ("same_knowledge_object", "correctable_revision")
            for q in previous)
        deps_found = any(norm(d)[:25] and norm(d)[:25] in " ".join(norm(rels[q]) for q in files) for d in (r.get("depends_on") or []))
        strength = evidence_score(r, raw[p], deps_found, lineage_ok)
        date = verify_date(r, raw[p], p)
        series = series_registry.resolve(r.get("series_name", ""), registry) if r.get("series_name") else None
        c = r.get("classification") or {}
        ver = str(r.get("version") or "v1")
        if p in previous:
            ver += "_PREV"
        parts = [series["Code"] if series else "STANDALONE", token(r.get("sequence", ""), 2), token(r.get("short_title", ""), 4),
                 token(c.get("primary_document_type", "UNKNOWN"), 2), token(ver, 2)]
        short_name = "__".join(x for x in parts if x) + ".md"
        ten = {k: int(v or 0) for k, v in (r.get("ten_law_vector") or {}).items() if k in LAW_OF}
        home = str(r.get("proposed_physical_home", "") or "")
        canon = str(r.get("canon_status", "NOT_EVALUATED") or "NOT_EVALUATED").upper()
        flags = []
        if canon not in ("NOT_EVALUATED", "CANDIDATE"):
            flags.append(f"canon_status '{canon}' replaced: only David admits")
            canon = "NOT_EVALUATED"
        if home not in HOMES:
            flags.append(f"invalid physical home '{home}'")
            home = "99_REVIEW"
        if c.get("epistemic_status") in INFLATED:
            flags.append(f"strong status '{c.get('epistemic_status')}' needs human confirmation")
        if any(w in short_name.lower() for w in FLATTERY):
            flags.append("flattering word in name")
        if not series and r.get("series_name"):
            flags.append(f"series '{r['series_name']}' not in Series_Multimedia_Master.xlsx: propose a registry entry")
        record = {
            "status": "PROPOSAL_ONLY", "namer_version": VERSION, "persistent_id": ids[p] + " (provisional)",
            "source_path": str(p), "original_filename": p.name, "proposed_filename": short_name,
            "content_sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "is_previous_version": p in previous,
            "pipeline": {"input_truncated": truncated[p], "input_chars": len(raw[p])},
            "date": date, "lineage": lin,
            "classifications": {
                "physical": {"current_home": str(p.parent), "proposed_home": home, "move_authorized": False,
                             "strength": strength["classification_strength"]},
                "canonical": {"build": "MASTER_EQUATION",
                              "law_ids": [f"LAW_{LAW_OF[k]:02d}" for k, v in sorted(ten.items(), key=lambda kv: -kv[1]) if v >= 2],
                              "epistemic_roles": r.get("epistemic_roles") or [], "primary_claim": r.get("primary_claim", ""),
                              "primary_function": r.get("primary_function", ""), "document_type": c.get("primary_document_type", ""),
                              "epistemic_status": c.get("epistemic_status", ""), "canon_status": canon,
                              "admission_authority": "DAVID_ONLY"},
                "navigation": {"series_code": series["Code"] if series else None,
                               "series_name": series["Full series name"] if series else (r.get("series_name") or None),
                               "subjects": r.get("subjects") or [], "people": r.get("people") or [],
                               "worldviews": r.get("worldviews") or [], "ten_law_emphasis": {k: v for k, v in ten.items() if v}}},
            "namer_vector": r.get("namer_vector"), "semantic_hash": semantic_hash(r.get("namer_vector") or {}),
            "semantic_address": r.get("semantic_address"), "display_title": r.get("display_title", ""),
            "depends_on": r.get("depends_on") or [], "supports": r.get("supports") or [], "contradicts": r.get("contradicts") or [],
            "kill_conditions": r.get("kill_conditions") or [], "evidence": r.get("evidence"), **strength, "flags": flags}
        side = out / "sidecars" / (rels[p] + ".json")
        side.parent.mkdir(parents=True, exist_ok=True)
        side.write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding="utf-8")
        ledger.append([p.name, short_name, len(short_name), strength["classification_strength"],
                       f"{strength['evidence_score']}/8", date["value"],
                       lin["identity_status"] if lin else "current", "; ".join(flags + strength["blocking_ambiguities"][:2])[:250]])
        rows.append({"file": rels[p], "path": p, **record})
    with open(out / "APPROVAL_LEDGER.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["OLD NAME", "PROPOSED NAME", "LENGTH", "STRENGTH", "EVIDENCE", "DATE", "IDENTITY", "REVIEW REASON"])
        w.writerows(ledger)
    (out / "receipts.jsonl").write_text("".join(json.dumps(x) + "\n" for x in receipts), encoding="utf-8")
    report(out, folder, rows, lineage, current, previous, receipts, compare_to)
    print(f"wrote {out}")
    return 0


def report(out, folder, rows, lineage, current, previous, receipts, compare_to):
    good = [r for r in rows if "error" not in r]
    cur = [r for r in good if not r["is_previous_version"]]
    ids = Counter(l["identity_status"] for l in lineage.values())
    st = Counter(r["classification_strength"] for r in good)
    dates = Counter(r["date"]["source"] for r in good)
    lens = sorted(len(r["proposed_filename"]) for r in good)
    series = Counter(r["classifications"]["navigation"]["series_code"] or "none" for r in cur)
    names = Counter(r["proposed_filename"] for r in cur)
    L = [f"# Semantic Namer {VERSION} — `{folder.name}`", "",
         f"Metadata only. {len(current)} current + {len(previous)} previous. {sum(x.get('tokens', 0) for x in receipts):,} tokens.", "",
         "| Check | Result |", "|---|---|",
         f"| Identity judgments | {dict(ids)} |",
         f"| Evidence strength (only BLOCKING ambiguities count) | {dict(st)} |",
         f"| Ambiguity classes | {dict(sum((Counter(r['ambiguity_counts']) for r in good), Counter()))} |",
         f"| Dates by source (never invented) | {dict(dates)}; model dates rejected: {sum(1 for r in good if 'rejected_model_date' in r['date'])} |",
         f"| Filename length | median {lens[len(lens) // 2] if lens else 0}, max {max(lens) if lens else 0} |",
         f"| Series codes used (current docs) | {dict(series)} |",
         f"| Duplicate proposed names (current docs) | {sum(n - 1 for n in names.values() if n > 1)} |",
         f"| Inputs truncated | {sum(1 for r in good if r['pipeline']['input_truncated'])} |",
         f"| Flags | {sum(len(r['flags']) for r in good)} |"]
    if compare_to and (compare_to / "sidecars").exists():
        old = {}
        for f in (compare_to / "sidecars").rglob("*.json"):
            o = json.loads(f.read_text(encoding="utf-8"))
            old[str(f.relative_to(compare_to / "sidecars"))[:-5]] = o
        stable = changed = 0
        diffs = []
        for r in good:
            o = old.get(r["file"])
            if not o or not r["is_previous_version"]:
                continue
            a, b = (o.get("lineage") or {}).get("identity_status"), (r.get("lineage") or {}).get("identity_status")
            if a == b:
                stable += 1
            else:
                changed += 1
                diffs.append(f"{r['file']}: {a} -> {b}")
        old_lens = sorted(len(o.get("proposed_filename", "")) for o in old.values())
        L += ["", f"## Regression vs `{compare_to.name}`", "",
              f"- Identity judgments stable: **{stable}**, changed: **{changed}**" + ("".join(f"\n  - {d}" for d in diffs)),
              f"- Strength before: {dict(Counter(o.get('classification_strength') for o in old.values()))} -> after: {dict(st)}",
              f"- Filename median length before: {old_lens[len(old_lens) // 2] if old_lens else 0} -> after: {lens[len(lens) // 2] if lens else 0}"]
    L += ["", "## Files", "", "| File | Proposed | Strength | Date | Identity | Series |", "|---|---|---|---|---|---|"]
    for r in good:
        L.append(f"| {r['file']} | {r['proposed_filename']} | {r['classification_strength']} {r['evidence_score']}/8 | "
                 f"{r['date']['value']} | {(r.get('lineage') or {}).get('identity_status', 'current')} | "
                 f"{r['classifications']['navigation']['series_code'] or ''} |")
    errs = [r for r in rows if "error" in r]
    if errs:
        L += ["", "## Failed", ""] + [f"- {r['file']}: {r['error']}" for r in errs]
    (out / "PILOT_REPORT.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
