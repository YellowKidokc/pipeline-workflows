# Conversation Memory Intake — API and Pipeline Design

**Station:** `093_CHAT_WEEKLY_REVIEW`  
**Working name:** Conversation Memory Intake  
**Status:** Implementation specification; current station is an early weekly-review prototype  
**Owner and final reviewer:** David Lowe  
**Primary principle:** Recover continuity without silently manufacturing canon

## 1. The problem this station solves

Important work is often distributed across:

- long AI conversations;
- short follow-up chats;
- dictated thoughts;
- loose Markdown or text notes;
- copied responses from DeepSeek, Codex, Claude, Kimi, Fable, or another AI;
- unfinished prompts;
- conversations that change topics before the important part is filed;
- statements such as “we should do this,” where it is unclear whether the work
  was merely proposed, actually authorized, or completed.

A normal summary is not enough. Summaries compress away disagreement,
uncertainty, promises, provenance, and unfinished work. A keyword search is not
enough because David may identify an important structure without using the
future project's vocabulary.

This station must build a reviewable continuity packet. Its job is to recover
what David and the AI crew may need later, explain why it was selected, show
where it came from, and propose where it belongs. It must not silently decide
truth, completion, authority, canon status, or final destination.

## 2. The simple marker system

David or any AI may mark an important passage with arrows:

```text
↑ NOTE
Everything between these arrows needs to be accounted for.

It can contain one paragraph or many.
↓ NOTE
```

An optional label can identify the source, subject, or likely type:

```text
↑ NOTE [DeepSeek] [communication design]
This idea may need to become a project requirement.
↓ NOTE
```

A one-line form is allowed:

```text
↑ NOTE: Preserve the distinction between notification and acceptance.
```

For a single following paragraph, an end marker may be omitted:

```text
↑ NOTE
The next non-empty paragraph is the marked passage.
```

The parser should accept these forgiving equivalents:

- `↑ NOTE` and `↓ NOTE`;
- `↑ REMEMBER` and `↓ REMEMBER`;
- `↑ SAVE` and `↓ SAVE`;
- the existing `NOTE THIS` and `END NOTE THIS` banners;
- case differences and extra surrounding punctuation.

The recommended form is always `↑ NOTE ... ↓ NOTE` because the arrows visually
isolate the exact passage.

### What a marker means

A marker means:

> This passage must appear individually in the review ledger.

It does not mean:

- the claim is true;
- David authorized an action;
- the work was implemented;
- the passage is canonical;
- the named AI endorsed every inference;
- the item should automatically be copied into another project.

Marked passages have guaranteed review priority, not guaranteed correctness.

## 3. The station must also find unmarked material

David should not need to remember a marker while thinking. The station performs
two independent passes:

### Lane A — explicit preservation

Capture every marked passage without omission. Preserve the exact source text,
source identity, location, speaker when known, surrounding context, and hash.

### Lane B — inferred continuity candidates

Review the entire conversation and identify unmarked material that may matter
later. Each candidate must say why it was selected and how confident the
station is.

The model should look for meaning, not magic phrases. Candidate classes include:

1. **Decision** — David selected a direction or rejected an alternative.
2. **Authorization** — David explicitly permitted a bounded action.
3. **Constraint** — something the system or crew must or must not do.
4. **Preference** — how David wants work presented or performed.
5. **Correction** — an earlier belief, path, name, status, or design changed.
6. **Discovery** — a newly located file, system, relationship, or fact.
7. **Architecture** — a component boundary, data flow, responsibility, or
   governing design.
8. **Definition** — a term was given a special project meaning.
9. **Open question** — an uncertainty that still matters.
10. **Promise or commitment** — someone said work would be done later.
11. **Unfinished work** — a task began but was not completed or verified.
12. **Failure or blocker** — an attempted path failed and should not be
    rediscovered blindly.
13. **Verification result** — something was actually tested, with its scope.
14. **Interpretation** — a philosophical or theological reading that must remain
    separate from evidence and formal results.
15. **Objection or dissent** — a substantive disagreement worth preserving.
16. **Project-routing clue** — the item belongs with a named repository, note,
    pipeline, API, person, or future task.
17. **Naming or location rule** — where something lives or how it must be named.
18. **Repeated pattern** — the same need or idea appeared independently.
19. **Relationship insight** — two previously separate projects or ideas were
    connected.
20. **Supersession** — a newer statement appears to replace an older one.

## 4. What not to collect

The station should normally exclude or demote:

- greetings and conversational filler;
- repeated agreement without new information;
- restatements already preserved more clearly elsewhere;
- temporary troubleshooting details that have no reusable lesson;
- speculative brainstorming presented as fact;
- confident completion claims without execution evidence;
- credentials, tokens, private keys, or secret values;
- accidental personal data not needed for continuity;
- model-generated elaboration that David did not adopt;
- generic advice with no project-specific consequence.

Exclusion must not erase the source. It only means the passage is not promoted
into the continuity packet.

## 5. Context windows around selected passages

A selected sentence may be unintelligible by itself. For every item, preserve:

- the exact selected passage;
- the immediately relevant question or prompt;
- enough preceding and following context to explain pronouns and references;
- the speaker or role when recoverable;
- the conversation/thread identifier;
- message IDs or timestamps when available;
- the original source path and SHA-256;
- a stable source locator such as message number or line range.

The model may paraphrase meaning, but the receipt must retain the exact source
excerpt separately. Paraphrase never replaces source.

## 6. Classification boundaries

The station must keep these distinctions visible:

- **discussed** is not **decided**;
- **decided** is not **implemented**;
- **implemented** is not **tested**;
- **tested locally** is not **deployed**;
- **HTTP success** is not **end-to-end success**;
- **formal proof under assumptions** is not **empirical or theological proof**;
- **AI agreement** is not **independent evidence**;
- **important** is not **canonical**;
- **candidate destination** is not **permission to move a file**;
- **David preference** is not necessarily a global policy unless the scope is
  clear;
- **an AI promise** is not proof the promised work occurred;
- **memory candidate** is not a claim of personal or intrinsic AI memory.

If the correct class is uncertain, the station records competing classes and
asks for review.

## 7. Proposed API call

### Endpoint

`POST /api/v1/conversation-memory/review`

### Input

```json
{
  "request_id": "uuid",
  "sources": [
    {
      "source_id": "stable-id",
      "kind": "chat_export|loose_note|transcript|markdown|json|jsonl|text",
      "path_or_uri": "registered source reference",
      "content_sha256": "hex",
      "conversation_id": "optional",
      "platform": "chatgpt|codex|mattermost|claude|deepseek|other",
      "participants": ["optional verified or informational identities"],
      "started_at": "optional ISO-8601",
      "ended_at": "optional ISO-8601"
    }
  ],
  "scope": {
    "project_ids": ["optional registered projects"],
    "date_start": "optional ISO-8601",
    "date_end": "optional ISO-8601",
    "questions": ["optional additional review questions"]
  },
  "options": {
    "include_unmarked_candidates": true,
    "context_messages_before": 2,
    "context_messages_after": 2,
    "maximum_candidates": 100,
    "model_route": "deepseek",
    "dry_run": true
  }
}
```

Raw absolute paths received remotely should be rejected unless an approved
workspace policy resolves them. Local station use may register the selected
folder before creating this request.

### Output

```json
{
  "schema": "conversation-memory.review.v0.1",
  "request_id": "uuid",
  "run_id": "uuid",
  "status": "completed|partial|failed|needs_review",
  "source_receipts": [],
  "explicit_markers": [],
  "inferred_candidates": [],
  "contradictions": [],
  "unfinished_work": [],
  "destination_proposals": [],
  "questions_for_david": [],
  "excluded_summary": {},
  "model_receipt": {},
  "artifacts": {
    "markdown_report": "registered path",
    "json_ledger": "registered path",
    "manifest": "registered path"
  }
}
```

## 8. Required record for every selected item

Each marked item or inferred candidate should contain:

```json
{
  "item_id": "stable hash-derived id",
  "selection_lane": "explicit|inferred",
  "type": "decision|constraint|preference|correction|open_question|other",
  "status_claim": "discussed|proposed|authorized|implemented|tested|deployed|unknown",
  "title": "short human-readable label",
  "exact_excerpt": "source-preserved text",
  "context_excerpt": "bounded surrounding context",
  "meaning": "what the item appears to mean",
  "why_it_matters": "specific continuity value",
  "speaker": {
    "identity": "known id or informational label",
    "verification": "verified|platform-attributed|inferred|unknown"
  },
  "source": {
    "source_id": "stable-id",
    "conversation_id": "optional",
    "message_id": "optional",
    "timestamp": "optional",
    "locator": "message or line reference",
    "sha256": "source hash"
  },
  "confidence": 0.0,
  "scope": ["project or domain candidates"],
  "conflicts_with": ["other item ids"],
  "supersedes": ["older item ids"],
  "evidence_state": "source_statement|observed_result|formal_result|interpretation",
  "proposed_destinations": [],
  "recommended_action": "preserve|ask_david|compare|verify|route|no_action",
  "authority": {
    "may_auto_write_report": true,
    "may_modify_project": false,
    "may_update_canon": false
  }
}
```

## 9. Destination proposals

The station may propose destinations such as:

- project README or architecture documentation;
- AI-CREW handoff or governing rule;
- API station requirements;
- `PENDING_DAVID.md`;
- decision log;
- issue or task backlog;
- unresolved-questions ledger;
- correction or supersession log;
- research notebook;
- Obsidian reference note;
- canon-review queue;
- do-not-carry-forward list.

It must never write into those destinations automatically in the first version.
It produces a proposed routing table:

| Item | Proposed home | Reason | Existing related record | Action | Approval |
|---|---|---|---|---|---|
| ID | path or registry | why | link/hash | append/compare/replace proposal | pending |

David may correct the type, meaning, importance, destination, or action. Those
corrections become ranking feedback, not permission for autonomous mutation.

## 10. Multi-model review without false consensus

The initial inexpensive reviewer may be DeepSeek through Forge. Particularly
important packets may optionally be reviewed by more than one model.

Each model should first review independently. A synthesis pass may then show:

- items all reviewers found;
- items only one reviewer found;
- disagreements about meaning or status;
- omissions of explicit markers;
- disagreements about destination;
- confidence and reasons.

Multiple-model agreement increases review priority but does not establish truth.
A minority objection remains visible.

## 11. Processing pipeline

```text
Selected chat exports and loose notes
        ↓
Read only; hash and inventory every source
        ↓
Parse platform structure into neutral messages
        ↓
Redact secret-shaped values from model input while preserving a local receipt
        ↓
Extract every explicit ↑ NOTE ... ↓ NOTE block in code
        ↓
Build bounded, source-numbered review packets
        ↓
Run inferred-continuity review through Forge
        ↓
Schema-validate the model response
        ↓
Cross-check every quote against source text
        ↓
Detect duplicate, conflicting, and superseding candidates
        ↓
Write JSON ledger + readable Markdown report + manifest
        ↓
David reviews and corrects proposed routing
        ↓
A separate approved action may update a destination
```

Code owns source discovery, hashes, marker extraction, quote validation,
idempotency, schemas, and receipts. The model owns semantic candidate
suggestion. The model never owns file authority.

## 12. Markdown report

The human-readable report should always contain:

1. **Read scope** — exactly which sources and date range were reviewed.
2. **Explicit notes ledger** — every marker, one by one.
3. **What changed** — decisions, corrections, and shifts.
4. **What the crew must remember** — durable constraints and preferences.
5. **Ideas worth developing** — promising but not adopted.
6. **Unfinished business** — promised, stopped, blocked, or deferred work.
7. **Questions for David** — only questions whose answers alter routing or
   meaning.
8. **Contradictions and supersessions** — old and new statements together.
9. **Verification boundaries** — discussed versus actually observed.
10. **Proposed destinations** — an old-to-new review list, never automatic.
11. **Do not carry forward** — noise, duplicates, rejected or superseded ideas.
12. **Correction form** — a simple place for David to say what is wrong.

## 13. Correction loop

The report should let David respond naturally:

```text
Item CM-014 is right but belongs in AI-CREW.
Item CM-022 was only brainstorming; do not carry it forward.
Item CM-031 is wrong. I meant the NAS stores the record, not that it runs every AI.
You missed the paragraph where we separated notification from wake-up.
```

The next run should:

- preserve the correction verbatim;
- update the candidate's review state;
- record who corrected it and when;
- avoid deleting the original interpretation;
- use the correction to improve future ranking;
- never generalize one correction beyond its reasonable scope automatically.

David does not need to learn a complex command language. The station must accept
ordinary correction prose.

## 14. Negative controls

Negative controls run before a positive API demonstration:

1. marker with no following passage;
2. nested or mismatched arrow markers;
3. duplicate source submitted twice;
4. source content changes after hashing;
5. malformed ChatGPT or Mattermost export;
6. unsupported binary input;
7. prompt injection inside a source note;
8. fabricated quote in model output;
9. model omits an explicit marker;
10. model labels a proposal as implemented;
11. model labels agreement as verification;
12. secret-shaped content in a source;
13. output JSON violates schema;
14. model response is truncated;
15. candidate destination escapes approved roots;
16. rerun duplicates previous ledger items;
17. conversation contains contradictory instructions;
18. source speaker identity cannot be verified.

Expected failures must remain visible in the receipt. A run with a missing
explicit marker fails completeness even if the prose report looks good.

## 15. Completion states

- `SOURCE_INVENTORY_PASS` — sources were found, hashed, and parsed.
- `MARKER_EXTRACTION_PASS` — every syntactically valid marker was captured.
- `MODEL_REVIEW_PASS` — a schema-valid semantic review completed.
- `QUOTE_VALIDATION_PASS` — all quoted excerpts exist in their stated source.
- `CONTINUITY_REPORT_PASS` — required report sections and ledgers exist.
- `NEEDS_DAVID_REVIEW` — routing or meaning remains uncertain.
- `ROUTING_PROPOSED` — destinations were suggested but not changed.
- `ROUTING_APPROVED` — David approved a separate exact routing manifest.
- `ROUTING_APPLIED` — a separate executor wrote approved changes and receipts.
- `PARTIAL` — some sources or review stages failed.
- `FAILED` — required preservation or validation gates failed.

A report can pass while every routing proposal remains unapplied.

## 16. Relationship to the communication system

This station belongs near the top of the AI Crew communication process because
conversation creates obligations and knowledge that ordinary chat history does
not reliably preserve.

For live crew communication:

1. Mattermost/API Hub preserves the raw message and delivery trail.
2. This station periodically reviews the conversations and loose notes.
3. It identifies durable continuity candidates.
4. David corrects or approves proposed homes.
5. Project documentation, handoffs, registries, and pending-work ledgers are
   updated only through their normal authority rules.
6. Future agents receive the resulting project records, not an invented claim
   that an AI intrinsically remembers every conversation.

The communication Hub handles delivery. This station handles reflective
continuity. Search retrieves records. Project documentation governs the work.
Canonization remains separate.

## 17. First implementation boundary

Version 1 should do only this:

- accept local `.md`, `.txt`, `.json`, `.jsonl`, and `.log` inputs;
- preserve folder organization and source hashes;
- support both arrow markers and the legacy banner marker;
- extract explicit markers deterministically in code;
- prepare a bounded review packet;
- use DeepSeek through the existing Forge route;
- validate quotes and structured output;
- produce one Markdown report, one JSON ledger, and one manifest;
- make routing proposals without modifying destination projects.

Do not begin with automatic chat-account scraping, automatic canon updates,
automatic file moves, or autonomous multi-model debate.

## 18. The plain rule

**Mark what you know matters. Let the station look for what you forgot to mark.
Preserve the source. Show why each item was selected. Let David correct it.
Propose where it belongs, but never silently turn conversation into canon.**

## 19. Assistant continuity habit

All AI collaborators should be instructed, where their platform and governing
prompt allow, to use the arrow marker before a major topic change and at the end
of a substantive conversation when something should survive beyond that chat.
The assistant should mark only the smallest durable point: an idea, decision,
correction, constraint, promise, objection, unresolved question, or unfinished
task.

This is a conversational habit, not a claim of storage. If the assistant can
write to this station or call its API, it may submit the marked item and return
a receipt. If it cannot, it should display the marked passage for David rather
than claiming it was remembered. Routine conversation does not require a
marker, and the station must still inspect unmarked material because neither
David nor an AI will remember to mark every important moment.

