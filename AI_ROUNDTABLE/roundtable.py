"""AI Roundtable — Claude, GPT and DeepSeek discuss a topic in a Mattermost channel.

One OpenRouter key pays for every model. Each turn is posted to the channel through an
incoming webhook under the speaker's name, and a hard dollar cap stops the run.

    python roundtable.py "How should the claim schema handle definitions?"
    python roundtable.py --file handoff.md --rounds 3
    python roundtable.py "topic" --agents deepseek,claude --budget 0.10 --dry   # print only, no posting

Needs: OPENROUTER_API_KEY env var; webhook_url in config.json (see config.example.json).
Stdlib only. Transcript and cost are saved to transcripts/.
"""
import argparse, datetime as dt, json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))

# Cheapest capable model from each family (USD per million tokens, in/out, Oct 2026).
AGENTS = {
    "deepseek": {"name": "DeepSeek", "model": "deepseek/deepseek-v4.1-flash",  # 0.04 / 0.50
                 "style": "You are the rigorous skeptic: find the weakest assumption and test it."},
    "claude":   {"name": "Claude",   "model": "anthropic/claude-haiku-5.5",    # 0.10 / 0.50
                 "style": "You are the designer: turn the discussion into concrete, buildable structure."},
    "gpt":      {"name": "GPT",      "model": "openai/gpt-6-luna",             # 0.10 / 0.50
                 "style": "You are the field reviewer: compare against how real science and journals do it."},
    # Premium seats: same names as the chat agents. Bring them in with --agents when a problem needs depth.
    "opus55":   {"name": "Opus 5.5", "model": "anthropic/claude-opus-5.5",     # 4 / 20
                 "style": "You are the architect: find the structure that makes the pieces fit."},
    "opus46":   {"name": "Opus 4.6", "model": "anthropic/claude-opus-4.6",     # 5 / 25
                 "style": "You are the second opinion: check the architect's reasoning independently."},
    "fable":    {"name": "Fable 5.1", "model": "anthropic/claude-fable-5.1",   # 10 / 50
                 "style": "You are the deepest reader: go for the insight the others missed."},
    "gpt61":    {"name": "GPT 6.1",  "model": "openai/gpt-6.1-sol",            # 2 / 10
                 "style": "You are the field reviewer: compare against how real science and journals do it."},
    "codex":    {"name": "Codex 5.3", "model": "openai/gpt-5.3-codex",         # 1.75 / 14
                 "style": "You are the engineer: say how it would actually be built and tested."},
    "kimi":     {"name": "Kimi Code", "model": "moonshotai/kimi-k2.7-code",    # 0.60 / 3.50
                 "style": "You are the second engineer: find the simpler implementation."},
}
PRESETS = {"cheap": "deepseek,claude,gpt", "premium": "opus55,gpt61,deepseek",
           "deep": "fable,opus55,opus46,gpt61", "code": "codex,kimi,opus55", "all": ",".join(AGENTS)}

RULES = ("You are in a roundtable with other AI models, moderated by David Lowe (Theophysics / Faith Through "
         "Physics). Reply in under 250 words unless the problem truly needs more. Respond to what the others actually said: agree, disagree or build, "
         "by name. Add something new each turn; never restate. Say plainly when you are unsure. No preamble.")


def work_covenant():
    path = os.path.join(HERE, "..", "API", "_system", "config", "THEOPHYSICS_WORK_COVENANT.md")
    if not os.path.exists(path):
        return ""
    with open(path, encoding="utf-8-sig") as handle:
        return handle.read().strip()


def load_config():
    p = os.path.join(HERE, "config.json")
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def call_model(model, messages, key, max_tokens):
    body = json.dumps({"model": model, "messages": messages, "max_tokens": max_tokens,
                       "temperature": 0.6, "usage": {"include": True}}).encode()
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", body,
                                 {"Content-Type": "application/json", "Authorization": f"Bearer {key}",
                                  "X-Title": "AI Roundtable"})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
    text = (d["choices"][0]["message"].get("content") or "").strip()
    return text, float(d.get("usage", {}).get("cost") or 0)


def post(webhook, who, text):
    # Speaker goes in the text: username override is off on the server (it's a phishing-risk setting).
    model = next((a["model"].split("/")[-1] for a in AGENTS.values() if a["name"] == who), "")
    label = f"**{who}**" + (f" · `{model}`" if model else "")
    body = json.dumps({"text": f"{label}\n{text}"}).encode()
    req = urllib.request.Request(webhook, body, {"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=30).read()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("topic", nargs="?", default="")
    ap.add_argument("--file", help="read the opening brief from a file (combined with topic if both given)")
    ap.add_argument("--agents", default="cheap", help="preset (cheap, premium, deep, code, all) or a list like opus55,deepseek")
    ap.add_argument("--rounds", type=int, default=2, help="each agent speaks this many times")
    ap.add_argument("--budget", type=float, default=1.00, help="stop before spending more than this many USD")
    ap.add_argument("--max-tokens", type=int, default=800)
    ap.add_argument("--dry", action="store_true", help="print to the console instead of posting")
    a = ap.parse_args()

    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        sys.exit("Set the OPENROUTER_API_KEY environment variable first.")
    webhook = load_config().get("webhook_url")
    if not webhook and not a.dry:
        sys.exit("Put webhook_url in config.json (or use --dry).")

    brief = a.topic
    if a.file:
        with open(a.file, encoding="utf-8") as f:
            brief = (brief + "\n\n" + f.read()).strip()
    if not brief:
        sys.exit("Give a topic or --file.")

    speakers = [s.strip() for s in PRESETS.get(a.agents, a.agents).split(",") if s.strip() in AGENTS]
    say = (lambda who, t: print(f"\n=== {who}\n{t}")) if a.dry else (lambda who, t: post(webhook, who, t))

    transcript = [("David", brief)]
    say("Roundtable", f"**Topic:** {brief[:3000]}\n\n_{', '.join(AGENTS[s]['name'] for s in speakers)} · "
                      f"{a.rounds} rounds · cap ${a.budget:.2f}_")
    spent = 0.0
    stopped = ""
    for rnd in range(a.rounds):
        for s in speakers:
            if spent >= a.budget * 0.9:
                stopped = f"Stopped early: ${spent:.4f} spent, cap ${a.budget:.2f}."
                break
            ag = AGENTS[s]
            convo = "\n\n".join(f"[{w}]: {t}" for w, t in transcript)
            msgs = [{"role": "system", "content": f"{work_covenant()}\n\n{RULES}\nYou are {ag['name']}. {ag['style']}"},
                    {"role": "user", "content": f"{convo}\n\nYour turn, {ag['name']} (round {rnd + 1} of {a.rounds})."}]
            try:
                text, cost = call_model(ag["model"], msgs, key, a.max_tokens)
            except Exception as e:
                text, cost = f"(call failed: {e})", 0.0
            spent += cost
            transcript.append((ag["name"], text))
            say(ag["name"], text)
        if stopped:
            break

    # One cheap closing summary so the thread ends with something usable.
    if not stopped and spent < a.budget * 0.9:
        convo = "\n\n".join(f"[{w}]: {t}" for w, t in transcript)
        text, cost = call_model(AGENTS["deepseek"]["model"], [{"role": "system", "content": work_covenant()}, {"role": "user", "content":
            "Summarize this roundtable for David in at most 8 bullets: points of agreement, open disagreements, "
            f"and the concrete next steps proposed.\n\n{convo}"}], key, 500)
        spent += cost
        transcript.append(("Summary", text))
        say("Summary", text)
    say("Roundtable", f"_{stopped or 'Done.'} Total cost: ${spent:.4f}_")

    os.makedirs(os.path.join(HERE, "transcripts"), exist_ok=True)
    out = os.path.join(HERE, "transcripts", dt.datetime.now().strftime("%Y%m%d-%H%M%S") + ".md")
    with open(out, "w", encoding="utf-8") as f:
        f.write(f"# Roundtable {dt.datetime.now():%Y-%m-%d %H:%M}\n\nCost: ${spent:.4f}\n\n")
        f.write("\n\n".join(f"## {w}\n\n{t}" for w, t in transcript))
    print(f"\nCost ${spent:.4f} · transcript {out}")


if __name__ == "__main__":
    main()
