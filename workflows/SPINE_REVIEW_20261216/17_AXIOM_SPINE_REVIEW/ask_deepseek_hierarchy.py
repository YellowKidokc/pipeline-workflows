"""ask_deepseek_hierarchy.py - send GPT's 'hierarchy of necessary conditions' note plus David's questions to DeepSeek.
Usage: python ask_deepseek_hierarchy.py <gpt_note.md> <out.md>   Reads DEEPSEEK_API_KEY from env. Portable.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "_AXIOM_CLASSIFY_20261215"))
from classify_nodes import call, OPEN_FLOOR  # noqa: E402

DAVID = """David's questions (voice-to-text, lightly cleaned):

1. If something is not mathematical, does it not deserve to be in there?
2. Each unit has these fields: preconditions, axiom, definition, mathematical expression, lemma, theorem, corollary,
   invariant, exclusion, postconditions. What happens if a unit doesn't meet all of those - is it thrown out? How many
   would it NOT have to meet and still be right?
3. His picture: "I wanted to take that axiom and open it up, and it would have the mathematical component, the
   definition, the lemma, all that. Then it should connect directly to the next one - a chain. Each node has branches
   sticking out, maybe five branches, and they should all correlate, correlate, correlate, until they go into a
   CIRCLE, and it's like OK, now you've got that whole piece. That's the physics piece - but it doesn't put the
   spirituality anywhere in there. But the spirituality is a full circle too. There's a deeper level here I want to
   get to, and I think if we get to it, it would be right."
   Help him say precisely what this picture is, mathematically and structurally. Is there an established
   mathematical name for 'branches that correlate until they close into a circle' and for two such circles
   (physical and spiritual) being related?
4. Should he keep the current axioms tonight, or is there a concrete first step toward the deeper level?

Answer each question directly and plainly. 'I don't know' is acceptable."""


def main():
    note = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    sysp = ("You are a careful mathematician-philosopher on David Lowe's research team (Theophysics, POF 2828), "
            "working alongside Claude, GPT, Kimi and others. Plain words.")
    user = (f"GPT wrote this to David about rebuilding the axiom system:\n\n{note}\n\n---\n\n{DAVID}\n\n"
            "First give your verdict on GPT's note: what is right, what is wrong, what is missing.\n\n" + OPEN_FLOOR)
    out = call(sysp, user, max_tokens=8000)
    pathlib.Path(sys.argv[2]).write_text("# DeepSeek on GPT's hierarchy note + David's questions\n\n" + out,
                                         encoding="utf-8")
    print("done", flush=True)


if __name__ == "__main__":
    main()
