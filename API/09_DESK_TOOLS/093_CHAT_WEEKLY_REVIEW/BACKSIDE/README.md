# 093_CHAT_WEEKLY_REVIEW

This workflow prepares a source-preserving weekly packet from AI chat exports and optionally asks DeepSeek, through Forge, to review the week.

The fuller implementation contract is in
`CONVERSATION_MEMORY_API_SPEC.md`. It expands this weekly prototype into a
conversation-memory intake that preserves explicit notes and proposes important
unmarked continuity candidates without silently updating canon or project files.

Every call carries the shared `_system/config/AI_WORKING_POSTURE.md`: it is okay to make a bounded, reviewable mistake; think deeply, admit uncertainty, and leave correction notes. That freedom never grants mutation or canon authority.

## Marking something as a big deal

The preferred marker is:

```text
↑ NOTE [optional source or subject]
Everything between the arrows must be accounted for.
↓ NOTE
```

For one line:

```text
↑ NOTE: Preserve the distinction between notification and acceptance.
```

The current prototype already recognizes the legacy marker below. Arrow-marker
support is specified but still needs to be implemented and tested.

Put this exact line immediately above the important paragraph:

```text
==================== NOTE THIS ====================
```

The next non-empty paragraph is captured. For several paragraphs, use:

```text
==================== NOTE THIS ====================
Everything in this block matters.

It may contain several paragraphs.
================== END NOTE THIS ==================
```

The marker means “must be accounted for,” not “automatically true” or “automatically canon.”

## Use

1. Drop exported `.md`, `.txt`, `.json`, `.jsonl`, or `.log` chats into `INBOX`, preserving any folder organization you want.
2. Run `1 PREPARE WEEKLY REVIEW.bat`. This is local-only: it writes the packet and manifest without an AI call.
3. Read the packet if desired.
4. Run `2 REVIEW WITH DEEPSEEK.bat`. This routes the packet through Forge using the `deepseek` model route.

Source chats are read only. Outputs and SHA-256 provenance live in `OUTBOX`. Re-running a week replaces only that station-owned week's packet/report; it never changes source chats.

Command line:

```powershell
python BACKSIDE\93_chat_weekly_review.py "D:\path\to\chat exports"
python BACKSIDE\93_chat_weekly_review.py "D:\path\to\chat exports" --analyze --model deepseek
```

This station starts general. Later routing can promote marked items into the mailbox, project documentation, prompts, registries, or canon review, but it must never do so without the destination's normal authority rules.
