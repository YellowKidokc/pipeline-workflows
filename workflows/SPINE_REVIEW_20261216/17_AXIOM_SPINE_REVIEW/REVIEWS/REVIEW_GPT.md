# Axiom spine review — GPT
16 December 2026 · Independent draft · David rules on admission

## 1. Verdict

Choose a hybrid. Use A to describe events, B to trace the warrant for each rule, and make the **specific claim each rule forbids** the link between them. Keep physics as a separately scoped model. A universal action remains a research candidate. Neither existing implementation earns sole authority.

For example, A4.3 says that an unsaved person cannot cross without reception. Give that proposition a stable ID in the graph, link it to its stated theological premises, specify its inputs in ORBITS, and attach a failing example plus a checker or Lean theorem about that exact proposition. Changing the equation reopens the receipt. The story, the code and the proof must answer the same question.

This has a direct consequence for the proposed order. “God IS → creation → person” can remain the reading order. The arrows need labels. A0.6 is a ruling on perseverance. Listing A0.1 as its dependency does not derive it. A fixed moral standard (A3.3) also does not entail repeatability of physical experiments. Keep those distinct. See `_AXIOM_FLOW_20261215/AXIOM_FLOW_FINAL.md` L0, A3.3 and Case A reason 5. Below, “flow” refers to that directory.

## 2. Strongest part of each rejected standalone case

**A gives us falsifiable exclusions inside the model.** C5 forbids S → U. The script rejects that mutation. This is valuable even before we have a theory of continuous change. Preserve the distinction between an inadmissible state change and a possible act that violates a moral obligation. A lie can occur and be judged wrong. A purported release by a stranger can be recorded while leaving the obligation intact. See `15_ORBITS_Agent_Rules.md` §§2,6 and `14_ORBITS_MASTER_2026-12-16.md` I.B and III.B.

**B preserves mathematical content that a permission table cannot recover.** I counted the 197 numbered node files under the evidence index’s read-only node path by front matter kind. There are 114 bridges, 43 definitions, 35 empirical, 4 strictDerivation and 1 root. D3.2 (0020, line 62) gives a potential. T4.2 (0035, line 35) proposes a compression bridge. T19.1 (0126, lines 142–148) asks for a derivation per law. Keep each obligation visible. I did not rerun CanonicalGraph.lean. An acyclic graph could still contain a false bridge.

Here is what B actually buys. For real x and positive λ,v, V=λ(x²−v²)² gives V′=4λx(x²−v²) and V″=4λ(3x²−v²). The minima ±v have equal curvature 8λv². Under the explicitly added dynamics dx/dt=−V′, dV/dt=−(V′)² on **both** sides. Under the alternative L=mẋ²/2−V, m>0, the equation mẍ=−V′ instead conserves mẋ²/2+V by differentiation. The same potential permits different dynamics. Reflection exchanges the wells while preserving V. Neither the positive label “constructive” nor irreversible salvation follows from V. A tilt can distinguish wells, but its sign, interpretation and crossing rule require further premises. This limits Case B reason 4 without ruling out a richer action.

## 3. What both miss — separate what was read, what was attempted and what changed

I isolated the constants, norm_agent and check from flow/axiom_flow.py without invoking model calls. I used flow/R6_trace.json and the 78 distinct numbered declarations in AXIOM_FLOW_FINAL.md. The stored CHECK.md header says 80. I reproduced 37 raw issues on 40 steps. Replacing only the 35 exact agent strings “person (self)” with “person” left two issues.

| Parking lot event | Before → after | What check reported |
|---|---|---|
| Aaron, AI COMPARE | mind_gap 0.30 → 0.30 | AI may not change mind_gap |
| Russ, AI COMPARE | mind_gap 0.50 → 0.50 | AI may not change mind_gap |

See R6_trace.json → beats → parking lot, flow/axiom_flow.py → check, the tc in MAY branch, and Agent Rules §§1–2. The checker interprets the target as a write. The notes describe a study comparison. Both values stay fixed. **Neither diagnostic identifies recognition or perceived gap.** Those remain meaningful hypotheses from the digest and A3.5–A3.7. The two flags do not justify expanding 14 coordinates to 16. Nor do they establish that the study actually had access to a private mind gap.

Record observable inputs, attempted writes, committed writes and emitted results separately. A comparison should cite the study observations it used and emit a score. Leave the inner state unknown unless independently warranted. Check authorization even for an attempted write that leaves the same value. Merely skipping checks when before equals after would let an unauthorized write through.

**A second failure runs the opposite way.** With the same checker, a single adversary SETTLE with target_coordinate='none' and authority='personal' produced no issue despite §4. A Son READOUT targeting 'ordinary receiver' with target_coordinate='none' also produced no issue despite C2. The script checks some constraints. The “38 passed every rule” wording in DIGEST_for_David.md exceeds that coverage.

**Kimi adds useful distinctions but cannot replace A unchanged.** Compare master II–III.B with flow A1.17, A2.12, A2.17 and `ORBITS_Operational_Manual_v1.md` OUTPUT row. The trace has five OUTPUT steps. The master has eleven first-order operations plus meta-level COMPOSE. Preserve OUTPUT until a translation reproduces the external product and its effects. COMPOSE belongs to the grammar. DIVINE also needs a specific agent and nature where C2 applies. Type H as a history field of state or a separately declared ledger, since the letter matrix targets H outside the six letters. Treat UNKNOWN as contested. The master’s G3 separation of standing, disposition and history is worth retaining.

## 4. One deciding test — can the candidate recover the crossing rule?

Freeze the meaning of a complete event, with current tag u, authorized offer o, actual reception r and proposed next tag v. Encode U as 0 and S as 1. For complete inputs the reference from A4.3–4 is v = u OR (o AND r). Test the eight inconsistent rows first, then the eight consistent ones. This is a test of fidelity to a declared rule, not evidence for the theology.

I ran all 16 rows against the current check function. It accepted four scalar contradictions, in (u,o,r,v) order.

| Tuple | Failure |
|---|---|
| 0001 | Crossing with neither condition |
| 0011 | Crossing without offer |
| 0101 | Crossing without reception |
| 0110 | Both conditions present yet U retained |

The four reset attempts were caught. The fixture deliberately uses a person acting alone through TRANSFORM. It probes necessary exclusions only. Even a scalar match cannot certify the required joint authority. The checker ignores the offer and reception fields. That is a missing enforcement step, not a counterexample to the Boolean equation.

For the head-to-head run, give each candidate the same complete event inputs with a valid joint witness where required. Freeze its premises before exposing the expected labels. A must execute its rules. B must supply a state projection and evolution from which it computes its own labels. Record any added premise, including a copied latch. A copied latch counts as implementation only. Require 16/16, then remove the authority witness on a crossing and require rejection for known absence or unknown for missing information. Reject silent acceptance. If one passes, use it for this transition. If both pass, prefer the one needing fewer independent assumptions for the same outputs. If neither passes, keep the explicit rule provisional. Do not generalize this result to all ten laws.

### Reproduction of the current checker probe

Run from the flow directory in Python. This selects the checker definitions only. It never runs the pipeline or writes to the source files.

```python
from pathlib import Path as P
import json,re
def rd(p): return P(p).read_text(encoding='utf-8-sig')
f=P('.')
import ast
s=rd(f/'axiom_flow.py')
tree=ast.parse(s)
tree.body=[x for x in tree.body if (isinstance(x,ast.FunctionDef) and x.name in ('norm_agent','check')) or (isinstance(x,ast.Assign) and getattr(x.targets[0],'id','') in 'OPS AGENTS COORDS GOD MAY NUM ENUM'.split())]
exec(compile(tree,'probe','exec'))
t=json.loads(rd(f/'R6_trace.json'))
ids=set(re.findall(r'(?m)^- \*\*(A\d+\.\d+)\*\*',rd(f/'AXIOM_FLOW_FINAL.md')))
print(len(ids),check(t,ids)[0],len(check(t,ids)[1]))
for b in t['beats']:
 for a in b['steps']:
  if a['agent']=='person (self)':a['agent']='person'
print(check(t,ids))
from itertools import product
from copy import deepcopy
bad=[]
for u,o,r,v in product([0,1],repeat=4):
 start=deepcopy(t['initial_state']);start['Aaron']['tag']='US'[u]
 end=deepcopy(start);end['Aaron']['tag']='US'[v]
 st=dict(father='Aaron',agent='person',operation='TRANSFORM',target_coordinate='tag',before='US'[u],after='US'[v],offer=bool(o),reception=bool(r),authority='none',axioms_used=['A4.3'])
 ok=not check(dict(initial_state=start,final_state=end,beats=[dict(steps=[st])]),ids)[1]
 if ok and v!=(u or (o and r)): bad.append((u,o,r,v))
print('accepted despite scalar violation',bad)
```

## 5. Open floor — test whether the proposed state is sufficient

Before adding a coordinate, construct two synthetic histories with the same current 14 coordinates and the same next input but different source recognition. Freeze what the next prediction is. If recognition can be read from retained history, implement that readout first. If two otherwise indistinguishable cases require different future predictions and the current representation cannot recover the distinction, add the smallest missing memory. If no prediction changes, retain recognition as an annotation pending evidence. A history-dependent rule is only useful if the relevant history is accessible to that agent.

This gives David’s “least constraints” directive a practical test. Remove one constraint at a time and name a previously excluded event that becomes possible. If none appears, record “no witness in this test set.” A finite test set cannot establish global redundancy. Count which conclusions break, not the percentage of orphan nodes. One missing premise can undo a central result.

I would keep physics grouping open. The ten hot pair scores in `_AXIOM_CLASSIFY_20261215/PHYSICS_CORE/v2/CHECK_stress_ARI.json` have reported mean 0.594. They describe grouping stability. They do not establish that a wandering row is universal. Treat the v3 rings as an organizing proposal. I do not know whether a common action can recover all ten laws or whether recognition needs independent storage. Neither question has to be settled to repair the checker.

