# Chapter 12 Exercises: Building an Evaluation Platform

Scenario for these exercises (deliberately different from the lesson's
Thornquist Home Services Group hook):

Maplecrest Municipal Transit Authority is a fictional regional transit
agency. `RiderReplyBot` answers rider questions about routes, delays, and
fare disputes. The agency's eval team built a correct golden-set eval at
launch but has no shared infrastructure across it: no dataset versioning,
no run registry, no drift check, and no regression gate.

Eight tasks total. Three are marked production-gear — implementing
dataset-version diffing from content hashes, distribution binning for
drift detection, and a simplified regression gate — not just concept
recall.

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
