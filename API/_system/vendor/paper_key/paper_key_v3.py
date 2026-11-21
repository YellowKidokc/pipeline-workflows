"""Paper Key v3 - Master Equation name + one slot per paragraph.
Portable: drop files in V3_INBOX next to this script, run it. Needs DEEPSEEK_API_KEY (env var, or Windows user env).
Changes from v2:
  - Python splits the paragraphs itself, so every paragraph gets a numbered slot. Nothing can drop out silently.
  - Names and framework terms are KEPT (new work can't be pointed at; it has to be written down).
  - Each slot gets a NEW field: the one thing this paragraph adds that a model couldn't already know.
  - Layer 2 Master Equation name stays as the signature line.
  - Blind test: rebuild + 10 questions answered from the key only, graded against the source.
Output: V3_OUT/<name>__V3.md (readable) and <name>__V3.json (for other scripts).
"""
import os, json, re, pathlib, urllib.request, concurrent.futures as cf
sys_path = pathlib.Path(__file__).resolve().parent
import sys; sys.path.insert(0, str(sys_path))
import kjv_lookup   # local KJV text; the model never supplies verse wording

ROOT = pathlib.Path(__file__).resolve().parent
import sys
IN = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "V3_INBOX"   # optional: folder to key
OUT = ROOT / "V3_OUT"
BATCH = 12          # paragraphs per model call
MIN_WORDS = 8       # shorter blocks (headings, stray lines) merge into the next paragraph
VARS = "G grace, M motion, E energy, S entropy, T time, K knowledge, R relationship, Q quantum/uncertainty, F faith/trust, C coherence"
PAIRS = "[G.C] [M.F] [E.Q] [S.R] [T.K]"

# Provider: OpenRouter if OPENROUTER_API_KEY is set, else DeepSeek direct. Override model with PAPER_KEY_MODEL.
def envkey(name):
    k = os.environ.get(name)
    if not k:
        try:
            import winreg
            k = winreg.QueryValueEx(winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment"), name)[0]
        except Exception: return None
    return k.strip()
# PAPER_KEY_PROVIDER=deepseek forces DeepSeek direct; =openrouter forces OpenRouter; unset = DeepSeek if its key exists.
PROV = os.environ.get("PAPER_KEY_PROVIDER", "deepseek" if envkey("DEEPSEEK_API_KEY") else "openrouter").lower()
K = envkey("OPENROUTER_API_KEY") if PROV == "openrouter" else None
if K: URL, MODEL = "https://openrouter.ai/api/v1/chat/completions", os.environ.get("PAPER_KEY_MODEL", "deepseek/deepseek-v4.1-flash")
else: K, URL, MODEL = envkey("DEEPSEEK_API_KEY"), "https://api.deepseek.com/chat/completions", os.environ.get("PAPER_KEY_MODEL", "deepseek-chat")

def ask(p, t=0.2, mx=24000):
    b = {"model": MODEL, "temperature": t, "max_tokens": mx, "messages": [{"role": "user", "content": p}]}
    if "openrouter" in URL: b["reasoning"] = {"effort": "low"}   # keep thinking from eating the output budget
    else: b["max_tokens"] = min(mx, 8192)                        # DeepSeek direct caps output at 8192
    r = urllib.request.Request(URL, json.dumps(b).encode(),
                               {"Content-Type": "application/json", "Authorization": "Bearer " + K})
    for attempt in range(3):   # some providers occasionally return empty content; retry
        try:
            r = urllib.request.Request(URL, json.dumps(b).encode(),
                                       {"Content-Type": "application/json", "Authorization": "Bearer " + K})
            c = json.loads(urllib.request.urlopen(r, timeout=900).read())["choices"][0]["message"].get("content")
            if c and c.strip(): return c
        except Exception as e:
            if attempt == 2: raise
    raise RuntimeError("model returned empty content 3 times")

def paragraphs(text):
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)          # drop YAML front matter
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
    out, carry = [], ""
    for b in blocks:
        b = (carry + "\n" + b).strip() if carry else b
        if len(b.split()) < MIN_WORDS: carry = b; continue
        out.append(b); carry = ""
    if carry: out.append(carry)
    return out

def jload(s):
    i = min([x for x in (s.find("{"), s.find("[")) if x >= 0])
    s = s[i:]
    s = s[: max(s.rfind("}"), s.rfind("]")) + 1]
    return json.loads(s)

HEAD = f"""Read the whole source. Return JSON only:
{{"format": "paper/book chapter/article/blog/dossier/story/HTML", "domain": "...", "genre": "...", "register": "...",
 "chi": {{"G":0,"M":0,"E":0,"S":0,"T":0,"K":0,"R":0,"Q":0,"F":0,"C":0}},
 "chi_reasons": {{"G":"6 words", "...": "..."}},
 "name": "3-6 word signature of the work",
 "thesis": "one sentence: what the whole piece is for"}}
Score each variable 0-10: {VARS}. Keep proper names and framework terms.
SPREAD RULE: the scores must discriminate. Exactly three variables score 8-10 (the work's real signature), at most three score 4-7, the rest 0-3. Never give most variables the same score.
SOURCE:
"""

SLOT = """You are filling numbered slots, one per paragraph. Return a JSON list with exactly one object per paragraph, same numbers, same order:
{"p": number, "keywords": ["3-6 terms, keep names and framework terms"], "function": "setup/scene/turn/claim/evidence/objection/dialogue/reveal/resolution/definition/transition",
 "truth": "fictional/personal/mechanical/falsifiable/theological/normative", "dominant": "exactly one of G M E S T K R Q F C",
 "new": "the one thing this paragraph adds that a model could not already know from general knowledge (or 'restates')",
 "verbatim": ["items of any list or named set, numbers, labels and coined terms, copied exactly; each item 1-6 words; never a whole sentence; [] if none"],
 "scripture": ["every Bible passage this paragraph cites, quotes or clearly alludes to, as a reference like 'Genesis 3:1' or 'John 1:1-3'; [] if none"]}
Context for the whole work: THESIS
PARAGRAPHS:
"""

def me_name(chi):
    lit = " ".join(f"{v}{round(chi.get(v,0)/10*3)}" for v in "GMESTKRQFC" if round(chi.get(v,0)/10*3) > 0)
    return f"{lit} :: {PAIRS}"

def run(p):
    src = p.read_text(encoding="utf-8", errors="replace")
    paras = paragraphs(src)
    head = jload(ask(HEAD + src[:60000]))
    batches = [paras[i:i + BATCH] for i in range(0, len(paras), BATCH)]
    def fill(bi):
        start = bi * BATCH
        body = "\n\n".join(f"[P{start + j + 1}] {t}" for j, t in enumerate(batches[bi]))
        return jload(ask(SLOT.replace("THESIS", head.get("thesis", "")) + body))
    with cf.ThreadPoolExecutor(max_workers=min(30, len(batches) or 1)) as ex:
        filled = [s for r in ex.map(fill, range(len(batches))) for s in r]
    got = {int(s.get("p", 0)): s for s in filled}
    slots = [got.get(i + 1, {"p": i + 1, "keywords": [], "function": "EMPTY", "truth": "", "dominant": "", "new": "SLOT NOT FILLED"})
             for i in range(len(paras))]
    empty = [s["p"] for s in slots if s["function"] == "EMPTY"]

    # SCRIPTURE: references found in the paragraph text itself (cited), plus model-identified allusions.
    # Verse TEXT always comes from the local KJV file, never from the model.
    for s, text in zip(slots, paras):
        found = {r[0]: (r, "cited") for r in kjv_lookup.find_refs(text)}
        for ref_str in (s.get("scripture") or []):
            r = kjv_lookup.parse_ref(str(ref_str))
            if r and r[0] not in found: found[r[0]] = (r, "allusion, identified by model")
            elif not r: found[str(ref_str)] = (None, "model reference not recognised")
        s["scripture_kjv"] = [{"ref": k, "basis": basis, "kjv": kjv_lookup.lookup(r) if r else None} for k, (r, basis) in found.items()]
    for s in slots:   # dominant must be a Master Equation letter
        d = str(s.get("dominant", "")).strip().upper()[:1]
        s["dominant"] = d if d and d in "GMESTKRQFC" else "?"
    lines = [f"P{s['p']} | {', '.join(s.get('keywords', []))} | {s.get('function','')} | {s.get('truth','')} | {s.get('dominant','')} | NEW: {s.get('new','')}" + (f" | KEEP: {'; '.join(map(str, s.get('verbatim') or []))}" if s.get('verbatim') else "")
             + "".join(f"\n    SCRIPTURE ({v['basis']}): {v['ref']} (KJV) \"{v['kjv'] or 'NOT FOUND IN KJV - check reference'}\"" for v in s.get("scripture_kjv", []))
             for s in slots]
    keytext = (f"FORMAT: {head.get('format')} | DOMAIN: {head.get('domain')} | GENRE: {head.get('genre')} | REGISTER: {head.get('register')}\n"
               f"MASTER EQUATION NAME: {me_name(head.get('chi', {}))}  \"{head.get('name')}\"\nTHESIS: {head.get('thesis')}\n\n" + "\n".join(lines))

    qs = ask("Write 10 questions about this text: 5 on meaning/argument/arc, then 5 on specific details. Numbered, no answers.\n\n" + src[:60000])
    ident = ask("You have only a structured key of a work. 1) Identify it if you can (title/author/chapter, confidence %). 2) Reconstruct its arc in 150 words.\n\nKEY:\n" + keytext, t=0.3)
    ans = ask("Answer from the KEY only. Infer where reasonable; say UNKNOWN only if the key gives no basis.\n\nKEY:\n" + keytext + "\n\nQUESTIONS:\n" + qs, t=0.3)
    g = ask("Grade each answer against the source: CORRECT/PARTIAL/WRONG/UNKNOWN with one line. Then exactly these lines:\nMEANING SCORE x/5\nDETAIL SCORE x/5\n(PARTIAL=0.5) and MISSING: what the key lacked.\n\nSOURCE:\n"
            + src[:60000] + "\n\nQ:\n" + qs + "\n\nA:\n" + ans)

    sw, kw = len(src.split()), len(keytext.split())
    md = [f"# {p.stem}", f"Source words: {sw} | Key words: {kw} ({kw*100//max(sw,1)}%) | Paragraphs: {len(paras)} | Empty slots: {empty or 'none'}",
          "## KEY", keytext, "## CHI REASONS", json.dumps(head.get("chi_reasons", {}), indent=1),
          "## BLIND IDENTIFY + RECONSTRUCT", ident, "## Q&A FROM KEY", qs, ans, "## GRADE", g]
    (OUT / f"{p.stem}__V3.md").write_text("\n\n".join(md), encoding="utf-8")
    (OUT / f"{p.stem}__V3.json").write_text(json.dumps({"source": p.name, "head": head, "me_name": me_name(head.get("chi", {})),
        "slots": slots, "empty": empty, "grade": g}, indent=1, ensure_ascii=False), encoding="utf-8")
    m = re.findall(r"(MEANING|DETAIL) SCORE[^\n]*", g)
    return f"{p.stem}: {len(paras)} paras, empty={len(empty)}, key {kw*100//max(sw,1)}% | " + " | ".join(re.findall(r"(?:MEANING|DETAIL) SCORE[^\n]*", g))

if __name__ == "__main__":
    IN.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True)
    jobs = [p for p in IN.iterdir() if p.suffix.lower() in (".md", ".txt")]
    if not jobs: print(f"Put .md/.txt files in {IN}"); raise SystemExit
    with cf.ThreadPoolExecutor(max_workers=min(30, len(jobs))) as ex:
        for f in cf.as_completed([ex.submit(run, p) for p in jobs]):
            try: print("done", f.result(), flush=True)
            except Exception as e: print("ERR", type(e).__name__, str(e).replace(K, "<key>")[:300], flush=True)
