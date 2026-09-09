# Chapter 8 Exercises: Significance Testing for Model and Prompt Comparison

Scenario for these exercises (deliberately different from the lesson's
Calderwood Mutual Insurance/ClaimDecisionDraft hook):

Brackfield Regional Airport Authority is a fictional regional airport
operator. GateChangeAlertDraft is an LLM tool that drafts passenger alert
messages when a departure gate changes, scored 0-5 by an LLM judge against
a rubric before it reaches the paging system.

Eight tasks total. Five are marked production-gear — paired t-test
arithmetic, McNemar's test arithmetic, Cohen's dz effect-size arithmetic,
naming a concrete multiple-comparisons action, and a full-taxonomy
completeness check — not just concept recall.

## How to run these

```bash
python3 starter.py
```

Fill in every `# TODO`, then run this file to see your score. Compare
against `solution.py`, which scores a perfect total.

## Files

- `starter.py` — the exercises and scoring harness.
- `solution.py` — one complete, valid reference solution.
- `index.html` — the styled exercises page (same content, for browser
  reading).
- `ai-paired.html` — a fresh scenario, worked solo first, then critiqued
  against a plausible-but-flawed AI diagnosis.
