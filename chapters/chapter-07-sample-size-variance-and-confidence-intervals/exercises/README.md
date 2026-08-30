# Chapter 7 Exercises: Sample Size, Variance, and Confidence Intervals

Scenario for these exercises (deliberately different from the lesson's
Emberdale Logistics Group/DelayReplyDraft hook):

Briarcombe Telecom is a fictional regional internet and phone provider.
OutageReplyDraft is an LLM tool that drafts customer replies during service
outages, scored 0-5 by an LLM judge against a rubric before it reaches a
support agent's queue.

Eight tasks total. Six are marked production-gear — standard-error
arithmetic, Wilson-interval arithmetic, proportion sample-size arithmetic,
concept-to-gap mapping, naming a concrete sizing action, and a
full-taxonomy completeness check — not just concept recall.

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
