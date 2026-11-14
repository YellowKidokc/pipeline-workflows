import pathlib, re, shutil, datetime
V = pathlib.Path(r'C:\Users\David\Documents\faiththruphysics.com\._FaiththruPhysics')
# 1. point the vault's Obsidian plugin at the one good copy of the program
pj = V / '.obsidian' / 'plugins' / 'quantum-papers' / 'main.js'
src = pj.read_text(encoding='utf-8')
bak = pj.with_name('main.js.before-2026-11-12.bak')
if not bak.exists(): shutil.copy2(pj, bak)
new_body = '''        try {
            // One program, one registry, one vault. Edited 2026-11-12: the old paths pointed at a folder that no longer exists.
            const serverDir = "D:\\\\GitHub\\\\OBS_-Quantum_Paper";
            this.serverProc = spawn("python", ["-X", "utf8", "quantum.py", "--port", "8765"], { cwd: serverDir, windowsHide: true });
        } catch (e) {'''
pat = re.compile(r'        try \{\s*const serverDir = .*?this\.serverProc = spawn\("python", args, \{ cwd: serverDir, windowsHide: true \}\);\s*\} catch \(e\) \{', re.S)
out, n = pat.subn(lambda m: new_body, src)
if n == 1:
    pj.write_text(out, encoding='utf-8'); print('plugin repointed; backup at', bak.name)
else: print('plugin NOT changed, pattern matched', n, 'times')
# 2. a launcher at the top of the vault
(V / 'START_QUANTUM_PAPER.bat').write_text('\r\n'.join([
    '@echo off', 'rem Starts Quantum Paper if it is not already running, then opens it.',
    'netstat -ano | findstr ":8765" | findstr LISTENING >nul', 'if errorlevel 1 (', '  cd /d "D:\\GitHub\\OBS_-Quantum_Paper"',
    '  start "Quantum Paper" /min python -X utf8 quantum.py --port 8765', '  timeout /t 2 >nul', ')', 'start "" http://127.0.0.1:8765', '']), encoding='utf-8')
print('launcher written at vault root')
# 3. the old copy inside the vault lacks the safety fixes: mark it and disarm its start file
old = V / '50_PRODUCTION_AND_PUBLICATION' / '90_SYSTEM_AND_AI_OPS' / 'Quantum_Papers_Server'
b = old / 'START_QUANTUM_PAPERS_SERVER.bat'
if b.exists(): b.rename(old / 'START_QUANTUM_PAPERS_SERVER.bat.OLD_DO_NOT_RUN'); print('old start file disarmed (renamed, not deleted)')
(old / '_READ_THIS_OLD_COPY.md').write_text('\n'.join([
    '# Old copy. Do not run.', '', 'Noted by Claude for David, 2026-11-12.', '',
    'This is the November 8 copy of Quantum Paper. The working program is at `D:\\GitHub\\OBS_-Quantum_Paper`.', '',
    'This copy does not have three fixes made on November 11:', '',
    '- It reads and writes with the Windows default encoding, so papers with special characters can fail to open.',
    '- A save that fails part-way can leave the paper empty.',
    '- The same file can be registered more than once under different spellings of its path.', '',
    'Its start file was renamed to `START_QUANTUM_PAPERS_SERVER.bat.OLD_DO_NOT_RUN` so it cannot be started by accident. Rename it back to undo.',
    'Its registry is in `state_registry`. Nothing in it was changed.', '']), encoding='utf-8')
import sqlite3
for db in (old / 'state_registry').rglob('*.db'):
    c = sqlite3.connect(db); t = [r[0] for r in c.execute("select name from sqlite_master where type='table'")]
    print('old registry', db.name, {x: c.execute(f'select count(*) from {x}').fetchone()[0] for x in t})
