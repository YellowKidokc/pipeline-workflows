# FOLDER_SNAPSHOT

Point it at any folder → one HTML page showing what's in it: headline numbers, every doc as a circle (sized by length, colored by family), family overlap circles, a shared-vocabulary matrix, recurring terms, file types, subfolders, timeline, possible duplicates, and a searchable wall of every document. With DeepSeek on, each long doc gets a 2-line summary and the folder gets an overview at the top.

## Use
- **Double-click `Snapshot.bat`** → pick a folder in the dialog.
- **Drag a folder onto `Snapshot.bat`** → runs on that folder.
- Output: `_FOLDER_SNAPSHOT.html` inside the scanned folder; it opens automatically.
- **Obsidian vault:** run `INSTALL_IN_VAULT.bat` once. It adds a tiny
  `CREATE_VAULT_SNAPSHOT.bat` launcher to the chosen vault. Reports go into
  `_VAULT_SNAPSHOTS/` as timestamped history plus `latest.html`.
  `latest.html` can be refreshed without limit; only the newest 20 timestamped
  reports are retained by default (`--history-limit` changes that number).

Command line:
```
python folder_snapshot.py "D:\some\folder" --vault --open
python folder_snapshot.py "D:\some\folder" --vault --ai --open
python folder_snapshot.py "D:\big folder" --ai --max-files 20000 --max-ai 200 -o out.html
```

## Needs
- Python 3 (stdlib only).
- Optional AI goes through Forge at `FORGE_URL` (default `http://127.0.0.1:8790`).

## Limits (for huge folders)
5,000 files, first 2 MB of each, 60 AI summaries by default. A visible warning appears if the file
limit is reached. Skips `.git`, `node_modules`, `.obsidian`, venvs, and its own snapshot history.

Vault reports include clickable local navigation, exact duplicate SHA-256 groups, unresolved
wikilinks, approximate orphan notes, and a transfer-proposal builder. The HTML never moves files;
checked rows download a JSON proposal for later simulation and approval.

When `D:\theophysics-data\registry\document_registry.sqlite` is available, snapshots also
recognize registered source paths. Registered files display their stable document ID and link to
a generated read-only identity page under `D:\theophysics-data\registry\views`. That page expands
the document into its recorded versions, cross-document relations, and derived artifacts. Files
that are not registered continue to open normally and are never assigned an ID automatically.

## All-vault home

- `BUILD_VAULT_HOME.bat` reads Obsidian's registered vault list and makes one square card per vault.
- `SNAPSHOT_ALL_VAULTS.bat` refreshes every vault snapshot first, then opens that home page.
- Inside a vault report, square folder cards drill down through subfolders to individual pages.

## Migration Workbench

Double-click `MIGRATION_WORKBENCH.bat` to snapshot the outer
`faiththruphysics.com` campus, then drill into `_Theophysics_v5` or any other
folder. You can also drag another source folder onto the launcher. The local
browser page uses three panes—source tree, current contents, and destination
tree—and can:

- navigate every level through lazy-loaded tree, contents, and breadcrumb views;
- drag selected source rows onto destination folders to record routing proposals;
- select many folders and assign them to one campus destination together;
- mark mixed folders `SPLIT`, open their detailed snapshot, and return later;
- mark uncertain material `HOLD` or system material `EXCLUDE`;
- refresh file/folder/size counts repeatedly without losing prior rulings;
- export a complete `MIGRATION_PROPOSAL_*.json` for simulation and approval.

Decisions live under `%LOCALAPPDATA%\Theophysics\MigrationWorkbench`, outside
the source corpus. The Workbench does **not** copy, move, rename, overwrite, or
delete anything. Exported proposals explicitly set `execution_authorized=false`.

## examples/
The two hand-built reference pages this tool grew from (`STATISTICS_MATRIX_PROTOTYPE.html`, `Paper_Information_Matrix.html`) and a sample run on `ONE_MENU_SOURCES`.
