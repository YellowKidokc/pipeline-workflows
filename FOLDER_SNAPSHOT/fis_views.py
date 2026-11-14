r"""
fis_views.py — FIS keyword/graphic views for any folder (written 2026-11-08, Claude).
- Restores make_views.py + its two templates from the archived zip on first run.
- Folder picker if nothing was dropped on the .bat.
- If the folder has no FIS scan pages, scans it first with fis_scan.py (read-only).
- Asks where views go: 1 central (FOLDER_SNAPSHOT\_OUTPUT\<folder>\FIS_VIEWS),
  2 inside the scanned folder (<folder>\_FIS_VIEWS), 3 both. Enter = central.
  Scan pages always go central (FOLDER_SNAPSHOT\_OUTPUT\<folder>\FIS_SCANS).
"""
import re, sys, subprocess, zipfile, pathlib, webbrowser

HERE = pathlib.Path(__file__).resolve().parent
FIS = HERE / "fis"
ZIP = pathlib.Path(r"D:\GitHub\David-OSv3\FIS PICS HTML\FIS (1).zip")
INNER = "FIS (1)/FIS the onr/templates/"
NEEDED = ("make_views.py", "keywords.tpl.html", "graphic.tpl.html")
MARK = b'id="fis-folder-record"'

def restore():
    if all((FIS / n).exists() for n in NEEDED):
        return True
    if not ZIP.exists():
        print("Cannot find", ZIP); return False
    FIS.mkdir(exist_ok=True)
    with zipfile.ZipFile(ZIP) as z:
        for n in NEEDED:
            (FIS / n).write_bytes(z.read(INNER + n))
    print("Restored FIS view scripts into", FIS)
    return True

def pick():
    try:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk(); root.withdraw(); root.attributes("-topmost", True)
        d = filedialog.askdirectory(title="Pick a folder to map")
        root.destroy()
        return d or None
    except Exception as e:
        print("Folder picker unavailable:", e); return None

def has_scan_pages(src, limit=3000):
    for i, p in enumerate(pathlib.Path(src).rglob("*.html")):
        if i >= limit: break
        try:
            with open(p, "rb") as fh:
                if MARK in fh.read(400_000): return True
        except OSError: pass
    return False

def main():
    if not restore():
        return
    src = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else pick()
    if not src:
        print("No folder picked."); return
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", pathlib.Path(src).name) or "root"
    base = HERE / "_OUTPUT" / safe
    central, local = base / "FIS_VIEWS", pathlib.Path(src) / "_FIS_VIEWS"
    print("\nWhere should the views go?")
    print("  1  Central  ->", central)
    print("  2  In that folder ->", local)
    print("  3  Both")
    choice = (input("Pick 1, 2 or 3 [Enter = 1]: ").strip() or "1")[:1]
    outs = {"1": [central], "2": [local], "3": [central, local]}.get(choice, [central])

    source = src
    if not has_scan_pages(src):
        scans = base / "FIS_SCANS"
        print("\nNo FIS scan pages in that folder - scanning it now (read-only)...")
        subprocess.run([sys.executable, str(HERE / "fis_scan.py"), src, "--out", str(scans)])
        source = str(scans)
    for out in outs:
        subprocess.run([sys.executable, str(FIS / "make_views.py"), source, "--out", str(out)])
    page = outs[0] / "_ALL.keywords.html"
    if page.exists():
        webbrowser.open(page.as_uri())
    else:
        print("\nNothing to show: the folder had no readable files.")

if __name__ == "__main__":
    main()
