# Master Excel Synchronization Hub — Proposal Hold

**Status:** NOT A CANONICAL SYNC AUTHORITY  
**Correction recorded:** 2026-11-07  

The duplicate-prevention goal is correct, but “newest file wins” is not safe registry governance. This folder must not broadcast a dropped workbook automatically. The proposed hub does not yet provide a verified five-target transaction, conflict resolution, rollback receipt, or authority check.

Any workbook placed here is a **candidate intake artifact**, not the master. It requires:

1. A named authoritative source.
2. Lock-safe snapshot and SHA-256 receipt.
3. Schema, sheet, formula, UUID, and collision validation.
4. An old-to-new review list.
5. David's approval before promotion or export.
6. Backups, rollback, and per-destination verification.

The approved direction is one identity authority with recorded proposals and one-way validated exports. FIS may propose collision-free names; it does not mint identity. Pipeline stations produce immutable receipts. YouTube, Desktop/Mastery Equation, FIS, and Faith-through-physics-atoms consume the same IDs through thin clients or exports rather than maintaining independent UUID generators.

Do not run `workflows\sync_master_registries.py` as a canonical broadcast on the basis of this proposal. The pre-existing script must be separately reviewed and hardened before activation.
