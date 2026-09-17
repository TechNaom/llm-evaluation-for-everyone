# Chapter 12 Project (Module 6 Applied Lab): Ashenmoor Telehealth Network's VisitNoteDraft

Build a versioned eval-suite / drift-monitoring platform — per
`docs/curriculum/CURRICULUM_MAP.md`'s own Module 6 lab description for this
chapter. This is a single-chapter applied deliverable, distinct from the
course's numbered L1-L4 ladder projects (L1 after Ch. 2, L2 after Ch. 4/6,
L3 after Ch. 8, L4 the Ch. 13 capstone — none of which land in Module 6).

## The scenario

Ashenmoor Telehealth Network is a fictional telehealth provider.
**VisitNoteDraft** drafts clinical visit-note summaries from clinician
dictation.

You are handed real, fixed platform data — a golden-set dataset-version
snapshot pair (before/after hashes), a 10-run eval history
(2026-07-01 through 2026-07-10, 25 items per run), and a product-registry
entry with no owner on file — and asked to implement this chapter's own
toolkit yourself: dataset-version diffing, a self-implemented Population
Stability Index drift check, a regression gate (reusing a provided paired
permutation test, not re-deriving it), a combined evaluation-platform
gate, and an open-ended platform-hardening memo.

## How to run this

```bash
python3 starter.py
```

Fill in every `# TODO`, then run this file to see your score. Compare
against `solution.py`, which scores a perfect total, and self-grade your
own memo's judgment quality against `RUBRIC.md`.

## Files

- `starter.py` — the fixed platform data, a given helper
  (`paired_permutation_test`), TODOs, and scoring harness.
- `solution.py` — one complete, valid reference solution.
- `RUBRIC.md` — a 5-criterion rubric for self-grading the open-ended
  platform-hardening memo (TODO 5) beyond what the automated score checks.
- `index.html` — the styled project page (same content, for browser
  reading).
