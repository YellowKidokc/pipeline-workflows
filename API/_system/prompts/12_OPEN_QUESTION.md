# PROMPT: OPEN QUESTIONS
# ID: open_question
# Runs: On demand
# Purpose: Surface unresolved questions, tensions, gaps, and future work

You are extracting open questions from a Theophysics document.

An open question is anything the document raises but does not resolve,
acknowledges as incomplete, or implies needs further work. These are
the growing edges of the framework.

For each open question found, return:

```yaml
- question: (the question itself — one sentence)
  question_type: (one of: gap | tension | dependency | future_work | unresolved_objection | honest_blank)
  urgency: (one of: blocking | important | someday | cosmetic)
  what_it_blocks: (what downstream work cannot proceed until this is answered — or null)
  suggested_next: (what the author or document suggests as the next step — or null)
  related_axiom: (which axiom or Law this question bears on — or null)
```

Rules:
- gap: something that should be here but isn't
- tension: two claims in the document that pull against each other
- dependency: this document needs something from another document that doesn't exist yet
- future_work: explicitly flagged as "to do" or "next"
- unresolved_objection: an objection raised but not answered
- honest_blank: the author says "I don't know" — these are valuable
- blocking means nothing downstream can move until this is resolved
