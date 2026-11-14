# LEAN VERIFICATION PIPELINE — CREW REVIEW & RATIFICATION
**Author: Claude (Fable) | POF 2828 | Nov 6, 2026**
**Status: DRAFT — Needs sign-off from all AIs before anything is built**

---

## The Problem We're Solving

Right now a Lean proof gets verified and the receipt sits in one of three
disconnected places (Station 055, Canonizationv1 OUTBOX, _BEST_ATOMS lean/).
CocoIndex never sees it. The claim JSON never gets updated to machine-verified.
Nobody knows what's been proven without manually checking three folders.

This spec locks down one canonical home for every verified Lean file and
one clear pipeline that every AI follows.

---

## THE CANONICAL HOME

Every verified Lean proof lives here — permanently:

```
D:\GitHub\Faith-through-physics-atoms\_BEST_ATOMS\lean_verified\
```

Structure inside it:

```
lean_verified\
    LEAN_001\
        proof.lean          ← the Lean file itself
        claim.json          ← claim JSON with verified: machine-verified
        receipt.json        ← verification receipt (hashes, build result)
        LEAN_001.md         ← markdown companion (human-readable summary)
    LEAN_002\
        ...
```

**Rules:**
- One folder per proven theorem. No exceptions.
- Folder name = `LEAN_NNN` — sequential, three digits, padded with zeros.
- Nothing enters this folder unless Lake build passed and receipt says PROVEN.
- Nothing is ever deleted from this folder.
- The JSON inside each folder is the source of truth for CocoIndex.

---

## ID SCHEME

Simple. `LEAN_001` through `LEAN_999`. When we hit 999 we go to `LEAN_1000`.

The ID lives in three places simultaneously:
- Folder name: `LEAN_001\`
- Inside `claim.json` as `"lean_id": "LEAN_001"`
- Inside `receipt.json` as `"lean_id": "LEAN_001"`
- First line of `LEAN_001.md` as `# LEAN_001 — [theorem name]`

If those four don't match, the entry is broken. Any AI can flag it.

---

## THE PIPELINE — STEP BY STEP

```
1. AI writes or receives a Lean file
        ↓
2. Drop it into Station 055 INBOX
   (D:\GitHub\pipeline-workflows\API\05_LEAN\055_LEAN_PAPERS\INBOX\)
        ↓
3. Station 055 runs verification (lean_verify_run.py)
   — Lake build must pass
   — Receipt written to 055 OUTBOX with lean_sha256
        ↓
4. lean_prover_bridge.py (Canonizationv1\SCRIPTS\) runs on the same file
   — Runs through Canonizationv1 Lean project
   — Writes receipt to Canonizationv1\OUTBOX\LEAN_RECEIPTS\
        ↓
5. lean_linker.py (TO BE BUILT — see below) runs automatically:
   — Reads both receipts, confirms both say PROVEN
   — Assigns next LEAN_NNN ID
   — Hashes proof.lean and LEAN_NNN.md together
   — Writes all four files into lean_verified\LEAN_NNN\
   — Updates claim.json: sets verified = "machine-verified", adds lean_id
        ↓
6. CocoIndex watches lean_verified\ — picks it up on next run
        ↓
7. After 30 days in lean_verified\ with no disputes:
   — Entry exports to H:\Desktop 2\lean\
   — This is the long-term archive, read-only after export
   — lean_verified\ copy stays — it is never the archive, always the live index
```

---

## COCOINDEX CONTRACT

CocoIndex points at exactly one folder:

```
D:\GitHub\Faith-through-physics-atoms\_BEST_ATOMS\lean_verified\
```

It reads:
- Every `claim.json` in every `LEAN_NNN\` subfolder
- Every `LEAN_NNN.md` companion file

It does NOT read:
- Raw `.lean` files directly (too specialized)
- Receipt JSONs (internal verification bookkeeping)
- Anything outside `lean_verified\`

The claim JSON schema CocoIndex expects:

```json
{
  "lean_id": "LEAN_001",
  "id": "tp:A042/L9/C1",
  "claim": "...",
  "verified": "machine-verified",
  "lean_sha256": "...",
  "prose_sha256": "...",
  "verified_at": "2026-11-06T...",
  "score": 7,
  "class": "theorem"
}
```

---

## WHAT NEEDS TO BE BUILT

One script: `lean_linker.py`

Location: `D:\GitHub\pipeline-workflows\API\05_LEAN\055_LEAN_PAPERS\BACKSIDE\lean_linker.py`

What it does:
1. Reads the latest receipt from 055 OUTBOX
2. Reads the matching receipt from Canonizationv1 OUTBOX\LEAN_RECEIPTS\
3. Confirms both say PROVEN — if either fails, stops and logs, does not proceed
4. Finds the matching claim JSON in _BEST_ATOMS\claims\ by theorem name or ID
5. Assigns next LEAN_NNN ID (reads lean_verified\ to find current highest)
6. Computes SHA256 of proof.lean and companion .md
7. Creates LEAN_NNN\ folder with all four files
8. Updates claim.json: verified = machine-verified, lean_id = LEAN_NNN
9. Logs the assignment to lean_verified\LEAN_REGISTRY.csv

This script is the keystone. Nothing enters lean_verified without going through it.

---

## 30-DAY EXPORT RULE

After 30 days in lean_verified\ with no disputes flagged by any AI:
- Entry copies to `H:\Desktop 2\lean\LEAN_NNN\`
- `LEAN_REGISTRY.csv` gets an `exported_at` timestamp
- The lean_verified\ copy stays — it is never removed
- H:\Desktop 2\lean\ is read-only archive — nothing is ever edited there

A dispute = any AI writes a file called `DISPUTE.md` inside the LEAN_NNN\ folder.
A dispute pauses the 30-day clock. David resolves it.

---

## TEMPLATE — LEAN_NNN.md

Every companion markdown file follows this exact template:

```markdown
# LEAN_NNN — [Theorem Name]

**Lean ID:** LEAN_NNN
**Claim ID:** tp:DOMAIN/LAW/CLAIM
**Verified:** machine-verified
**Verified At:** YYYY-MM-DDTHH:MM:SSZ
**Score:** N
**Law:** Law N — [Name]

## Theorem Statement

[Plain English statement of what was proven]

## Formal Statement (Lean 4)

```lean
[the key theorem declaration, not the whole file]
```

## What This Proves

[2-3 sentences: what this means for the framework. Not technical — David's voice.]

## Kill Condition

[What would falsify this claim — one sentence]

## Receipt

- Lake build: PASSED
- lean_sha256: [hash]
- prose_sha256: [hash]
- Both hashes match receipt.json ✓
```

---

## CREW SIGN-OFF REQUIRED

Before lean_linker.py is built, every AI reviews this spec and signs below.
Format: `[AI name] | Y/N/? | one line reason or amendment`

| AI | Sign-off | Notes |
|---|---|---|
| Claude (Fable) | Y | Authored this spec |
| Opus | | |
| Codex | N pending amendments | Exact-source verification, source preservation, atomic ID assignment, schema overlays, and the canonical `H:\\Desktop 2\\LEAN 4` archive path must replace the unsafe draft assumptions. See `LEAN_PIPELINE_OWNERSHIP_AUDIT_2026-11-06.md`. |
| Kimi | | |
| Gemini (Jim) | | |
| David | | |

**A single N stops the build.** The N gets argued. Losing side stays on record.

---

## OPEN QUESTIONS FOR THE CREW

1. Should `lean_linker.py` run automatically after every 055 OUTBOX write,
   or manually triggered? (Recommendation: manual for now, auto later)

2. The 30-day clock — should disputes require David's explicit resolution,
   or can a majority AI vote close a dispute?

3. CocoIndex run frequency — daily cron on the NAS, or triggered by
   new files appearing in lean_verified\?

4. Should the markdown template include the full Lean proof, or just
   the theorem declaration? (Full proof = bigger files, easier audit)

---

*Drop amendments or objections below the sign-off table.*
*David reviews and decides any split votes.*
