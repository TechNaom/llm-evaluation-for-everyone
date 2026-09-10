# Chapter 9 Project (Module 5 Applied Lab): Ravensmoor Regional Water Authority's MeterDisputeSort

This is Module 5's own applied lab, per `docs/curriculum/CURRICULUM_MAP.md`
("build a classification eval with threshold selection") — not one of the
course's numbered L1-L4 ladder projects, which compose across multiple
chapters/modules and land at their own designated points (L1 after Ch. 2,
L2 after Ch. 4/6, L3 after Ch. 8, L4 the Ch. 13 capstone). This project
applies Chapter 9's own toolkit end-to-end, on one fresh scenario, in one
sitting.

## The scenario

Ravensmoor Regional Water Authority is a fictional regional water utility.
MeterDisputeSort classifies incoming meter-reading dispute tickets into one
of five categories (`leak_dispute`, `billing_error`, `reading_error`,
`service_request`, `other`), extracts the referenced meter ID from the
ticket text, and uses a confidence score to auto-flag "urgent-leak" tickets
for same-day dispatch — a delayed real leak costs real water damage, while
a false alarm costs a wasted truck roll.

## The task

You are handed real, fixed pilot data (a 40-item classification batch, a
10-item meter-ID extraction sample, and 20/40-item confidence-scored
urgent-leak samples) and asked to implement Chapter 9's own toolkit
yourself — none of it is pre-built:

1. **TODO 1** — `build_confusion_matrix()` and `per_class_prf()`.
2. **TODO 2** — `macro_f1()` and `micro_f1()`.
3. **TODO 3** — `token_level_prf()` for the extraction sample.
4. **TODO 4** — `precision_recall_at_threshold()` and `select_threshold()`,
   applied against a stated 0.75 minimum-precision constraint for the
   urgent-leak auto-flag.
5. **TODO 5** — `reliability_diagram()` and `expected_calibration_error()`,
   checking whether the confidence score behind TODO 4's threshold is
   trustworthy.
6. **TODO 6** — `task_type_eval_gate()`, bundling macro F1, mean extraction
   token F1, and calibration ECE into one SHIP/HOLD verdict.
7. **TODO 7 (open-ended)** — a launch decision memo citing every number
   above and an explicit SHIP/HOLD recommendation tied to the highest-
   stakes failure mode, not just a pass/fail rundown.

## Why this data is fixed and disclosed, not a live capture

Whether a classification-and-extraction system clears its own launch gate
is exactly as teachable on realistic, disclosed, fixed pilot data as on a
live model capture — the same judgment call this course's statistics
chapters (7-8) made and disclosed for their own lesson data. This project's
data is fixed and fully disclosed in `starter.py`, not a live capture, so
every number is exactly reproducible.

## How to run it

```bash
python3 starter.py
```

TODOs 1-6 are deterministic and graded exactly against a reference
implementation (20 points total). TODO 7 (the launch memo) is graded
structurally (does it cite the specific numbers your own TODOs found, does
it separate the classification/extraction/threshold/calibration checks,
does it call out the highest-stakes failure specifically) — not against
one exact wording (7 points total, 27 total).

## How to check your work for real

1. Run `python3 starter.py` until TODOs 1-6 pass exactly and TODO 7 scores
   at least 5/7 structurally.
2. Compare your launch memo against `solution.py`'s — not to match its
   wording, but to check whether you reached the same category of
   conclusion: HOLD, with `leak_dispute` recall named as the specific
   highest-priority fix, not a generic "needs more work."
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, the fixed pilot data, every TODO, and the
  scoring harness.
- `solution.py` — one complete, valid reference solution (27/27).
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file, for
  browser reading).
