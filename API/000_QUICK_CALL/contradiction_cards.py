"""Turn the audited contradictions that came back Weak or only Partly answered into full argument cards.

  python contradiction_cards.py run      -> Arguments/Cards/BIBLE_CONTRADICTION/*.md (skips cards already written)

Then run `make_argument_cards.py related` and `collections` to link them in."""
import json, os, re
from concurrent.futures import ThreadPoolExecutor

import audit_contradictions as A
from make_argument_cards import OUT, SYSTEM, safe, text_chat

CAT = "BIBLE_CONTRADICTION"
DONE = os.path.join(A.OUT, "_cards_done.json")
EXTRA = ("\n\nTHIS CARD IS A BIBLE CONTRADICTION. Follow the posture below: frame before answer (Postulate 6), name the "
         "pattern, make them commit before the walk-through. In the Quick Reply give the frame first, then the answer. "
         "Add a section '## If They Bail' (what to say when they refuse to commit or jump to the next one). "
         "Category is BIBLE_CONTRADICTION. Never invent scholars, manuscripts or citations.\n\n" + A.POSTURE)


def main():
    cache = json.load(open(A.CACHE, encoding="utf-8"))
    rows = {str(r["#"]): r for r in A.load()}
    done = json.load(open(DONE, encoding="utf-8")) if os.path.exists(DONE) else {}
    todo = [(n, g) for n, g in cache["grades"].items()
            if (g.get("grade") != "Adequate" or g.get("verdict") != "Answered") and n not in done]
    print(len(todo), "cards to build")
    os.makedirs(os.path.join(OUT, CAT), exist_ok=True)

    def run(item):
        n, g = item
        r = rows[n]
        user = (f'Contradiction #{n}: {r["Question"]}\nReference: {r["Scripture Ref"]}\nPattern (HUD code): {r["HUD Code"]}\n\n'
                f"Audit notes (use them, improve them, correct them if wrong):\n{json.dumps(g, ensure_ascii=False, indent=1)}\n\n"
                "Write one card. Output the complete markdown file content only.")
        try:
            md = re.sub(r"^```\w*\n|\n```$", "", text_chat(SYSTEM + EXTRA, user, 6000).strip()).strip()
        except Exception as e:
            print("  failed", n, e)
            return n, None
        title = next((l[2:].strip() for l in md.splitlines() if l.startswith("# ")), r["Question"])
        fn = f"{CAT}/" + safe(f"{CAT} - {title}") + ".md"
        if os.path.exists(os.path.join(OUT, fn)):
            fn = fn[:-3] + f" (#{n}).md"
        open(os.path.join(OUT, fn), "w", encoding="utf-8").write(md + "\n")
        print("  +", fn)
        return n, fn

    with ThreadPoolExecutor(8) as ex:
        for n, fn in ex.map(run, todo):
            if fn:
                done[n] = fn
    json.dump(done, open(DONE, "w", encoding="utf-8"), indent=0)


if __name__ == "__main__":
    main()
