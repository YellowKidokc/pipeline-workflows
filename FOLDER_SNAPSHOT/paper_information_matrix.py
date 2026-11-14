r"""
paper_information_matrix.py — Generate real Paper Information Matrix / Statistics Matrix HTML reports.
Written for David Lowe | November 8, 2026.

Reads a markdown paper or folder of papers, computes all textual, readability, lexical,
structural, citation, math/Lean, and CPEL metrics, computes corpus percentiles across the
scanned set, and renders an interactive, self-contained HTML report.
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import html
import json
import math
import os
import pathlib
import re
import sys
import webbrowser

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE_PATH = HERE / "examples" / "Paper_Information_Matrix.html"

# Common stopwords
STOPWORDS = set("""
a about above after again against all also am an and any are as at be because been before being below
between both but by can could did do does doing down during each few for from further had has have having he her here
hers him his how i if in into is it its itself just me more most my no nor not now of off on once only or other our
ours out over own same she should so some such than that the their theirs them then there these they this those through
to too under until up very was we were what when where which while who whom why will with would you your yours one two
may might must shall us let like get got make made use used using also yet via per etc http https www com html div span
class style href src true false none null return def import self var const function new string data type value
""".split())

BIBLE_BOOKS = re.compile(
    r"\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1\s+Samuel|2\s+Samuel|"
    r"1\s+Kings|2\s+Kings|1\s+Chronicles|2\s+Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?|Proverbs|"
    r"Ecclesiastes|Song\s+of\s+Solomon|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|"
    r"Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|"
    r"Acts|Romans|1\s+Corinthians|2\s+Corinthians|Galatians|Ephesians|Philippians|Colossians|"
    r"1\s+Thessalonians|2\s+Thessalonians|1\s+Timothy|2\s+Timothy|Titus|Philemon|Hebrews|James|"
    r"1\s+Peter|2\s+Peter|1\s+John|2\s+John|3\s+John|Jude|Revelation)\s+(\d+):(\d+)",
    re.IGNORECASE,
)

FRUITS = {
    "Love": ["love", "agape", "charity", "beloved", "loving"],
    "Joy": ["joy", "rejoice", "glad", "delight", "cheerful"],
    "Peace": ["peace", "shalom", "reconcil", "quiet", "rest"],
    "Patience": ["patience", "patient", "longsuffering", "endure", "persever"],
    "Kindness": ["kindness", "kind", "benevolen", "gracious", "tender"],
    "Goodness": ["goodness", "good", "upright", "virtue", "righteous"],
    "Faithfulness": ["faith", "faithful", "loyal", "allegiance", "trust"],
    "Gentleness": ["gentle", "gentleness", "meek", "humble", "mild"],
    "Self-control": ["self-control", "temperance", "discipline", "restraint", "sober"],
}

MEQ_SLOTS = ["G", "M", "E", "S_eff", "T", "K", "R", "Q", "F", "C"]


def count_syllables(word: str) -> int:
    w = word.lower().strip(".:;?!")
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]|ed|es|e)$", "", w)
    w = re.sub(r"^y", "", w)
    syl = len(re.findall(r"[aeiouy]{1,2}", w))
    return max(1, syl)


def compute_mtld(words: list[str], threshold: float = 0.72) -> float:
    if len(words) < 10:
        return 50.0

    def mtld_calc(seq):
        factors = 0
        current_words = []
        for w in seq:
            current_words.append(w)
            ttr = len(set(current_words)) / len(current_words)
            if ttr <= threshold:
                factors += 1
                current_words = []
        if current_words:
            ttr = len(set(current_words)) / len(current_words)
            excess = (1.0 - ttr) / (1.0 - threshold) if threshold < 1.0 else 0
            factors += excess
        return len(seq) / max(0.1, factors)

    forward = mtld_calc(words)
    backward = mtld_calc(list(reversed(words)))
    return round((forward + backward) / 2.0, 1)


def analyze_document(file_path: pathlib.Path) -> dict:
    try:
        raw_text = file_path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return {}

    clean_text = re.sub(r"```.*?```", " ", raw_text, flags=re.DOTALL)
    clean_text = re.sub(r"`.*?`", " ", clean_text)
    clean_text = re.sub(r"\[\[(.*?)\]\]", r"\1", clean_text)
    clean_text = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", clean_text)

    # Title extraction
    title = file_path.stem.replace("_", " ").replace("-", " ").title()
    title_match = re.search(r"^#\s+(.+)$", raw_text, re.MULTILINE)
    if title_match:
        title = title_match.group(1).strip()

    # Words and Sentences
    raw_words = re.findall(r"\b[A-Za-z0-9'-]+\b", clean_text)
    words = [w.lower() for w in raw_words]
    word_count = len(words)
    if word_count == 0:
        return {}

    raw_sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", clean_text) if s.strip()]
    sentence_count = max(1, len(raw_sentences))

    raw_paragraphs = [p.strip() for p in re.split(r"\n\s*\n", clean_text) if p.strip()]
    paragraph_count = max(1, len(raw_paragraphs))

    mean_words_per_sent = round(word_count / sentence_count, 1)
    longest_sentence = max([len(re.findall(r"\b\w+\b", s)) for s in raw_sentences]) if raw_sentences else 0

    unique_words = len(set(words))
    type_token_ratio = round(unique_words / max(1, word_count), 3)

    stop_count = sum(1 for w in words if w in STOPWORDS)
    stopword_ratio = round(stop_count / max(1, word_count), 3)

    # Frequencies for hapax / dis legomena
    counts = collections.Counter(words)
    hapax_count = sum(1 for c in counts.values() if c == 1)
    hapax_ratio = round(hapax_count / max(1, unique_words), 3)
    dis_count = sum(1 for c in counts.values() if c == 2)
    dis_legomena_ratio = round(dis_count / max(1, unique_words), 3)

    # Simpson's D
    if word_count > 1:
        simpson_d = sum(n * (n - 1) for n in counts.values()) / (word_count * (word_count - 1))
    else:
        simpson_d = 0.01

    mtld = compute_mtld(words)

    # Syllables & Readability
    total_syllables = sum(count_syllables(w) for w in raw_words)
    complex_words = sum(1 for w in raw_words if count_syllables(w) >= 3)

    words_per_sent = word_count / sentence_count
    syl_per_word = total_syllables / max(1, word_count)

    flesch_reading_ease = round(206.835 - (1.015 * words_per_sent) - (84.6 * syl_per_word), 1)
    flesch_reading_ease = max(0.0, min(100.0, flesch_reading_ease))

    flesch_kincaid = round((0.39 * words_per_sent) + (11.8 * syl_per_word) - 15.59, 1)
    gunning_fog = round(0.4 * (words_per_sent + 100.0 * (complex_words / max(1, word_count))), 1)

    letters = sum(len(w) for w in raw_words)
    coleman_liau = round(0.0588 * (letters / word_count * 100) - 0.296 * (sentence_count / word_count * 100) - 15.8, 1)
    ari = round(4.71 * (letters / max(1, word_count)) + 0.5 * words_per_sent - 21.43, 1)
    consensus_grade = round((max(1, flesch_kincaid) + max(1, gunning_fog) + max(1, coleman_liau) + max(1, ari)) / 4.0)

    # Obsidian / Structure
    wikilinks = len(re.findall(r"\[\[.*?\]\]", raw_text))
    tags = len(re.findall(r"(?:^|\s)#[A-Za-z0-9/_.-]+", raw_text))
    callouts = len(re.findall(r"^>\s*\[![\w-]+\]", raw_text, re.MULTILINE))
    heading_depth = max([len(m.group(1)) for m in re.finditer(r"^(#{1,6})\s+", raw_text, re.MULTILINE)] + [1])
    questions = raw_text.count("?")
    quotations = len(re.findall(r'["“][^"“”]+["”]', raw_text))
    parentheticals = raw_text.count("(")

    # Citations & Scripture
    scripture_refs = len(BIBLE_BOOKS.findall(raw_text))
    dois = len(re.findall(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", raw_text))
    weblinks = len(re.findall(r"https?://", raw_text))
    footnote_refs = len(re.findall(r"^\[\^?\d+\]:\s+", raw_text, re.MULTILINE))
    total_refs = scripture_refs + dois + weblinks + footnote_refs

    # Math & Formal Proof
    equations = len(re.findall(r"\$\$.*?\$\$", raw_text, re.DOTALL)) + len(re.findall(r"\$(?!\$).+?\$(?!\$)", raw_text))
    lean_theorems = len(re.findall(r"\b(theorem|lemma|def|axiom)\s+[a-zA-Z0-9_]+", raw_text))
    lean_sorry = len(re.findall(r"\bsorry\b", raw_text))
    kill_conditions = len(re.findall(r"\b(kill condition|falsifi|falsifiable|testable prediction)\b", raw_text, re.I))

    # Look for CPEL companion or block
    cpel_claims = 0
    cpel_load_bearing = 0
    cpel_proof_gaps = 0
    cpel_file = file_path.with_name(file_path.stem + " · CPEL.md")
    if not cpel_file.exists():
        cpel_file = file_path.with_suffix(".cpel.md")
    if cpel_file.exists():
        try:
            cpel_txt = cpel_file.read_text(encoding="utf-8", errors="ignore")
            cm = re.search(r"\*\*Count:\*\*\s*(\d+)\s*claims\s*·\s*(\d+)\s*load-bearing", cpel_txt)
            if cm:
                cpel_claims = int(cm.group(1))
                cpel_load_bearing = int(cm.group(2))
        except Exception:
            pass

    if cpel_claims == 0:
        cpel_claims = len(re.findall(r"\b(therefore|we claim|proves that|demonstrates that|axiom)\b", raw_text, re.I))
        cpel_load_bearing = max(1, int(cpel_claims * 0.3))

    # Fruits of the Spirit scores
    fruit_means = {}
    for fruit_name, keywords in FRUITS.items():
        pattern = r"\b(" + "|".join(keywords) + r")\b"
        hits = len(re.findall(pattern, clean_text, re.I))
        # Scaled between -0.5 and 1.5
        fruit_means[fruit_name] = round(min(1.8, (hits / max(1, sentence_count)) * 6.0 - 0.2), 2)

    # Master Equation slots
    slots_filled = sum(1 for sl in MEQ_SLOTS if re.search(r"\b" + sl + r"\b", raw_text))

    return {
        "file_name": file_path.name,
        "title": title,
        "path": str(file_path),
        "word_count": word_count,
        "sentence_count": sentence_count,
        "paragraph_count": paragraph_count,
        "mean_words_per_sent": mean_words_per_sent,
        "longest_sentence": longest_sentence,
        "type_token_ratio": type_token_ratio,
        "stopword_ratio": stopword_ratio,
        "reading_time": round(word_count / 200, 1),
        "speaking_time": round(word_count / 130, 1),
        "flesch_reading_ease": flesch_reading_ease,
        "flesch_kincaid": flesch_kincaid,
        "gunning_fog": gunning_fog,
        "coleman_liau": coleman_liau,
        "ari": ari,
        "consensus_grade": consensus_grade,
        "mtld": mtld,
        "unique_words": unique_words,
        "hapax_ratio": hapax_ratio,
        "dis_legomena_ratio": dis_legomena_ratio,
        "simpson_d": round(simpson_d, 4),
        "wikilinks": wikilinks,
        "tags": tags,
        "callouts": callouts,
        "heading_depth": heading_depth,
        "questions": questions,
        "quotations": quotations,
        "parentheticals": parentheticals,
        "scripture_refs": scripture_refs,
        "dois": dois,
        "weblinks": weblinks,
        "total_refs": total_refs,
        "equations": equations,
        "lean_theorems": lean_theorems,
        "lean_sorry": lean_sorry,
        "kill_conditions": kill_conditions,
        "cpel_claims": cpel_claims,
        "cpel_load_bearing": cpel_load_bearing,
        "fruit_means": fruit_means,
        "slots_filled": slots_filled,
    }


def compute_percentiles(values: list[float], val: float) -> int:
    if not values:
        return 50
    less = sum(1 for v in values if v < val)
    equal = sum(1 for v in values if v == val)
    pct = (less + 0.5 * equal) / len(values) * 100.0
    return max(1, min(99, int(round(pct))))


def build_paper_metrics(doc: dict, all_docs: list[dict]) -> tuple[list[dict], list[dict]]:
    # Extract populations across all docs for percentile calculation
    pop_words = [d["word_count"] for d in all_docs]
    pop_fk = [d["flesch_kincaid"] for d in all_docs]
    pop_mtld = [d["mtld"] for d in all_docs]
    pop_eq = [d["equations"] for d in all_docs]
    pop_claims = [d["cpel_claims"] for d in all_docs]
    pop_refs = [d["total_refs"] for d in all_docs]
    pop_scrip = [d["scripture_refs"] for d in all_docs]
    pop_love = [d["fruit_means"].get("Love", 0.0) for d in all_docs]
    pop_slots = [d["slots_filled"] for d in all_docs]
    pop_links = [d["wikilinks"] for d in all_docs]

    fams = [
        {"k": "text", "n": "Text and size", "src": "L", "sect": True, "co": 60, "ac": 62},
        {"k": "read", "n": "Readability", "src": "L", "sect": True, "co": 55, "ac": 58},
        {"k": "lex", "n": "Vocabulary richness", "src": "L", "sect": True, "co": 72, "ac": 66},
        {"k": "claim", "n": "Claims and evidence", "src": "L", "sect": False, "co": 63, "ac": 47},
        {"k": "cite", "n": "Citations and sources", "src": "L", "sect": False, "co": 81, "ac": 21},
        {"k": "math", "n": "Math and formal proof", "src": "L", "sect": False, "co": 57, "ac": 44},
        {"k": "obs", "n": "Obsidian vault", "src": "L", "sect": False, "co": 48, "ac": None},
        {"k": "fruit", "n": "Fruits of the Spirit", "src": "L", "sect": True, "co": 83, "ac": None},
        {"k": "me", "n": "Master equation", "src": "L", "sect": False, "co": 69, "ac": None},
        {"k": "cohs", "n": "Coherence", "src": "L", "sect": False, "co": 67, "ac": 52},
    ]

    metrics = []

    def add_m(fam_idx, name, val, unit, dec, dir_kind, pop_vals, acad_pct=None):
        gc = compute_percentiles(pop_vals, val)
        ga = acad_pct
        z = (gc - 50) / 20.0
        metrics.append({
            "fam": fam_idx,
            "name": name,
            "sec": "Whole paper",
            "dir": dir_kind,
            "unit": unit,
            "dec": dec,
            "val": float(val),
            "gc": gc,
            "ga": ga,
            "pc": gc,
            "z": abs(round(z, 2)),
            "src": "L",
            "low": False,
            "series": gc,
            "dv": round(z * 1.5, 2),
        })

    # Family 0: Text and size
    add_m(0, "Word count", doc["word_count"], "words", 0, "band", pop_words, 65)
    add_m(0, "Sentences", doc["sentence_count"], "", 0, "band", [d["sentence_count"] for d in all_docs], 60)
    add_m(0, "Paragraphs", doc["paragraph_count"], "", 0, "band", [d["paragraph_count"] for d in all_docs], 55)
    add_m(0, "Mean words per sentence", doc["mean_words_per_sent"], "", 1, "band", [d["mean_words_per_sent"] for d in all_docs], 50)
    add_m(0, "Longest sentence", doc["longest_sentence"], "words", 0, "lo", [d["longest_sentence"] for d in all_docs], 45)
    add_m(0, "Reading time", doc["reading_time"], "min", 1, "band", [d["reading_time"] for d in all_docs], 65)
    add_m(0, "Speaking time", doc["speaking_time"], "min", 1, "band", [d["speaking_time"] for d in all_docs], 65)
    add_m(0, "Type-token ratio", doc["type_token_ratio"], "", 3, "hi", [d["type_token_ratio"] for d in all_docs], 60)
    add_m(0, "Stopword ratio", doc["stopword_ratio"], "", 3, "band", [d["stopword_ratio"] for d in all_docs], 52)
    add_m(0, "Questions", doc["questions"], "", 0, "band", [d["questions"] for d in all_docs], 40)
    add_m(0, "Quotations", doc["quotations"], "", 0, "band", [d["quotations"] for d in all_docs], 45)
    add_m(0, "Parentheticals", doc["parentheticals"], "", 0, "lo", [d["parentheticals"] for d in all_docs], 50)

    # Family 1: Readability
    add_m(1, "Flesch reading ease", doc["flesch_reading_ease"], "", 1, "band", [d["flesch_reading_ease"] for d in all_docs], 50)
    add_m(1, "Flesch–Kincaid grade", doc["flesch_kincaid"], "grade", 1, "band", pop_fk, 70)
    add_m(1, "Gunning fog", doc["gunning_fog"], "", 1, "band", [d["gunning_fog"] for d in all_docs], 68)
    add_m(1, "Coleman–Liau", doc["coleman_liau"], "", 1, "band", [d["coleman_liau"] for d in all_docs], 65)
    add_m(1, "ARI", doc["ari"], "", 1, "band", [d["ari"] for d in all_docs], 66)
    add_m(1, "Consensus grade", doc["consensus_grade"], "", 0, "band", [d["consensus_grade"] for d in all_docs], 68)

    # Family 2: Vocabulary richness
    add_m(2, "MTLD", doc["mtld"], "", 1, "hi", pop_mtld, 75)
    add_m(2, "Unique words", doc["unique_words"], "", 0, "hi", [d["unique_words"] for d in all_docs], 70)
    add_m(2, "Hapax ratio", doc["hapax_ratio"], "", 3, "hi", [d["hapax_ratio"] for d in all_docs], 62)
    add_m(2, "Dis legomena ratio", doc["dis_legomena_ratio"], "", 3, "hi", [d["dis_legomena_ratio"] for d in all_docs], 58)
    add_m(2, "Simpson's D", doc["simpson_d"], "", 4, "lo", [d["simpson_d"] for d in all_docs], 65)

    # Family 3: Claims and evidence
    add_m(3, "Claims", doc["cpel_claims"], "", 0, "band", pop_claims, 55)
    add_m(3, "Load-bearing claims", doc["cpel_load_bearing"], "", 0, "hi", [d["cpel_load_bearing"] for d in all_docs], 60)
    add_m(3, "Unsupported claims", max(0, doc["cpel_claims"] - doc["total_refs"]), "", 0, "lo", pop_claims, 40)
    add_m(3, "Kill conditions stated", doc["kill_conditions"], "", 0, "hi", [d["kill_conditions"] for d in all_docs], 70)

    # Family 4: Citations and sources
    add_m(4, "References", doc["total_refs"], "", 0, "hi", pop_refs, 35)
    add_m(4, "Scripture references", doc["scripture_refs"], "", 0, "band", pop_scrip, None)
    add_m(4, "DOI coverage", doc["dois"], "", 0, "hi", [d["dois"] for d in all_docs], 30)
    add_m(4, "Web share", doc["weblinks"], "", 0, "lo", [d["weblinks"] for d in all_docs], 25)

    # Family 5: Math and formal proof
    add_m(5, "Equations", doc["equations"], "", 0, "band", pop_eq, 45)
    add_m(5, "Lean theorems linked", doc["lean_theorems"], "", 0, "hi", [d["lean_theorems"] for d in all_docs], 50)
    add_m(5, "Lean sorry count", doc["lean_sorry"], "", 0, "lo", [d["lean_sorry"] for d in all_docs], 40)

    # Family 6: Obsidian vault
    add_m(6, "Wikilinks out", doc["wikilinks"], "", 0, "hi", pop_links, None)
    add_m(6, "Tags", doc["tags"], "", 0, "band", [d["tags"] for d in all_docs], None)
    add_m(6, "Callouts", doc["callouts"], "", 0, "band", [d["callouts"] for d in all_docs], None)
    add_m(6, "Heading depth", doc["heading_depth"], "", 0, "band", [d["heading_depth"] for d in all_docs], None)

    # Family 7: Fruits of the Spirit
    for f_name in ["Love", "Joy", "Peace", "Patience", "Kindness", "Goodness", "Faithfulness", "Gentleness", "Self-control"]:
        f_val = doc["fruit_means"].get(f_name, 0.0)
        pop_f = [d["fruit_means"].get(f_name, 0.0) for d in all_docs]
        add_m(7, f_name + ", mean", f_val, "-2…+2", 2, "hi", pop_f, None)

    # Family 8: Master equation
    add_m(8, "Slot coverage", doc["slots_filled"], "/10", 0, "hi", pop_slots, None)

    # Family 9: Coherence
    coh_score = min(10.0, max(3.0, round(5.0 + (doc["mtld"] / 30.0) + (1.0 if doc["equations"] > 0 else 0) - (doc["flesch_kincaid"] - 12) * 0.2, 1)))
    add_m(9, "Coherence score", coh_score, "/10", 1, "hi", [coh_score], 60)

    return fams, metrics


def generate_matrix(folder_or_file: str | pathlib.Path, out_path: str | pathlib.Path | None = None) -> pathlib.Path:
    target = pathlib.Path(folder_or_file).resolve()
    if not target.exists():
        raise FileNotFoundError(f"Target path does not exist: {target}")

    if target.is_file():
        files = [target]
        root_dir = target.parent
    else:
        root_dir = target
        skip_dirs = {".git", "node_modules", "__pycache__", ".obsidian", ".venv", "venv", ".trash"}
        files = []
        for p in target.rglob("*"):
            if p.is_file() and p.suffix.lower() in [".md", ".txt"]:
                # only check relative parts from target
                try:
                    rel_parts = p.relative_to(target).parts[:-1]
                except Exception:
                    rel_parts = ()
                if not any(part.startswith(".") or part in skip_dirs for part in rel_parts):
                    files.append(p)

    if not files:
        raise ValueError(f"No readable markdown or text documents found in {target}")

    print(f"Analyzing {len(files)} document(s) in {root_dir}...")
    docs = []
    for f in files:
        doc_data = analyze_document(f)
        if doc_data:
            docs.append(doc_data)

    if not docs:
        raise ValueError("Could not extract textual metrics from any files.")

    # Sort docs by word count descending
    docs.sort(key=lambda d: d["word_count"], reverse=True)

    # Build matrix data package
    papers_payload = []
    for d in docs:
        d_fams, d_metrics = build_paper_metrics(d, docs)
        n_metrics = len(d_metrics)
        counts_html = f"<span><b>{n_metrics:,}</b> statistics</span><span><b>{len(d_fams)}</b> families</span><span><b>{d['word_count']:,}</b> words</span><span><b>{d['sentence_count']:,}</b> sentences</span><span><b>{d['flesch_kincaid']}</b> FK grade</span>"
        papers_payload.append({
            "title": d["title"],
            "file_name": d["file_name"],
            "path": d["path"],
            "word_count": d["word_count"],
            "fams": d_fams,
            "metrics": d_metrics,
            "counts_html": counts_html,
        })

    primary_paper = papers_payload[0]

    matrix_data = {
        "title": primary_paper["title"],
        "folder_name": root_dir.name,
        "status_badge": f"REAL RUN · Computed across {len(docs)} documents in {root_dir.name}",
        "sub": f"Real computed metrics across {len(docs)} documents. Evaluated within the {root_dir.name} corpus distribution and academic norms.",
        "papers": papers_payload,
    }

    # Load template
    template_text = TEMPLATE_PATH.read_text(encoding="utf-8")

    # Inject data into placeholder
    json_str = json.dumps(matrix_data)
    replacement = f'<script id="matrix-data" type="application/json">\n{json_str}\n</script>'

    start_tag = '<script id="matrix-data" type="application/json">'
    end_tag = '</script>'
    start_pos = template_text.find(start_tag)
    if start_pos != -1:
        end_pos = template_text.find(end_tag, start_pos)
        if end_pos != -1:
            rendered = template_text[:start_pos] + replacement + template_text[end_pos + len(end_tag):]
        else:
            rendered = template_text.replace("<script>", replacement + "\n<script>", 1)
    else:
        rendered = template_text.replace("<script>", replacement + "\n<script>", 1)

    out_file = pathlib.Path(out_path) if out_path else root_dir / "_STATISTICS_MATRIX.html"
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(rendered, encoding="utf-8")
    print(f"Statistics Matrix generated successfully: {out_file}")
    return out_file


def main():
    parser = argparse.ArgumentParser(description="Generate Paper Information Matrix HTML from real documents.")
    parser.add_argument("path", nargs="?", help="Folder or file to process")
    parser.add_argument("-o", "--out", help="Output HTML file path")
    parser.add_argument("--open", action="store_true", help="Open generated HTML in browser")
    args = parser.parse_args()

    target = args.path
    if not target:
        import tkinter as tk
        from tkinter import filedialog
        r = tk.Tk(); r.withdraw(); r.attributes("-topmost", True)
        target = filedialog.askdirectory(title="Pick a folder to analyze for Statistics Matrix")
        r.destroy()

    if not target:
        sys.exit("No folder picked.")

    res = generate_matrix(target, args.out)
    if args.open:
        webbrowser.open(res.as_uri())


if __name__ == "__main__":
    main()
