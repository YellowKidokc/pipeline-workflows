"""For each section of the 92 Questions, find the self-defeating claims skeptics rely on and the question that exposes them.
One DeepSeek call per section (a single call would hit the output limit), stitched into one Markdown file.
Usage: python self_defeating_questions.py <92_questions.md> [out.md]"""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
from first_principles_qa import main as call

PROMPT = """You are helping a Christian apologist build conversations from first principles to God.
You are given ONE section of a list of questions skeptics ask (each has an ID like `Q-EVIL-LOGICAL`).

For EACH question, find the SELF-DEFEATING claims a skeptic typically relies on when asking it: statements
that refute themselves, borrow what they deny, or saw off the branch they sit on (e.g. "There is no absolute
truth" - is that absolutely true?; "Only science gives knowledge" - which experiment showed that?; "Morality
is just opinion" - then is your outrage at God's evil just opinion?).
Only include genuine self-refutation or borrowed-capital contradictions. If a question has none, say so honestly.

For each self-defeating claim give the QUESTION TO ASK - a short, plain, non-hostile question that lets the
person see the contradiction themselves - and then where that admission leads, step by step, toward God.

Output Markdown only, in this format:

### `<ID>` <question text>
**Self-defeating claim:** "<what the skeptic says>"
**Why it defeats itself:** <one or two sentences>
**Question to ask:** "<the question>"
**Where it leads:** <2-4 short steps from their admission toward God>
**If they dodge:** <the likely dodge and a one-line reply>

(repeat the block per claim; usually 1-2 per question)"""

src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(src), "03_SELF_DEFEATING_QUESTIONS.md")
text = open(src, encoding="utf-8").read()
sections = [s for s in re.split(r"(?m)^(?=## )", text) if s.startswith("## ") and "`Q-" in s]
tmp = out + ".parts"
os.makedirs(tmp, exist_ok=True)


def run(i_s):
    i, s = i_s
    inp = os.path.join(tmp, f"{i:02d}_in.md")
    open(inp, "w", encoding="utf-8").write(s)
    part = os.path.join(tmp, f"{i:02d}_out.md")
    if not os.path.exists(part):
        call(part, [inp], PROMPT)
    return s.splitlines()[0], open(part, encoding="utf-8").read()


with ThreadPoolExecutor(8) as ex:
    results = list(ex.map(run, enumerate(sections)))

doc = ["# Self-Defeating Claims — the Question to Ask, Toward God",
       f"*Generated from {os.path.basename(src)} by DeepSeek, one call per section.*", ""]
for head, body in results:
    doc += [head, "", body.strip(), ""]
open(out, "w", encoding="utf-8").write("\n".join(doc))
print(f"{len(sections)} sections -> {out}")
