# Chapter 9 Project Rubric: Ravensmoor Regional Water Authority's MeterDisputeSort

This chapter's project combines six deterministic checks (TODOs 1-6) with
an open-ended launch decision memo (TODO 7) — see `README.md` for why this
shape fits Module 5's own applied lab. Grade your own completed
`starter.py` against the five criteria below (20 points total).

## 1. Classification metrics correctness (0-4)

- **4:** `build_confusion_matrix`, `per_class_prf`, `macro_f1`, and
  `micro_f1` are all implemented correctly (deterministic 4/4 across
  TODOs 1-2), correctly finding macro F1 = 0.889 (below the 0.90 floor)
  and micro F1 = 0.900 (equal to accuracy).
- **2:** One of the four functions has a computational error (deterministic
  2-3/4).
- **0:** Two or more functions are wrong or left as stubs.

## 2. Extraction metric correctness (0-3)

- **3:** `token_level_prf` is implemented correctly, scoring a perfect
  10/10 on the deterministic check and correctly finding mean token-level
  F1 = 0.754 (below the 0.80 floor), noticeably higher than the exact-match
  rate of 0.300.
- **1:** `token_level_prf` scores 5-9/10 (a partial implementation error).
- **0:** `token_level_prf` scores 0-4/10 or is left as the stub.

## 3. Threshold selection and calibration correctness (0-4)

- **4:** `precision_recall_at_threshold`, `select_threshold`,
  `reliability_diagram`, and `expected_calibration_error` are all
  implemented correctly (deterministic 4/4 across TODOs 4-5), correctly
  finding the selected threshold of 0.70 (precision=0.800, recall=0.571)
  and an ECE of 0.105 (above the 0.10 ceiling).
- **2:** One of the four functions has a computational error (deterministic
  2-3/4).
- **0:** Two or more functions are wrong or left as stubs.

## 4. Combined gate correctness (0-3)

- **3:** `task_type_eval_gate` correctly returns "HOLD" (not "SHIP") given
  the real numbers above, with all three individual checks reported
  (deterministic 2/2).
- **1:** The verdict is correct but the individual checks dict is missing
  or incomplete.
- **0:** The verdict is wrong (returns "SHIP" on data that fails 2 of 3
  checks) or the function is left as the stub.

## 5. Launch decision memo judgment (0-6)

- **6:** The memo cites the macro F1 (0.889, below floor), the mean
  extraction token F1 (0.754, below floor), the selected threshold (0.70)
  and its precision/recall (0.800/0.571), the calibration ECE (0.105,
  above ceiling), states an explicit HOLD recommendation, AND
  specifically names `leak_dispute`'s recall (0.667) as the highest-
  priority fix given the asymmetric cost of a missed real leak — not just
  a generic "several metrics are below floor" summary.
- **3:** The memo reaches a defensible HOLD conclusion citing most of the
  required numbers but never specifically calls out `leak_dispute` as the
  highest-stakes failure mode, treating all four gate checks as equally
  important.
- **0:** The memo recommends SHIP despite 2 of 3 gate checks failing, is
  missing more than one required number, or is under 400 characters.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing result for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It scores a perfect 27/27 on the structural
self-check (20/20 across TODOs 1-6, 7/7 on the memo's structural check).
On the judgment criteria: all classification, extraction, threshold, and
calibration functions are implemented exactly per the lesson's own
formulas (criteria 1-3); the combined gate correctly returns HOLD with all
three checks visible (criterion 4); and the launch memo cites every
required number, states an explicit HOLD, and specifically names
`leak_dispute`'s 0.667 recall as the priority fix given the cost asymmetry
of a missed real leak, rather than treating all four gate failures as
equally urgent (criterion 5) — a full 20/20 reference solution on the
judgment rubric.

## What this project does NOT ask you to do (and why)

This project stops at building and applying a classification-and-
extraction launch gate to pilot data it hands you. It does not ask you to
design the pilot's sampling plan from zero (Chapter 3's discipline,
already exercised in the L1 and L2 projects) or to determine statistical
significance of any observed gap between candidate models (Chapter 8's
job, exercised in the L3 project). Applying Chapter 9's own metric
taxonomy correctly to one real, fixed launch decision is itself the
specific, common, and under-taught skill this project exists to build —
pulling in earlier chapters' dataset-construction or later chapters'
significance-testing work here would dilute that focus rather than
sharpen it.
