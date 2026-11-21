# 106_MASTER_NAMER

Proposes a name for every file in a series under the Linked Record System (Codex, 1.0-review.1). **Renames nothing.** No API.

- Folder label: `NN_CODE_Readable` (`06_CAS_The_Case`). The number is display order; the code is the identity.
- File name: `IDENTITY__ROLE[_KIND][-letter].ext` (`MIM.06.ACTS__WRT_MAIN.md`, `MIM.06.ACTS__RDR_FAQ.md`).
- Standing, tags, chi signature and paper key stay in the record, never in the name. Only David writes CANON.
- Same proposed name twice -> edition letters a, b, c by modified time, flagged. The script never picks a winner.

Run: drag a series folder onto `2 RUN ON FOLDER.bat`, or `python master_namer.py <series folder> [--series MIM] [--outbox DIR]`.

Output in OUTBOX: `NAME_INDEX.csv` (every file), `NAME_INDEX.html`, `FLAGS.csv`, `SUMMARY.md`.

Flags: ROLE_UNKNOWN, SLUG_UNKNOWN, ROOT_STUB, FAQ_NAME_MISMATCH, DUPLICATE_DECLARED_ID, EDITION_LETTERED, PREFIX_COLLISION, SAME_ROLE_TWO_FOLDERS.

Role rules are the `RULES` list at the top of the script, matched on the shallowest folder below the paper folder. Edit freely; they only propose.
TODO for button.py wiring: launchers currently call the script directly.
