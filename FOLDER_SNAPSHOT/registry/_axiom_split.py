"""Split the axiom notes folder into its three real sets. Moves only, inside the same folder. Writes a receipt and an undo."""
import json, pathlib, csv, datetime, sys
d = pathlib.Path(r'C:\Users\David\Documents\faiththruphysics.com\._FaiththruPhysics\00_THE_AXIOMS\SEQUENTIAL_001-190_CANONICAL_NOTES')
man = json.load(open(r'D:\GitHub\pipeline-workflows\FOLDER_SNAPSHOT\registry\out\axiom_folder_manifest.json'))
DEST = {'ORIGINAL (full axiom notes)': '01_ORIGINAL_FULL_NOTES', 'COMPANION (Sep 3 atom pages, 1-191)': '02_ATOM_COMPANIONS_SEP03',
        'Q-series': '03_QUESTIONS_AND_FRONT_MATTER', 'OTHER': '03_QUESTIONS_AND_FRONT_MATTER'}
plan = [(m['name'], DEST[m['kind']]) for m in man if m['kind'] in DEST]
names = [n for n, _ in plan]
assert len(names) == len(set(n.lower() for n in names)), 'two files would share a name'
missing = [n for n in names if not (d / n).is_file()]
if missing: sys.exit(f'stopped, nothing moved: {len(missing)} files not where the manifest says, e.g. {missing[:3]}')
for sub in set(DEST.values()): (d / sub).mkdir(exist_ok=True)
stamp = datetime.datetime.now().strftime('%Y-%m-%d_%H%M')
rec = d / f'_SPLIT_RECEIPT_{stamp}.csv'; moved = []
try:
    for n, sub in plan:
        (d / n).rename(d / sub / n); moved.append((n, sub))
finally:
    with open(rec, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['file', 'moved_from', 'moved_to']); [w.writerow([n, '.', sub]) for n, sub in moved]
    with open(d / f'_UNDO_SPLIT_{stamp}.bat', 'w', encoding='utf-8') as f:
        f.write('@echo off\r\nrem Puts every file back where it was before the split.\r\ncd /d "%~dp0"\r\n')
        for n, sub in moved: f.write(f'move /y "{sub}\\{n}" "." >nul\r\n')
        f.write('echo Done. Files are back in the top folder.\r\npause\r\n')
import collections
print('moved', len(moved), 'of', len(plan), dict(collections.Counter(s for _, s in moved)))
print('left at top:', sorted(p.name for p in d.iterdir() if p.is_file()))
