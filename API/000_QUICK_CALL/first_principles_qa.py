"""Extract every first-principles question that leads to God (with its answer) from a set of papers.
Usage: python first_principles_qa.py [--ladder] <out.md> <file1> <file2> ...
--ladder: ordered conversation questions in two tracks (6-year-old / college+)."""
import json, os, sys, urllib.request

if not os.environ.get("DEEPSEEK_API_KEY"):          # key lives at Windows user level
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            os.environ["DEEPSEEK_API_KEY"] = winreg.QueryValueEx(k, "DEEPSEEK_API_KEY")[0]
    except Exception: pass

PROMPT = """You are given a corpus of papers arguing for God / Christ from first principles.
Extract EVERY question that is a first-principles question pointing to God - the foundational
"why is there...", "where does X come from...", "what grounds...", "why does X work..." questions
(existence, order, laws, mathematics, logic, information, consciousness, morality, fine-tuning,
meaning, truth, the person of Christ). Include questions the papers ask explicitly AND questions
they answer implicitly. Merge duplicates across papers.

For each, give the answer AS THE CORPUS GIVES IT (not your own view), concise but complete,
and cite the source paper(s). Group by theme. Output Markdown only:

# First-Principles Questions to God
## <Theme>
### Q<n>. <question>
**Answer:** <answer from the corpus>
*Source:* <paper title(s)>

End with a short section "## Gaps" listing first-principles questions the corpus raises but does not answer."""

LADDER_PROMPT = """You are given a corpus of papers arguing for God / Christ from first principles.
Build the CONVERSATION LADDER: the sequence of plain questions you would actually ask a person,
in the order you must ask them, so each answer sets up the next, starting from what anyone already
believes (do you believe some things are good and some are bad?) and ending at God and then Christ.
This is not an academic debate. Each step is a question a real person can answer yes/no or in a sentence.

Write the ladder TWICE, as two separate tracks with the SAME step order:

# Track 1 - Kitchen Table (a 6-year-old could follow)
Short words, everyday examples (toys, lying, sharing, a broken window). No jargon at all.

# Track 2 - College and Above
Same steps, now with the real terms (ontology, grounding, regress, fine-tuning constants, etc.)
and the strongest form of the point.

For every step in both tracks use:
### Step <n>. <the question to ask>
**What they'll usually say:** <likely answer>
**Why it matters / what it sets up:** <one or two lines, using the corpus's reasoning>
**If they push back:** <the corpus's reply to the most common objection>

Group steps under short stage headings (e.g. "Good and bad are real", "Rules need a rule-giver",
"The world is built on purpose", "Minds and meaning", "Something went wrong", "Who fixes it").
Step 1 MUST be exactly: "Do you believe some things are good and some things are bad?"
Aim for 15-25 steps. Use only the corpus's arguments. End with "## Source map" mapping each step
number to the paper(s) it draws on."""

def main(out, files, prompt=PROMPT):
    corpus = "\n\n".join(f"===== PAPER: {os.path.splitext(os.path.basename(f))[0]} =====\n"
                         + open(f, encoding="utf-8", errors="replace").read() for f in files)
    url = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/") + "/chat/completions"
    body = {"model": "deepseek-chat", "temperature": 0.2, "max_tokens": 8192,
            "messages": [{"role": "system", "content": prompt}, {"role": "user", "content": corpus}]}
    req = urllib.request.Request(url, json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "Authorization": "Bearer " + os.environ["DEEPSEEK_API_KEY"]})
    with urllib.request.urlopen(req, timeout=600) as r:
        resp = json.loads(r.read())
    open(out, "w", encoding="utf-8").write(resp["choices"][0]["message"]["content"])
    print(f"-> {out}  usage {resp.get('usage')}  finish {resp['choices'][0].get('finish_reason')}")

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--kids-only"]
    if args[0] == "--ladder":                       # one call per track - a single call merges them
        base, files = os.path.splitext(args[1])[0], args[2:]
        if "--kids-only" not in sys.argv:
            main(base + " - College.md", files, LADDER_PROMPT + "\n\nWRITE ONLY TRACK 2 (College and Above).")
        steps = "\n".join(l for l in open(base + " - College.md", encoding="utf-8") if l.startswith(("## ", "### Step")))
        main(base + " - Kitchen Table.md", files, LADDER_PROMPT + "\n\nWRITE ONLY TRACK 1 (Kitchen Table). Keep EXACTLY this step"
             " order and numbering, but REWRITE EVERY HEADING AND QUESTION TOO (do not copy them) so a 6-year-old"
             " understands it. Banned words include regress, fine-tuned, constants, intelligible, consciousness,"
             " fundamental, moral, architecture, structure, symbols, ontological. Step 1 stays exactly as written."
             " College ladder to translate:\n" + steps)
    else: main(args[0], args[1:])
