# FIS Folder

Folder-local HTML intelligence under the existing Drive Brain master at
`http://127.0.0.1:28280/fis/`. This is a separate task from the Notification Hub.

`START.bat` starts the local service if port 28280 is free and opens its page.
It does not install a startup task. If a different master already owns that
port, integrate this packet's `/fis` mount into that instance before opening it;
the launcher does not kill or replace a listener.

## First run

```powershell
python BACKSIDE/run.py init-pilot
python BACKSIDE/run.py check canonical-rebuild
python BACKSIDE/run.py serve
```

The pilot attaches the already reviewed Stage 1 registry. Its infrastructure/index
rulings, work IDs and Nabla placeholders survive. This setup registers only the
Canonical Rebuild pilot; Desktop, Documents and entire drives are not silently
enabled. Register another scope when ready through the HTML or:

```powershell
python BACKSIDE/run.py add-hub "D:\SomeFolder" --label "My folder"
```

Each scope gets its own registry. Registering Desktop or Documents beneath a
drive scope gives that subtree to the more specific hub, so the parent does not
scan it twice. One local service dispatches commands across these logical hubs;
this is not yet a separate network daemon per drive. Scope IDs persist in the
config; the existing Drive Brain retains volume-serial discovery for its own
installed `_BRAIN` nodes. This task does not install drive-root files or implement
NAS failover. Those remain explicit deployment work.

State defaults to `%LOCALAPPDATA%\David-OS\FIS_FOLDER`, outside source folders.
`DAVID_OS_ROOT` overrides the David-OSv3 engine path; `FIS_FOLDER_HOME` overrides
state. Live config is `<state>/config.json`, not this example. Other than the
attached pilot, each registry and generated `FIS.html` lives under
`<state>/hubs/<id>/`. The source's existing FIS.html is preserved. The served
view refreshes from registry records; saved snapshots require the service for
live operations. There is no source-page overwrite until a publishing policy is
chosen. Normal scan boundaries exclude secret/system/dependency paths and other
registered child scopes; explicit file limits abort rather than claiming a
partial inventory is complete. Offline roots never infer source deletion.

## What runs

- Check for changes: incremental SHA-256 inventory, added/changed/missing/returned
  path report, then regenerated HTML/JSON views.
- Read: source text bound to the scanned hash, at most 12,000 characters; excerpts
  are visibly identified. Source paths remain inside the selected hub.
- Ask DeepSeek: metadata plus the latest check, and up to three explicitly selected
  source excerpts. Keys stay in the backend. No background model calls. Set
  `DEEPSEEK_API_KEY` before launching the service; unavailable credentials produce
  an honest unconfigured result, not an invented answer.
- Commands are centrally recorded in `relay.sqlite`. Command summary receipts go
  to `<state>/OUTBOX/MANA/` for the eventual Mana handoff. Mana's endpoint/protocol
  is not known yet; no network delivery is claimed or attempted.

Enabled scopes check every 15 minutes while the server runs. Failed attempts
also wait for the interval rather than repeatedly rescanning. Closing the browser
does not stop the server. Pause/Resume persists per hub. `serve --no-watch` disables scheduled checks. Source
renames, moves, deletion, shell execution and canon approval are not commands.
The review/type/χ engines retain separate feeds; legacy Chi is not converted into
Nabla. The full classifier writer and statistical-audit adapter are separate work.

## Reused components

| Existing component | Reuse |
|---|---|
| `FAST API/brain_server.py` | Master application and locked port 28280; `/fis` mounted beneath it |
| David-OS `engine/registry.py` | Incremental inventory, permanent IDs, review queues, exports |
| David-OS `fis/gate.py` | Exclusions and link/protected-path checks |
| Existing FIS HTML | Theme/style reused; folder interface generated from the registry |
| Existing hub DeepSeek call | Backend provider call, no key in HTML |
| AUTOFOLDER router | Report/relay architecture retained; move/command runner not invoked |
| FOLDER_SNAPSHOT | Reviewed for scoped HTML/context pattern; no second bulk scan engine |
| AI_ROUNDTABLE | Reviewed; no Mattermost posts or paid roundtables invoked |
| CODEX POP UP / Script Hub / DRIVE_SETUP | Existing launch surfaces retained; no startup/install actions invoked |

See the David-OS tests in `tests/test_folder_hub.py` for scope isolation, command
receipts, source changes, bounded scans, source reading and local HTTP sessions.

## Verification and deployment boundary

The pilot passed local HTTP and headless Chromium checks (desktop and mobile),
including reading an actual source, filtering, a zero-hash rescan and a real
DeepSeek inventory question. Source byte hashes and modification times matched
before and after. Live receipts and screenshots are in the owned state folder.
The Browser plugin had no browser connection, so visual checks used standalone
headless Chromium. Keys were not placed in HTML or test receipts.

The local task, registry and fingerprint suite passes 33 tests; Action Center
passes 3 tests. Broader legacy orchestrator/unified tests cannot currently collect:
their existing `engines.pipeline` dependency is absent from this checkout (and
`D:\BIL\engines`). This task starts directly through the working Drive Brain kit
and does not depend on that missing engine tree. The orchestrator guard explicitly
holds `local-service` recipes rather than treating an empty DAG as completed.
No absent legacy engine was reconstructed or substituted during this task.

Only the pilot is enabled. Per-drive network daemons, NAS failover, sign-in startup,
writing FIS pages into source folders and remote Mana delivery are not deployed.
