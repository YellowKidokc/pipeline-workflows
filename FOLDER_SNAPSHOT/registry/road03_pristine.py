# Makes ROAD_03 pristine. Dry run by default; pass --go to move. Nothing is deleted. Writes a receipt and an undo script.
import hashlib, pathlib, collections, csv, sys, shutil, re, datetime
GO = '--go' in sys.argv
V = pathlib.Path(r'C:\Users\David\Documents\faiththruphysics.com\._FaiththruPhysics')
R = V / 'ROAD_03_GRACE_AND_TERMINUS_SUI'
DUP, ELSE = R / '99_DUPLICATES_SET_ASIDE', R / '90_BELONGS_ELSEWHERE'
plan = []                                   # (src, dst, reason), applied in order
where = {}                                  # current planned location of each original file
files = [p for p in R.rglob('*') if p.is_file()]
for p in files: where[p] = p
def mv(src, dst, why):
    if where[src] == dst: return
    where[src] = dst; plan.append((src, dst, why))
def rel(p): return str(p.relative_to(R))
def pkg(p):
    s = rel(p)
    return '11' if 'FALL_DAMAGED' in s else '14' if 'GRACE_EXTERNAL' in s else ''
# 1. exact duplicates: keep one per group (per package for the canon packages), set the rest aside
h = collections.defaultdict(list)
for p in files: h[(hashlib.sha256(p.read_bytes()).hexdigest(), pkg(p))].append(p)
def rank(p):
    side = (p.parent / 'PREVIEW_SIDECAR.json').exists()
    return (0 if side else 1, len(p.parts), str(p).lower())
for (digest, k), ps in h.items():
    if len(ps) < 2: continue
    ps.sort(key=rank)
    for extra in ps[1:]: mv(extra, DUP / extra.relative_to(R), f'exact copy of {rel(ps[0])}')
live = lambda: [p for p in files if DUP not in where[p].parents]
# 2. the canon packages: bring the remaining unique files beside the kept copy
for num, name in (('14', 'CANON_14_GRACE_EXTERNAL_REPAIR'), ('11', 'CANON_11_FALL_DAMAGED_RECEIVER')):
    base = [d for d in (R / '03_THE_STORIES').iterdir() if d.is_dir() and d.name.startswith(num + '_')][0]
    inner = base / base.name
    for p in live():
        if inner in p.parents: mv(p, R / '01_ACADEMIC_ARM' / name / p.relative_to(inner), 'joins its canon package')
# 3. flatten folders that only wrap a folder of the same name
for p in live():
    for d in list(p.parents):
        if d.parent.name == d.name and R in d.parents and where[p] == p:
            mv(p, d.parent / p.relative_to(d), 'flattened a doubled folder'); break
# 4. sort the loose files in the academic arm
A = R / '01_ACADEMIC_ARM'
for p in live():
    if p.parent == A:
        formal = p.suffix == '.lean' or 'FORMAL_EXPLANATION' in p.name
        mv(p, A / ('FORMAL' if formal else 'PAPERS') / p.name, 'formal file' if formal else 'paper')
# 5. raw clipboard dumps go to the backside
for p in live():
    if p.name.startswith('Clipboard Text'): mv(p, R / '04_BACKSIDE' / 'RAW_CLIPS' / p.name, 'raw clip, not a story')
# 6. material that is not this Road's subject is held for a ruling
HOLD = [('01_ACADEMIC_ARM/CANON_11_FALL_DAMAGED_RECEIVER', 'the Fall, not grace'), ('01_ACADEMIC_ARM/ATTRACT_Heaven-and-Hell-as-Attractor-States', 'heaven and hell, not grace'),
        ('02_THE_LONG_PIECE/11_ONES.11.FALL_FALL_DAMAGED_RECEIVER', 'the Fall, not grace'), ('02_THE_LONG_PIECE/AX_GI_11_FL_01_THE_FALL_AND_DAMAGED_RECEIVER.md', 'the Fall, not grace'),
        ('02_THE_LONG_PIECE/ME-06_Law_02_Motion_Sin_Nature.md', 'Law 2, sin nature'), ('03_THE_STORIES/BLUE_20_GARDEN_OF_EDEN_COMMAND_FALL', 'Eden and the Fall'),
        ('04_BACKSIDE/TRIAL_01_FRACTURE', 'fracture trial, belongs with the Fall claim'), ('04_BACKSIDE/BOUNDARY_MATCHING', 'boundary-matching protocol, a method not a grace result'),
        ('04_BACKSIDE/API_PROMPT_BOUNDARY', 'boundary-matching protocol'), ('04_BACKSIDE/FIRST_BOUNDARY', 'boundary-matching protocol')]
for p in live():
    cur = where[p].relative_to(R).as_posix()
    for prefix, why in HOLD:
        if cur == prefix or cur.startswith(prefix + '/') or cur.startswith(prefix):
            mv(p, ELSE / where[p].relative_to(R), why); break
# report
c = collections.Counter(w.split(' of ')[0] if w.startswith('exact copy') else w for _, _, w in plan)
print('files in road:', len(files), '| moves planned:', len(plan)); [print(f'   {n:4d}  {w}') for w, n in c.most_common()]
final = collections.Counter(where[p].relative_to(R).parts[0] if len(where[p].relative_to(R).parts) > 1 else '(top)' for p in files)
print('where files end up:'); [print(f'   {n:4d}  {k}') for k, n in sorted(final.items())]
clash = [d for d, n in collections.Counter(str(where[p]).lower() for p in files).items() if n > 1]
print('name clashes at destination:', len(clash)); [print('   ', x) for x in clash[:8]]
if clash: sys.exit('stopping: clashes must be resolved first')
if not GO: sys.exit('DRY RUN. Nothing moved.')
out = pathlib.Path(r'D:\GitHub\pipeline-workflows\FOLDER_SNAPSHOT\registry\out'); out.mkdir(exist_ok=True)
stamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
# collapse chained moves into one move per file
final_moves = [(p, where[p], '; '.join(w for s, d, w in plan if s == p)) for p in files if where[p] != p]
with open(out / f'ROAD_03_pristine_receipt_{stamp}.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['from', 'to', 'reason']); [w.writerow([str(s), str(d), why]) for s, d, why in final_moves]
with open(out / f'ROAD_03_pristine_UNDO_{stamp}.bat', 'w', encoding='utf-8') as f:
    f.write('@echo off\r\nchcp 65001 >nul\r\n')
    for s, d, _ in final_moves: f.write(f'if not exist "{s.parent}" mkdir "{s.parent}"\r\nmove "{d}" "{s}" >nul\r\n')
for s, d, _ in final_moves:
    d.parent.mkdir(parents=True, exist_ok=True); shutil.move(str(s), str(d))
removed = 0
for d in sorted([x for x in R.rglob('*') if x.is_dir()], key=lambda x: -len(x.parts)):
    if not any(d.iterdir()): d.rmdir(); removed += 1
(R / '00_INBOX').mkdir(exist_ok=True)
print('moved', len(final_moves), 'files | empty folders removed', removed, '| receipt and undo in', out)
