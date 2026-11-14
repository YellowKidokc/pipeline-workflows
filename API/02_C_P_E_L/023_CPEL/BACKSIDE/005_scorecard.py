"""
005_SCORECARD — CPEL tally. No model call; reads a finished '<note> · CPEL.md'
and adds up Claims / Proofs / Evidence / Lean, claim by claim.
Usage: python 005_scorecard.py "<note> · CPEL.md" [more files...]
Writes '<note> · CPEL.score.md' beside each input.
Honesty rule: Lean from this station is PROPOSED only. "Compiled" stays 0
until a 05_LEAN receipt exists; this script never upgrades it.
Written 2026-11-08 (Claude). Tested on a mock CPEL page only; not yet on a live run.
"""
import re, sys, pathlib

def section(text, letter):
    m = re.search(rf"^## {letter} — .*?(?=^## [CPEL] — |\Z)", text, re.S | re.M)
    return m.group(0) if m else ""

def rows(block, first_col_pat):
    out = []
    for line in block.splitlines():
        if line.startswith("|") and re.match(rf"\|\s*{first_col_pat}\s*\|", line):
            out.append([c.strip() for c in line.strip().strip("|").split("|")])
    return out

def score(text):
    C = rows(section(text, "C"), r"C\d+")
    P = {r[0]: r[3].upper() for r in rows(section(text, "P"), r"C\d+")}
    E_rows = rows(section(text, "E"), r"C\d+")
    E = {r[0]: r[3] for r in E_rows if len(r) >= 4}          # contract: Claim|Needed|Present|Gap
    L = {r[0]: r[1].upper() for r in rows(section(text, "L"), r"C\d+")}
    table, t = [], dict(claims=0, lb=0, proof_full=0, proof_part=0, asserted=0,
                        ev_ok=0, ev_gap=0, ev_exempt=0, lean_yes=0, lean_part=0, proof_exempt=0)
    for r in C:
        cid, lb = r[0], (r[7].lower().startswith("y") if len(r) > 7 else False)
        defense = r[5].upper() if len(r) > 5 else ""
        pv = P.get(cid, "NONE")
        gap = E.get(cid, "?").lower()
        exempt = any(k in defense for k in ("ROOT", "AXIOM", "RHETORIC")) or "none needed" in gap
        ev = "exempt" if exempt else ("ok" if gap in ("none", "—", "-") else "GAP")
        lv = L.get(cid, "—")
        t["claims"] += 1; t["lb"] += lb
        p_ex = any(k in defense for k in ("ROOT", "AXIOM", "RHETORIC"))
        if p_ex: t["proof_exempt"] += 1; pv = "exempt"
        t["proof_full"] += "COMPLETE" in pv; t["proof_part"] += "PARTIAL" in pv
        t["asserted"] += (not p_ex) and (("ASSERTED" in pv) or pv == "NONE")
        t["ev_ok"] += ev == "ok"; t["ev_gap"] += ev == "GAP"; t["ev_exempt"] += ev == "exempt"
        t["lean_yes"] += lv.startswith("YES"); t["lean_part"] += lv.startswith("PARTIAL")
        table.append((cid, "★" if lb else "", defense or "?", pv, ev, lv))
    return table, t

def render(name, table, t):
    pct = lambda a, b: f"{100*a//b}%" if b else "—"
    need = t["claims"] - t["ev_exempt"]; pneed = t["claims"] - t["proof_exempt"]
    tag = f"C{t['claims']} · P{t['proof_full']}/{pneed} · E{t['ev_ok']}/{need} · L0/{t['lean_yes'] + t['lean_part']}"
    md = [f"# CPEL SCORECARD — {name}", "",
          "Property line for the note's YAML (computed; do not hand-edit):", "",
          f"```yaml\ncpel: \"{tag}\"\n```", "",
          "Status: tally of AI_PROPOSED sections. Nothing here is ruled.", "",
          "| | Count | Share |", "|---|---|---|",
          f"| **C** Claims | {t['claims']} ({t['lb']} load-bearing) | |",
          f"| **P** Needing proof | {pneed} ({t['proof_exempt']} exempt: root/axiom/rhetoric) | |",
          f"| **P** Proof complete | {t['proof_full']} | {pct(t['proof_full'], pneed)} |",
          f"| **P** Proof partial | {t['proof_part']} | {pct(t['proof_part'], pneed)} |",
          f"| **P** Asserted / none | {t['asserted']} | {pct(t['asserted'], pneed)} |",
          f"| **E** Evidence met | {t['ev_ok']} of {need} needing it | {pct(t['ev_ok'], need)} |",
          f"| **E** Evidence gap | {t['ev_gap']} | {pct(t['ev_gap'], need)} |",
          f"| **L** Formalizable (proposed) | {t['lean_yes']} + {t['lean_part']} partial | {pct(t['lean_yes'], t['claims'])} |",
          f"| **L** Compiled (receipt) | 0 — needs 05_LEAN | |", "",
          "| Claim | LB | Defense | Proof | Evidence | Lean |", "|---|---|---|---|---|---|"]
    md += [f"| {c} | {lb} | {d} | {p} | {e} | {l} |" for c, lb, d, p, e, l in table]
    weak = [c for c, lb, d, p, e, l in table if lb and ("ASSERTED" in p or p == "NONE" or e == "GAP")]
    md += ["", f"**Weakest load-bearing claims:** {', '.join(weak) or 'none'}"]
    return "\n".join(md) + "\n"

if __name__ == "__main__":
    for f in sys.argv[1:]:
        p = pathlib.Path(f); table, t = score(p.read_text(encoding="utf-8"))
        out = p.with_name(p.name.replace("CPEL.md", "CPEL.score.md"))
        out.write_text(render(p.stem, table, t), encoding="utf-8"); print("wrote", out)
