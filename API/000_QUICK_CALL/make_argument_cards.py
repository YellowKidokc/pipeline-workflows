"""Turn the TikTok objections into Obsidian argument cards with DeepSeek, then link them and build the collection pages.

Grouping: objections matched to a master question (OBJECTIONS_match.json) share a card; unmatched ones are grouped
by their aggregator cluster (category + theme). About 850 cards.

  python make_argument_cards.py cards [--limit N]   one DeepSeek call per group -> Arguments/Cards/*.md
  python make_argument_cards.py related             adds "Related Arguments" picked from the real card list
  python make_argument_cards.py collections         Arguments/Collections/<Tag>.md from the cards' frontmatter

Every stage skips work already done, so reruns are free and hand-edited cards are never overwritten
(a card is only rewritten by 'related', and only if it has no Related Arguments section yet)."""
import csv, json, os, re, sys, urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import first_principles_qa  # noqa: F401  (loads DEEPSEEK_API_KEY from the Windows user environment)
from ai_group_questions import chat

SRC = r"C:\Users\David\Documents\faiththruphysics.com\Arguments\Frist Principles to God"
CSV = os.path.join(SRC, "06_TIKTOK_OBJECTIONS_AGGREGATED", "all_objections.csv")
MATCH = os.path.join(SRC, "OBJECTIONS_match.json")
MASTER = os.path.join(SRC, "ALL_QUESTIONS_ai.json")
ARGS = r"C:\Users\David\Documents\faiththruphysics.com\First Principles\First Principles\_FIRST_PRINCIPLES\Arguments"
OUT = os.path.join(os.path.dirname(ARGS), "Cards")   # vault moved cards to _FIRST_PRINCIPLES/Cards on 2026-10-30
COLL = os.path.join(ARGS, "Collections")
LINK = "_FIRST_PRINCIPLES/Cards/"
DONE = os.path.join(OUT, "_groups_done.json")       # group key -> card filename
SYSTEM = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "card_prompt.md"), encoding="utf-8").read()
FIELDS = ["sub_type", "strength", "side", "channel", "quote", "steelman", "hidden_premise", "strength_reason",
          "scripture", "scripture_anticipated_it", "honest_gap", "assumes_present_is_final"]
TAGS = ["woke", "emotional", "intellectual", "angry-at-god", "ot-violence", "science", "church-hurt", "hell",
        "other-religions", "evidence"]


def text_chat(system, user, max_tokens=4096):
    url = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/") + "/chat/completions"
    body = {"model": "deepseek-chat", "temperature": 0.4, "max_tokens": max_tokens,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    req = urllib.request.Request(url, json.dumps(body).encode(), {
        "Content-Type": "application/json", "Authorization": "Bearer " + os.environ["DEEPSEEK_API_KEY"]})
    with urllib.request.urlopen(req, timeout=900) as r:
        return json.loads(r.read())["choices"][0]["message"]["content"]


def groups():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
    match = json.load(open(MATCH, encoding="utf-8")) if os.path.exists(MATCH) else {}
    master = {m["id"]: m["question"] for m in json.load(open(MASTER, encoding="utf-8"))["master"]} if os.path.exists(MASTER) else {}
    g = defaultdict(list)
    for r in rows:
        mid = match.get(r["source_file"] + "|" + r["quote"][:80], 0)
        g[f"Q#{mid}" if mid else f'{r["category"]}|{r["theme"]}'].append(r)
    return g, master


def safe(name):
    name = re.sub(r'[\\/:*?"<>|#^\[\]]', "", name).strip().rstrip(".")
    return re.sub(r"\s+", " ", name)[:110]


def cards(limit=None):
    os.makedirs(OUT, exist_ok=True)
    g, master = groups()
    done = json.load(open(DONE, encoding="utf-8")) if os.path.exists(DONE) else {}
    # strongest groups first, so a --limit test run produces the cards that matter most
    todo = sorted((k for k in g if k not in done), key=lambda k: (-max(int(r["strength"] or 0) for r in g[k]), -len(g[k])))
    if limit:
        todo = todo[:limit]
    print(f"{len(g)} groups, {len(done)} done, {len(todo)} to generate")

    def run(key):
        rows = sorted(g[key], key=lambda r: -int(r["strength"] or 0))[:25]   # cap the prompt on big groups
        cats = sorted({r["category"] for r in rows}, key=[r["category"] for r in rows].count, reverse=True)
        head = f"Category: {cats[0]}\n"
        if key.startswith("Q#"):
            head += f'These objections all ask this question: "{master.get(int(key[2:]), "")}"\n'
        user = (head + f"\n{len(g[key])} objections (strongest {len(rows)} shown) as JSON:\n"
                + json.dumps([{f: r[f] for f in FIELDS} for r in rows], ensure_ascii=False, indent=0)
                + "\n\nMerge them into one card. Output the complete markdown file content only.")
        try:
            md = text_chat(SYSTEM, user).strip()
        except Exception as e:
            print("  failed:", key, e)
            return key, None, None
        md = re.sub(r"^```\w*\n|\n```$", "", md).strip()
        title = next((l[2:].strip() for l in md.splitlines() if l.startswith("# ")), key)
        return key, cats[0], md, title

    with ThreadPoolExecutor(8) as ex:
        for res in ex.map(run, todo):
            key, cat, md = res[:3]
            if md is None:
                continue
            os.makedirs(os.path.join(OUT, cat), exist_ok=True)     # cards live in Cards/<CATEGORY>/
            base = cat + "/" + safe(f"{cat} - {res[3]}")
            fn, n = base + ".md", 2
            while os.path.exists(os.path.join(OUT, fn)):           # two groups, same title: never overwrite
                fn, n = f"{base} ({n}).md", n + 1
            open(os.path.join(OUT, fn), "w", encoding="utf-8").write(md + "\n")
            done[key] = fn
            json.dump(done, open(DONE, "w", encoding="utf-8"), indent=0)
            print("  +", fn)


def frontmatter(md):
    m = re.match(r"---\n(.*?)\n---", md, re.S)
    fm, cur = {}, None
    for line in (m.group(1).splitlines() if m else []):
        if re.match(r"^\w[\w_]*:", line):
            cur, _, v = line.partition(":")
            v = v.strip().strip('"')
            fm[cur] = v if v else []
        elif line.strip().startswith("- ") and isinstance(fm.get(cur), list):
            fm[cur].append(line.strip()[2:].strip().strip('"'))
    return fm


def section(md, name):
    m = re.search(rf"## {name}.*?\n(.*?)(?=\n---|\n## |\Z)", md, re.S)
    return m.group(1).strip() if m else ""


def load_cards():
    out = []
    # fn is the path under Cards/, e.g. "HELL_AND_JUDGMENT/HELL_AND_JUDGMENT - ....md"
    paths = [f"{d}/{f}" for d in os.listdir(OUT) if os.path.isdir(os.path.join(OUT, d))
             for f in os.listdir(os.path.join(OUT, d))]
    for fn in sorted(paths + os.listdir(OUT)):
        if fn.endswith(".md") and os.path.isfile(os.path.join(OUT, fn)):
            md = open(os.path.join(OUT, fn), encoding="utf-8").read()
            fm = frontmatter(md)
            title = next((l[2:].strip() for l in md.splitlines() if l.startswith("# ")), fn[:-3])
            out.append({"fn": fn, "md": md, "fm": fm, "title": title,
                        "strength": int(re.sub(r"\D", "", str(fm.get("strength", "0"))) or 0),
                        "tags": fm.get("tags") or [], "reply": section(md, "The Quick Reply")})
    return out


def related():
    cs = load_cards()
    todo = [c for c in cs if "## Related Arguments" not in c["md"]]
    print(f"{len(cs)} cards, {len(todo)} need Related Arguments")
    sys_p = ("You pick related arguments for an apologetics card: the 3-5 other cards that genuinely come up in the SAME "
             "conversation, usually right after this one (the follow-up objection, the sharper version, the pivot). "
             'Only use numbers from the list. Return JSON: {"related": [[<number>, "<one line on how it connects>"], ...]}')

    def run(c):
        # candidates: same tag or same category, strongest first, capped so the prompt stays small
        cand = [o for o in cs if o is not c and (set(o["tags"]) & set(c["tags"]) or o["fm"].get("category") == c["fm"].get("category"))]
        cand = sorted(cand, key=lambda o: -o["strength"])[:200]
        lst = "\n".join(f'{i}. {o["title"]}' for i, o in enumerate(cand, 1))
        try:
            got = chat(sys_p, f'THIS CARD: {c["title"]}\n{c["reply"][:600]}\n\nOTHER CARDS:\n{lst}', 1024)["related"]
        except Exception as e:
            print("  failed:", c["fn"], e)
            return
        lines = []
        for item in got[:5]:
            try:
                o = cand[int(item[0]) - 1]
            except (ValueError, IndexError, TypeError):
                continue
            sq = "⬛" * o["strength"] + "⬜" * (5 - o["strength"])
            lines.append(f'- [[{LINK}{o["fn"][:-3]}|{o["title"]}]] — {item[1]} {sq}')
        if not lines:
            return
        block = "## Related Arguments\n\nThese often come up together or right after this one. Be ready:\n\n" + "\n".join(lines) + "\n\n---\n\n"
        md = c["md"].replace("## Where This Connects", block + "## Where This Connects", 1)
        if md == c["md"]:
            md = c["md"].rstrip() + "\n\n" + block
        open(os.path.join(OUT, c["fn"]), "w", encoding="utf-8").write(md)
        print("  ~", c["fn"])

    with ThreadPoolExecutor(8) as ex:
        list(ex.map(run, todo))


def collections():
    os.makedirs(COLL, exist_ok=True)
    cs = load_cards()
    for tag in TAGS:
        name = tag.replace("-", " ").title().replace(" ", "-")
        path = os.path.join(COLL, name + ".md")
        if os.path.exists(path) and "<!-- generated -->" not in open(path, encoding="utf-8").read():
            path = os.path.join(COLL, name + " (all cards).md")      # keep hand-written pages like Woke.md
        mine = sorted((c for c in cs if tag in c["tags"]), key=lambda c: (-c["strength"], c["title"]))
        by_cat = defaultdict(list)
        for c in mine:
            by_cat[c["fm"].get("category", "OTHER")].append(c)
        out = [f"---\naliases:\n  - {tag} arguments\n---\n<!-- generated -->\n", f"# {name.replace('-', ' ')} — {len(mine)} cards\n",
               "_Sorted by strength. Generated from the cards' tags by make_argument_cards.py; rerun to refresh._\n"]
        for cat, lst in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
            out += [f"\n---\n\n## {cat.replace('_', ' ').title()}\n", "| Question | Str | Outcome | Key Move |", "|---|---|---|---|"]
            for c in lst:
                first = re.split(r"(?<=[.?!])\s", c["reply"].replace("\n", " "), 1)[0].replace("|", "/")[:160]
                outcome = str(c["fm"].get("outcome", "")).split("—")[0].strip()
                out.append(f'| [[{LINK}{c["fn"][:-3]}\\|{c["title"]}]] | {"⬛" * c["strength"]}{"⬜" * (5 - c["strength"])} | {outcome} | {first} |')
        open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")
        print(f"  {tag}: {len(mine)} cards -> {path}")


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "cards"
    if stage == "cards":
        cards(int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None)
    elif stage == "related":
        related()
    elif stage == "collections":
        collections()
