"""Arc 1 finite countermodels. Python 3, standard library. No external files."""
from itertools import product
from collections import Counter
B=(0,1)
S=list(product(B,repeat=2))
def require(p):
    if not p: raise ValueError("unexpected test result")
def influences(f,i):
    return any(f[x][1-i]!=f[y][1-i] for x in S for y in S if x[1-i]==y[1-i])
def departure(bound,act,excluded):
    if bound is False: return "outside"
    if bound is None or act is None or excluded is None: return "unknown"
    return "departure" if act in excluded else "permitted"
def iso(g):
    return set(g.values())=={-1,1} and len(g)==2 and all(
        g[a^b]==g[a]*g[b] for a,b in S)
# Negative cases first
created={"c"}
require("G" not in created and bool(created) and not any(x!=y for x in created for y in created))
f={s:(1-s[0],1-s[1]) for s in S}
require(len(set(f.values()))==4 and not any(influences(f,i) for i in B))
require(departure(True,0,{1})=="permitted") # departure not forced
require(departure(None,1,{1})=="unknown")
require(departure(False,1,{1})=="outside")
require(departure(True,None,{1})=="unknown")
require(departure(True,1,{1})=="departure")
require(not iso({0:-1,1:1})) # bijective but wrong identity
project=lambda s:s[0]
embed=lambda x:(x,0)
require(embed(project((1,1)))!=(1,1))
# Separate outcome flags deliberately unconstrained by doctrine.
rows=list(product(B,repeat=6)) # breach, issued, available, received, recognized, accepted
for i in range(5):
    require(any(row[i] and not row[i+1] for row in rows))
# A temporal order alone does not impose a purpose.
require(any(b and i and not purpose for b,i,purpose in product(B,repeat=3)))
print("Negative controls passed. Omitted implications are independent in the bare schema.")
counts=Counter()
for outputs in product(S,repeat=4):
    f=dict(zip(S,outputs))
    counts['total']+=1
    sep=not any(influences(f,i) for i in B)
    counts['uncoupled']+=int(sep)
    if len(set(outputs))==4:
        counts['reversible']+=1
        counts['reversible_uncoupled']+=int(sep)
require(tuple(counts[k] for k in ('total','uncoupled','reversible','reversible_uncoupled'))==(256,16,24,4))
print(dict(counts))
g={(a,b):(a,a^b) for a,b in S}
require(influences(g,0) and not influences(g,1))
require(all(project(embed(x))==x for x in B))
require(iso({0:1,1:-1}))
# Different admissibility contexts. At issue is an obligation to do 0.
physical={0,1}
normative={0}
require(1 in physical and 1 not in normative)
require(physical-normative=={1})
require(physical-physical==set()) # removing obligation erases breach classification
print("Positive controls passed: directed influence, section, XOR/sign isomorphism, breach.")

