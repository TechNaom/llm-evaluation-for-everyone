# Chapter 9 Exercises: Evaluating Classification and Extraction

Scenario for these exercises (deliberately different from the lesson's
Vosswick Home Insurance/ClaimRoute hook):

Nettlebridge Credit Union is a fictional regional credit union.
DisputeSort is an LLM tool that classifies incoming card-dispute tickets
into one of five categories (fraud, billing_error, merchant_dispute,
duplicate_charge, other) and extracts the transaction ID referenced in the
ticket text.

Eight tasks total. Five are marked production-gear — confusion matrix and
per-class precision/recall/F1 arithmetic, macro-vs-micro F1 arithmetic,
token-level extraction F1 arithmetic, naming a concrete calibration-check
action, and a full-taxonomy completeness check — not just concept recall.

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
