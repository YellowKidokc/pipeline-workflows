"""104_CANON_CLASSIFY: per-document classification into the 12_CANONIZATION taxonomy — the prequel to every run.

  python 104_canon_classify.py                     plan for the INBOX lists (nothing sent)
  python 104_canon_classify.py <folder|file> ...   plan for those paths
  python 104_canon_classify.py ... --apply         classify for real (rules first, the LLM only for the rest)
  python 104_canon_classify.py ... --apply --limit 20 --workers 8

Two answers per file, because one paper is not one category:
  1. WHERE THE FILE GOES  — one primary 01/02 code (00_INBOX when unsure)
  2. WHAT IT CONTAINS     — candidate objects (CLAIM / EVIDENCE / PROOF / PROCESS, and the proposed
                            AXIOM_DEFINITION) with exact source wording, each CANDIDATE_DRAFT — NOT ADMITTED

Rules:
  R1  Nothing is moved, renamed, or edited. Sources are read-only; output goes to OUTBOX only.
  R2  Rules first (extension and name), no model call. Only prose goes to the model.
  R3  A 03 (canon) code is never assigned: admission needs David's recorded ruling. A 03 answer is
      forced to 00_INBOX and flagged.
  R4  Unknown codes fall back to 00_INBOX. Quotes are checked against the excerpt; non-verbatim quotes are flagged.
  R5  The taxonomy is config/canonization_taxonomy.json, compiled from the 12_CANONIZATION READMEs by
      tools/build_canonization_taxonomy.py. A file is re-run only when its content, the taxonomy, or this prompt changes.
  R6  Calls go through engine/llm.call_json (working posture, allowed providers, retries, JSON repair).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

SYSTEM_DIR = next(p for p in Path(__file__).resolve().parents if (p / "_system").is_dir()) / "_system"
sys.path.insert(0, str(SYSTEM_DIR))
from engine import llm  # noqa: E402

FRONT = Path(__file__).resolve().parents[1]
INBOX, OUTBOX = FRONT / "INBOX", FRONT / "OUTBOX"
TAXONOMY = SYSTEM_DIR / "config" / "canonization_taxonomy.json"
CACHE = OUTBOX / "_cache.jsonl"
PROMPT_VERSION = "104-v3"
OBJECT_CODES = {"CLAIM": "02A", "EVIDENCE": "02B", "PROOF": "02C", "PROCESS": "02D", "AXIOM_DEFINITION": "02I",
                "BRIDGE": "02E", "PREDICTION": "02F", "OBJECTION": "02G", "RULING": "02H"}
EXCERPT_HEAD, EXCERPT_TAIL = 12000, 2000
SKIP_DIRS = {".git", ".obsidian", ".trash", "__pycache__", "node_modules", ".lake"}
SKIP_NAMES = {".fisnote", ".gitignore", "desktop.ini", "thumbs.db"}
PROSE = {".md", ".txt", ".html", ".htm", ".lean", ".tex", ".rst"}

EXT_RULES = [
    ({".py", ".ps1", ".bat", ".cmd", ".js", ".ts", ".rs", ".sh", ".ahk", ".css"}, "01I", 0.9, "code/tool extension"),
    ({".json", ".jsonl", ".csv", ".tsv", ".yaml", ".yml", ".sqlite", ".db", ".parquet", ".xlsx", ".xls"},
     "01J", 0.85, "data extension"),
    ({".mp3", ".wav", ".m4a", ".mp4", ".mov", ".webm", ".srt", ".vtt", ".png", ".jpg", ".jpeg", ".gif",
      ".webp", ".svg"}, "01D", 0.85, "media/transcript extension"),
    ({".pdf", ".epub"}, "01C", 0.6, "document binary, usually a source"),
]
NAME_RULES = [
    (r"(receipt|_log\b|sort_log|migration|changelog|undo_)", "01Y", 0.75, "operations/receipt name"),
    (r"(^prompt|_prompt|prompt\.md$|session|chat_export)", "01H", 0.7, "AI prompt/session name"),
    (r"template", "01G", 0.7, "template name"),
    (r"(^untitled|kanban)", "01K", 0.7, "draft/untitled name"),
]


def taxonomy() -> tuple[dict, str, str]:
    raw = TAXONOMY.read_bytes()
    data = json.loads(raw)
    cats = {c["code"]: c for c in data["categories"]}
    lines = []
    for c in data["categories"]:
        excl = "; ".join(f"{e['item']} -> {','.join(e['route_to']) or '?'}" for e in c["does_not_go_here"])
        lines.append(f"{c['code']} {c['title']} | GOES: {c['goes_here']}" + (f" | NOT: {excl}" if excl else ""))
    return cats, "\n".join(lines), hashlib.sha256(raw).hexdigest()[:16]


SYSTEM_PROMPT = """You classify one document into the 12_CANONIZATION taxonomy. Return only JSON.

Routing rule:
- If it communicates, illustrates, documents, or supports publication -> a 01 code.
- If it asserts, supports, proves, tests, challenges, predicts, or adjudicates a load-bearing proposition -> a 02 code.
- 01N-01P and 02J-02O are collection-level packets (series, doctrine libraries, worldviews, cumulative cases, ...).
- NEVER assign a 03 code: canon requires David's recorded ruling. If unsure, use 00.
- One paper is not one category: give the file ONE primary code, then list the candidate objects INSIDE it.
- A whole paper, article, chapter, argument document, or report is 01A (reader-facing) or 01B (support paper),
  even when it argues hard: its load-bearing claims go in candidate_objects, not in the primary code.
  Use a 02 primary code ONLY when the file itself IS one governed object (a single claim, evidence record,
  proof, or process record) or one collection packet (02J-02O), or a ruling/governance record (02H, 02Z).

Candidate objects: up to 8 of the most load-bearing. ATOM types: CLAIM (02A), EVIDENCE (02B), PROOF (02C),
PROCESS (02D), AXIOM_DEFINITION (02I, proposed type). Relation types: BRIDGE (02E), PREDICTION (02F),
OBJECTION (02G), RULING (02H). "quote" must be copied VERBATIM from the excerpt
(at most 40 words). Do not invent objects to fill the list; an empty list is a valid answer.

JSON shape:
{"primary_code": "01A", "secondary_codes": ["02K"], "confidence": 0.0-1.0,
 "reason": "one sentence citing what in the text decided it",
 "candidate_objects": [{"type": "CLAIM", "code": "02A", "quote": "...", "note": "why it is load-bearing"}],
 "open_questions": ["anything that blocked a confident answer"]}

TAXONOMY (code title | GOES: what goes here | NOT: what does not, and where it goes instead):
"""


def norm(s: str) -> str:
    """Compare quotes on words, not markdown: drop emphasis, bullets, quote bars, headings, code ticks."""
    s = re.sub(r"[*_`>#|\\]", " ", s)
    s = re.sub(r"(?m)^\s*[-+]\s+", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def read_excerpt(path: Path) -> tuple[str, bool]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() in (".html", ".htm"):
        text = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", text)
        text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    if len(text) <= EXCERPT_HEAD + EXCERPT_TAIL:
        return text, False
    return text[:EXCERPT_HEAD] + "\n\n[... middle omitted ...]\n\n" + text[-EXCERPT_TAIL:], True


def rule_for(path: Path) -> tuple[str, float, str] | None:
    ext, name = path.suffix.lower(), path.name.lower()
    for exts, code, conf, why in EXT_RULES:
        if ext in exts:
            return code, conf, why
    if ext in PROSE:
        for pattern, code, conf, why in NAME_RULES:
            if re.search(pattern, name):
                return code, conf, why
        return None
    return "00", 0.3, f"unhandled extension {ext or '(none)'}"


def gather(paths: list[Path]) -> list[Path]:
    out = []
    for p in paths:
        if p.is_file():
            out.append(p)
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and not (set(f.parts) & SKIP_DIRS) and f.name.lower() not in SKIP_NAMES \
                        and not f.name.endswith(".fisnote"):
                    out.append(f)
    return out


def inbox_paths() -> list[Path]:
    paths = []
    for lst in sorted(INBOX.rglob("*.txt")):
        paths += [Path(line.strip().strip('"')) for line in lst.read_text(encoding="utf-8-sig").splitlines()
                  if line.strip() and not line.startswith("#")]
    return paths


def load_cache() -> dict[str, dict]:
    if not CACHE.exists():
        return {}
    rows = [json.loads(line) for line in CACHE.read_text(encoding="utf-8").splitlines() if line.strip()]
    return {r["cache_key"]: r for r in rows}


def validate(answer: dict, cats: dict, excerpt: str) -> dict:
    flags = []
    code = str(answer.get("primary_code", "00")).split("_")[0].upper()
    if code.startswith("03"):
        flags.append("03_requires_david_ruling")
        code = "00"
    if code not in cats:
        flags.append(f"unknown_code:{code}")
        code = "00"
    secondary = [c.split("_")[0].upper() for c in answer.get("secondary_codes", []) or []]
    secondary = [c for c in secondary if c in cats and not c.startswith("03") and c != code]
    excerpt_n = norm(excerpt)
    objects = []
    for obj in (answer.get("candidate_objects") or [])[:8]:
        quote = str(obj.get("quote", ""))
        verbatim = bool(quote) and norm(quote) in excerpt_n
        if not verbatim:
            flags.append("quote_not_verbatim")
        kind = str(obj.get("type", "")).upper()
        if kind not in OBJECT_CODES:
            flags.append(f"unknown_object_type:{kind}")
        objects.append({**obj, "type": kind, "code": OBJECT_CODES.get(kind, obj.get("code", "")),
                        "verbatim": verbatim, "status": "CANDIDATE_DRAFT — NOT ADMITTED"})
    try:
        confidence = max(0.0, min(1.0, float(answer.get("confidence", 0))))
    except (TypeError, ValueError):
        confidence = 0.0
    return {"primary_code": code, "primary_folder": cats[code]["folder"], "secondary_codes": secondary,
            "confidence": confidence, "reason": answer.get("reason", ""), "candidate_objects": objects,
            "open_questions": answer.get("open_questions", []), "flags": sorted(set(flags))}


def classify_llm(path: Path, cats: dict, table: str) -> tuple[dict, dict]:
    excerpt, truncated = read_excerpt(path)
    user = (f"FILE: {path.name}\nFOLDER: {path.parent}\nSIZE: {path.stat().st_size} bytes"
            f"{' (excerpt: head and tail only)' if truncated else ''}\n\n=== EXCERPT ===\n{excerpt}")
    answer, result = llm.call_json([{"role": "system", "content": SYSTEM_PROMPT + table},
                                    {"role": "user", "content": user}],
                                   temperature=0.1, max_tokens=2000, task=f"104:{path.name}",
                                   station="104_CANON_CLASSIFY")
    receipt = llm.receipt(result, file=str(path))
    if answer is None or not isinstance(answer, dict):
        return {"primary_code": "00", "primary_folder": cats["00"]["folder"], "secondary_codes": [],
                "confidence": 0.0, "reason": "", "candidate_objects": [], "open_questions": [],
                "flags": [f"llm_failed:{result.error}"]}, receipt
    out = validate(answer, cats, excerpt)
    out["truncated_excerpt"] = truncated
    return out, receipt


def main() -> int:
    ap = argparse.ArgumentParser(description="Per-document 12_CANONIZATION classifier (dry run by default)")
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="at most this many model calls")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()

    cats, table, tax_hash = taxonomy()
    files = gather([Path(p) for p in args.paths] or inbox_paths())
    if not files:
        print("Nothing to classify: pass a folder/file, or put a .txt list of paths in INBOX.")
        return 1
    cache = load_cache()
    ruled, todo, cached = [], [], []
    for f in files:
        digest = hashlib.sha256(f.read_bytes()).hexdigest()
        key = f"{digest}:{tax_hash}:{PROMPT_VERSION}"
        if key in cache:
            cached.append(cache[key])
            continue
        rule = rule_for(f)
        row = {"file": str(f), "sha256": digest, "cache_key": key, "taxonomy": tax_hash, "prompt": PROMPT_VERSION}
        if rule:
            code, conf, why = rule
            ruled.append({**row, "tier": "rule", "primary_code": code, "primary_folder": cats[code]["folder"],
                          "secondary_codes": [], "confidence": conf, "reason": why, "candidate_objects": [],
                          "open_questions": [], "flags": []})
        else:
            todo.append((f, row))
    if args.limit:
        todo = todo[: args.limit]
    est_tokens = sum(min(f.stat().st_size, (EXCERPT_HEAD + EXCERPT_TAIL) * 2) // 3 + 4500 for f, _ in todo)
    print(f"{len(files)} files | cached {len(cached)} | by rule {len(ruled)} | to the model {len(todo)} "
          f"(~{est_tokens:,} prompt tokens) | taxonomy {tax_hash}")
    for code, n in Counter(r["primary_code"] for r in ruled).most_common():
        print(f"  rule -> {code} {cats[code]['title']}: {n}")
    if not args.apply:
        print("Plan only. Add --apply to classify (nothing on disk changes either way except OUTBOX).")
        return 0

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = OUTBOX / stamp
    run_dir.mkdir(parents=True, exist_ok=True)
    rows = list(ruled)
    receipts = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {pool.submit(classify_llm, f, cats, table): (f, row) for f, row in todo}
        for i, fut in enumerate(as_completed(futures), 1):
            f, row = futures[fut]
            out, rec = fut.result()
            rows.append({**row, "tier": "model", **out})
            receipts.append(rec)
            print(f"  [{i}/{len(todo)}] {out['primary_code']} {out['confidence']:.2f} {f.name}"
                  f"{'  ' + ','.join(out['flags']) if out['flags'] else ''}", flush=True)

    (run_dir / "classifications.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    (run_dir / "receipts.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in receipts), encoding="utf-8")
    with CACHE.open("a", encoding="utf-8") as fh:
        for r in rows:
            if not any(fl.startswith("llm_failed") for fl in r["flags"]):
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    write_summary(run_dir, rows + cached, cats, receipts)
    print(f"wrote {run_dir}")
    return 0


def write_summary(run_dir: Path, rows: list[dict], cats: dict, receipts: list[dict]) -> None:
    by_code = Counter(r["primary_code"] for r in rows)
    objects = Counter(o.get("type", "?") for r in rows for o in r.get("candidate_objects", []))
    tokens = sum(r.get("tokens", 0) for r in receipts)
    lines = ["# 104_CANON_CLASSIFY — run summary", "",
             f"Files: {len(rows)} | model calls: {len(receipts)} | tokens: {tokens:,}",
             "Nothing was moved. Every candidate object is CANDIDATE_DRAFT — NOT ADMITTED.", "",
             "## Where the files go (primary code)", "", "| Code | Folder | Files |", "|---|---|---|"]
    lines += [f"| {c} | {cats[c]['folder']} | {n} |" for c, n in by_code.most_common()]
    lines += ["", "## Candidate objects found inside", "", "| Type | Count |", "|---|---|"]
    lines += [f"| {t} | {n} |" for t, n in objects.most_common()]
    review = [r for r in rows if r.get("flags") or r.get("confidence", 1) < 0.6]
    lines += ["", f"## Needs a look ({len(review)})", "", "| File | Code | Conf. | Flags / reason |", "|---|---|---|---|"]
    lines += [f"| {Path(r['file']).name} | {r['primary_code']} | {r.get('confidence', 0):.2f} | "
              f"{', '.join(r.get('flags', [])) or r.get('reason', '')[:80]} |" for r in review[:200]]
    (run_dir / "SUMMARY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
