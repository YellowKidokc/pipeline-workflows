import re, pathlib, collections as C, json, os, time
d = pathlib.Path(r'C:\Users\David\Documents\faiththruphysics.com\._FaiththruPhysics\00_THE_AXIOMS\SEQUENTIAL_001-190_CANONICAL_NOTES')
def fm_body(p):
    t = p.read_text(encoding='utf-8', errors='replace'); m = re.match(r'^---\s*\n(.*?)\n---', t, re.S)
    return (dict(re.findall(r'^([\w]+):\s*"?(.*?)"?\s*$', m.group(1), re.M)) if m else {}), (t[m.end():] if m else t)
def eqs(body):
    out = set()
    for e in re.findall(r'\$\$(.+?)\$\$', body, re.S):
        e = re.sub(r'\\(left|right|,|;|!|quad|qquad|text|mathrm|mathbf|displaystyle)', '', e); e = re.sub(r'[\s{}]+', '', e)
        if len(e) > 3: out.add(e)
    return out
O, K = {}, {}
for p in d.glob('*.md'):
    fm, body = fm_body(p)
    if 'production_position' in fm: K[fm.get('canonical_id', '').strip()] = (p.name, eqs(body), fm)
    elif 'axiom_id' in fm or 'chain_position' in fm: O.setdefault(fm.get('axiom_id', '').strip(), (p.name, eqs(body), fm))
both = sorted(set(O) & set(K)); same = part = diff = noeq = 0; ex = []
for i in both:
    a, b = O[i][1], K[i][1]
    if not a and not b: noeq += 1; continue
    j = len(a & b) / len(a | b)
    if j >= 0.999: same += 1
    elif j > 0: part += 1; ex.append((round(j, 2), i, len(a), len(b), len(a & b)))
    else: diff += 1; ex.append((0.0, i, len(a), len(b), 0))
print('matched ids', len(both), '| equations identical', same, '| overlapping', part, '| no equation in common', diff, '| neither has equations', noeq)
ex.sort(); print('least alike (overlap, id, n_original, n_companion, shared):', ex[:12])
tot_o = sum(len(O[i][1]) for i in both); tot_k = sum(len(K[i][1]) for i in both); tot_s = sum(len(O[i][1] & K[i][1]) for i in both)
print('distinct equations: originals', tot_o, 'companions', tot_k, 'shared', tot_s, '| only in originals', tot_o - tot_s, '| only in companions', tot_k - tot_s)
print('uuid fields: originals with uuid', sum(1 for i in O if O[i][2].get('uuid')), 'of', len(O), '| companions with uuid', sum(1 for i in K if K[i][2].get('uuid')), 'of', len(K))
u_same = sum(1 for i in both if O[i][2].get('uuid') and O[i][2].get('uuid') == K[i][2].get('uuid')); print('same uuid on both pages of a pair:', u_same, 'of', len(both))
print('example:', {k: K['T3.1'][2].get(k) for k in ('canonical_id', 'legacy_id', 'production_position', 'uuid', 'math_ledger_test_route')}, '| original:', {k: O['T3.1'][2].get(k) for k in ('axiom_id', 'chain_position', 'tier', 'uuid', 'status')})
# the four-digit generated records and the sealed chain the companions point at
root = pathlib.Path(r'C:\Users\David\Documents\faiththruphysics.com'); t0 = time.time(); four = C.Counter(); sealed = []; n = 0
for cur, dirs, files in os.walk(root):
    dirs[:] = [x for x in dirs if x not in ('.git', 'node_modules', '.obsidian', '__pycache__', 'MIM_YOUTUBE_TRANSCRIPTS', 'RESEARCH_DOSSIER')]
    for f in files:
        n += 1
        if re.match(r'^\d{4}_[A-Z]+\d*[._]', f): four[cur] += 1
        if 'AXIOM_CHAIN_MASTER' in f.upper(): sealed.append(os.path.join(cur, f))
    if time.time() - t0 > 150: print('walk stopped at time limit'); break
print('files walked', n, 'in', round(time.time() - t0), 's')
print('folders holding four-digit records:'); [print('  ', c, v) for c, v in four.most_common(8)]
print('sealed chain files:'); [print('  ', s) for s in sealed[:8]]
