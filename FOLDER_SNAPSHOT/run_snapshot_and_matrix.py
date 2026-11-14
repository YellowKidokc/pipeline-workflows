r"""
run_snapshot_and_matrix.py — Unified runner for Folder Snapshot + Paper Statistics Matrix.
Written for David Lowe | November 8, 2026.

Accepts any folder (drag & drop or GUI picker).
Asks the user where outputs should go:
  1  Central  -> FOLDER_SNAPSHOT\_OUTPUT\<folder_name>
  2  Inside that folder -> <target_folder>
  3  Both (Central + Inside scanned folder)
Runs:
  1. folder_snapshot.py  -> _FOLDER_SNAPSHOT.html
  2. paper_information_matrix.py -> _STATISTICS_MATRIX.html
  3. Builds _INDEX.html dashboard linking both.
Opens the resulting index in the default browser.
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import pathlib
import re
import shutil
import subprocess
import sys
import webbrowser

HERE = pathlib.Path(__file__).resolve().parent
BASE_OUTPUT = HERE / "_OUTPUT"


def pick_folder():
    try:
        import tkinter as tk
        from tkinter import filedialog
        r = tk.Tk()
        r.withdraw()
        r.attributes("-topmost", True)
        d = filedialog.askdirectory(title="Pick a folder to snapshot and analyze")
        r.destroy()
        return d or None
    except Exception as e:
        print("Folder picker unavailable:", e)
        return None


def build_index_html(folder_name: str, folder_path: str, has_snapshot: bool, has_matrix: bool) -> str:
    now_str = dt.datetime.now().strftime("%B %d, %Y at %I:%M %p")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dashboard · {folder_name}</title>
<style>
:root {{
  --plane:#f5f5f2; --surface:#fcfcfb; --ink:#0b0b0b; --ink2:#52514e; --muted:#898781;
  --grid:#e1e0d9; --accent:#2a78d6; --accent2:#1baf7a; --border:rgba(11,11,11,.10);
}}
@media (prefers-color-scheme: dark) {{
  :root {{
    --plane:#0e0e0d; --surface:#171716; --ink:#ecebe7; --ink2:#b4b2ab; --muted:#7d7b74;
    --grid:#2a2a27; --accent:#3987e5; --accent2:#199e70; --border:rgba(255,255,255,.10);
  }}
}}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--plane); color:var(--ink); font-family:system-ui,-apple-system,"Segoe UI",sans-serif; padding:32px 20px 80px; }}
main {{ max-width:960px; margin:0 auto; display:grid; gap:24px; }}
h1 {{ font-size:32px; font-weight:600; margin:0 0 6px; letter-spacing:-.01em; }}
.sub {{ color:var(--muted); font-size:13px; margin:0; word-break:break-all; }}
.cards {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(320px,1fr)); gap:18px; margin-top:12px; }}
.card {{ background:var(--surface); border:1px solid var(--grid); border-radius:12px; padding:24px; display:grid; gap:12px; transition:border-color .15s, box-shadow .15s; }}
.card:hover {{ border-color:var(--accent); box-shadow:0 6px 24px rgba(0,0,0,.08); }}
.badge {{ display:inline-block; font-size:11px; font-weight:600; text-transform:uppercase; letter-spacing:.08em; padding:4px 10px; border-radius:999px; background:rgba(42,120,214,.1); color:var(--accent); width:max-content; }}
.badge.green {{ background:rgba(27,175,122,.1); color:var(--accent2); }}
h2 {{ font-size:20px; font-weight:600; margin:0; }}
p {{ margin:0; color:var(--ink2); font-size:14px; line-height:1.5; }}
.btn {{ display:inline-flex; align-items:center; justify-content:center; gap:8px; padding:11px 18px; border-radius:8px; background:var(--accent); color:#fff; text-decoration:none; font-size:13.5px; font-weight:500; margin-top:8px; width:max-content; transition:opacity .15s; }}
.btn:hover {{ opacity:.9; }}
.btn.secondary {{ background:transparent; border:1px solid var(--grid); color:var(--ink); }}
.btn.secondary:hover {{ background:var(--grid); }}
footer {{ font-size:12px; color:var(--muted); margin-top:20px; }}
</style>
</head>
<body>
<main>
  <div>
    <h1>{folder_name}</h1>
    <p class="sub">{folder_path} · Generated on {now_str}</p>
  </div>

  <div class="cards">
    <div class="card">
      <span class="badge">Structure & Topology</span>
      <h2>Folder Snapshot</h2>
      <p>Visual map of the entire directory tree, file sizes, families, vocabulary pulse, change timeline, and potential duplicates.</p>
      {'<a class="btn" href="_FOLDER_SNAPSHOT.html">Open Folder Snapshot →</a>' if has_snapshot else '<span style="color:var(--muted);font-size:13px">Snapshot not generated</span>'}
    </div>

    <div class="card">
      <span class="badge green">Analytics & Rigor</span>
      <h2>Paper Information Matrix</h2>
      <p>Full 19-family statistics matrix: readability scores, vocabulary richness (MTLD), citation counts, math & Lean proof metrics, and CPEL scorecards.</p>
      {'<a class="btn" style="background:var(--accent2)" href="_STATISTICS_MATRIX.html">Open Information Matrix →</a>' if has_matrix else '<span style="color:var(--muted);font-size:13px">Matrix not generated (no markdown/text files)</span>'}
    </div>
  </div>

  <footer>
    <p>Theophysics Pipeline Workflows · Station 023 FOLDER_SNAPSHOT</p>
  </footer>
</main>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Snapshot and Information Matrix Runner")
    parser.add_argument("folder", nargs="?", help="Target folder to process")
    parser.add_argument("--dest", choices=["1", "2", "3"], help="Destination choice: 1=Central, 2=Local, 3=Both")
    parser.add_argument("--open", action="store_true", default=True, help="Open index in browser when done")
    args = parser.parse_args()

    target_str = args.folder
    if not target_str:
        print("No folder provided on command line. Opening folder picker...")
        target_str = pick_folder()

    if not target_str:
        sys.exit("No folder selected.")

    target = pathlib.Path(target_str).resolve()
    if not target.is_dir():
        sys.exit(f"Target path is not a directory: {target}")

    safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", target.name) or "root"
    central_dir = BASE_OUTPUT / safe_name
    local_dir = target

    dest_choice = args.dest
    if not dest_choice:
        print("\n" + "=" * 65)
        print(f"  TARGET FOLDER: {target}")
        print("=" * 65)
        print("Where should the reports be saved?")
        print(f"  [1] Central  -> {central_dir}")
        print(f"  [2] Inside scanned folder -> {local_dir}")
        print(f"  [3] Both (Central + Scanned folder)")
        try:
            raw_input = input("Choose 1, 2, or 3 [Enter = 1]: ").strip()
            dest_choice = raw_input[:1] or "1"
        except EOFError:
            dest_choice = "1"

    dest_choice = dest_choice if dest_choice in ["1", "2", "3"] else "1"
    target_dirs = []
    if dest_choice in ["1", "3"]:
        target_dirs.append(central_dir)
    if dest_choice in ["2", "3"]:
        target_dirs.append(local_dir)

    for d in target_dirs:
        d.mkdir(parents=True, exist_ok=True)

    print(f"\n[1/3] Generating Folder Snapshot for: {target.name}...")
    temp_snapshot = central_dir / "_FOLDER_SNAPSHOT.html"
    snapshot_cmd = [
        sys.executable,
        str(HERE / "folder_snapshot.py"),
        str(target),
        "-o",
        str(temp_snapshot),
    ]
    sub_res1 = subprocess.run(snapshot_cmd)
    has_snapshot = (sub_res1.returncode == 0 and temp_snapshot.exists())

    print(f"\n[2/3] Generating Paper Information Matrix...")
    temp_matrix = central_dir / "_STATISTICS_MATRIX.html"
    matrix_cmd = [
        sys.executable,
        str(HERE / "paper_information_matrix.py"),
        str(target),
        "-o",
        str(temp_matrix),
    ]
    sub_res2 = subprocess.run(matrix_cmd)
    has_matrix = (sub_res2.returncode == 0 and temp_matrix.exists())

    print(f"\n[3/3] Generating Dashboard Index...")
    index_html = build_index_html(target.name, str(target), has_snapshot, has_matrix)
    temp_index = central_dir / "_INDEX.html"
    temp_index.write_text(index_html, encoding="utf-8")

    # Replicate to target directories
    for d in target_dirs:
        if d != central_dir:
            if has_snapshot:
                shutil.copy2(temp_snapshot, d / "_FOLDER_SNAPSHOT.html")
            if has_matrix:
                shutil.copy2(temp_matrix, d / "_STATISTICS_MATRIX.html")
            shutil.copy2(temp_index, d / "_INDEX.html")
        print(f"  -> Reports saved to: {d}")

    primary_index = target_dirs[0] / "_INDEX.html"
    print(f"\nDone! Dashboard ready at: {primary_index}")
    if args.open:
        webbrowser.open(primary_index.as_uri())


if __name__ == "__main__":
    main()
