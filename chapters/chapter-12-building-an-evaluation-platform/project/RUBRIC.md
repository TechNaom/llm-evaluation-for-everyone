# Chapter 12 Project Rubric: Ashenmoor Telehealth Network's VisitNoteDraft

This chapter's project combines four deterministic checks (TODOs 1-4) with
an open-ended platform-hardening memo (TODO 5) — see `README.md` for why
this shape fits Module 6's own applied lab. Grade your own completed
`starter.py` against the five criteria below (20 points total, mapped
proportionally from the automated 46-point structural score).

## 1. Dataset-version diffing correctness (0-4)

- **4:** `dataset_version_audit` correctly reports `changed=True` and
  `changed_ids=["vn-02", "vn-04"]` (deterministic 10/10 on the automated
  check).
- **2:** `changed` is correct but `changed_ids` is wrong or incomplete.
- **0:** `changed` is wrong, or the function is left as the stub.

## 2. Population Stability Index correctness (0-4)

- **4:** `population_stability_index` returns `1.91689` for the
  2026-07-01-vs-2026-07-10 comparison, matching the automated check.
- **2:** The function is a plausible partial implementation (e.g., correct
  binning but a wrong epsilon or formula sign) landing within 0.5 of the
  correct value.
- **0:** The value is off by more than 0.5, or the function is left as the
  stub.

## 3. Regression gate and combined-gate correctness (0-6)

- **6:** `regression_gate` correctly returns `diff=-0.1191`, `p_value=0.0`,
  `is_regression=True` AND `evaluation_platform_gate` correctly returns
  `verdict="FAIL"` (deterministic 20/20 across both automated checks).
- **3:** One of the two functions is correct but not the other.
- **0:** Both are wrong, or either is left as a stub.

## 4. Structural completeness of the memo (0-1)

- **1:** The memo is 400+ characters and mentions PSI, the regression
  finding, at least one specific changed item id (`vn-02` or `vn-04`),
  ownership, and an explicit PASS/HOLD/FAIL recommendation (deterministic
  check, 6/6).
- **0:** The memo is missing one or more of the above, or under 400
  characters.

## 5. Platform-hardening memo judgment (0-5)

- **5:** The memo cites the actual PSI value (1.91689, significant drift),
  the actual regression statistics (diff=-0.1191, p=0.0), names BOTH
  changed dataset items specifically (`vn-02`, `vn-04`), identifies the
  missing-ownership finding as the ROOT CAUSE the other three findings
  trace back to (not a fourth independent problem), and states an explicit
  FAIL recommendation.
- **3:** The memo reaches a defensible FAIL or HOLD conclusion citing most
  of the required numbers, but doesn't identify ownership as the root
  cause underlying the other findings.
- **0:** The memo recommends PASS despite all four checks failing, names no
  specific dataset item, or is under 400 characters.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing result for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It scores a perfect 46/46 on the automated
structural self-check (10/10 on TODO 1, 10/10 on TODO 2, 10/10 on TODO 3,
10/10 on TODO 4, 6/6 on TODO 5's structural check). On the judgment
criteria: dataset-version diffing correctly identifies `vn-02` and `vn-04`
as the two changed items (criterion 1); PSI correctly computes to 1.91689,
"significant drift" (criterion 2); the regression gate correctly computes
diff=-0.1191 at p=0.0 and the combined gate correctly returns FAIL
(criterion 3); and the memo cites all required numbers, names both changed
items specifically, explicitly identifies missing ownership as the root
cause the other three findings trace back to, and states an explicit FAIL
(criterion 5) — a full 20/20 reference solution on the judgment rubric.

## What this project does NOT ask you to do (and why)

This project stops at building and applying this chapter's own evaluation-
platform toolkit to fixed platform data it hands you. It does not ask you
to design VisitNoteDraft's own golden set from zero (Chapter 3's
discipline, already exercised in the L1 and L2 projects), determine
whether the 2026-07-10 regression is statistically significant using a
method you derive yourself (Chapter 8's own machinery, correctly reused
here as a given black-box function rather than re-taught), or design
VisitNoteDraft's own model architecture or prompt (out of scope for this
entire course). Implementing dataset-version diffing, a self-implemented
PSI drift check, a regression gate built on already-validated machinery,
and a combined governance-aware gate correctly against one real, fixed
platform snapshot is itself the specific, common, and under-taught skill
this project exists to build — pulling in earlier chapters' dataset-
construction work or re-deriving Chapter 8's significance test here would
dilute that focus rather than sharpen it.
