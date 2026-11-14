# BUILD PROMPT — Information Matrix + FIS at scale + one runner
Written 2026-11-08 by Claude (coordinator) for the crew. Destination first; find the structure yourselves.

## Where we're going
David wants to point ONE button at any folder — including very big ones — and get back pages that show
him everything in it: every keyword, every connection, and the statistics of every paper, so he can SEE
the corpus and decide what to do with it. He navigates by sight and by route (where things sit), so the
output is pages he can look at, not reports he has to read.

## What already exists (read these first)
- `folder_snapshot.py` + `Snapshot.bat` — WORKS. Folder → one HTML page. Leave it alone; reuse its scan.
- `examples/Paper_Information_Matrix.html` — a front-end PROTOTYPE with DEMO NUMBERS (seeded RNG).
  NOTE: `examples/STATISTICS_MATRIX_PROTOTYPE.html` is byte-identical to it. It is ONE prototype, not two.
  The layout (headline strip, family bands of circles, corpus-vs-academic toggle, family map, the wall)
  is the target look. Nothing computes its numbers yet.
- `FIS_VIEWS/*.keywords.html` + `*.graphic.html` — earlier FIS outputs (keywords + graphic per source).
- `FIS_VIEWS_ALL.bat` — BROKEN: points to `D:\GitHub\David-OSv3\FIS PICS HTML\FIS the onr\templates\make_views.py`,
  which no longer exists at that path. Find where make_views.py went (or rebuild it) before reusing.

## The three things to build
1. **Paper Information Matrix, for real.** Same layout as the prototype, real numbers. Per paper:
   compute the statistics (text/size, structure, vocabulary, claims via the CPEL scorecard where a
   `· CPEL.md` exists, links/citations). Compare against David's own corpus (percentiles across the folder).
   Where there's no honest academic benchmark, show "no benchmark" — never invent one.
2. **FIS for big folders.** Keywords + connections (which docs share vocabulary, which terms recur,
   clusters) over tens of thousands of files. Must stream / chunk, not load everything into memory.
   Must say on the page if it hit a limit.
3. **One runner.** `RUN_ALL_ON_FOLDER.bat`: drag a folder on → runs snapshot + statistics matrix + FIS
   → one index page linking the three. NOT the Obsidian vault mode.

## Found 2026-11-08 (affects #2)
- `make_views.py` (now restored to `FOLDER_SNAPSHOT\fis\` by `fis_views.py`) does NOT scan raw folders.
  It renders views FROM FIS scan pages: HTML files carrying a
  `<script type="application/json" id="fis-folder-record">` block (see the four `*FIS.html` pages in
  `D:\GitHub\David-OSv3\FIS PICS HTML\FIS (1).zip` for the schema). Tested: raw folder -> 0 records;
  scan pages -> views build fine.
- The scanner that WRITES those records is not in the zip or the folder. So FIS-at-scale needs a
  folder -> fis-folder-record producer. folder_snapshot.py already walks the folder; emitting the
  record from its scan is likely the shortest path. Then make_views.py works unchanged.

## Rules that are not negotiable
- Never move, rename, or edit David's files. Read-only on existing files; the only thing allowed
  inside a scanned folder is the report folder, and only if David picks option 2 or 3.
- No demo numbers in real outputs. If a statistic can't be computed, show it as missing.
- Positions are stable: if a page lays documents out spatially, the same document lands in the same place
  on every rerun (seeded by its path/ID), so David's route memory works across runs.
- WHERE OUTPUT GOES: every tool asks once per run: 1 central (`FOLDER_SNAPSHOT\_OUTPUT\<folder>\...`),
  2 inside the scanned folder, or 3 both. Enter = central. `fis_views.py` already does this; match it.
- Mark AI-judged numbers differently from computed ones (the prototype already does: diamond vs dot).
- Stdlib-first Python like folder_snapshot.py; AI calls only through Forge, optional, off by default.

## Done means
David drags his largest folder onto the runner and gets three pages and an index, with no crash,
honest limits shown, and the same layout on the second run.
