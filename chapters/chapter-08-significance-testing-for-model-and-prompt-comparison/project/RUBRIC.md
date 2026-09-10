# Chapter 8 Project Rubric: Stonecombe Department of Public Works' ServiceDeskDraft, Prompt A vs. Prompt B Across Three Task Types

This chapter's project combines seven deterministic checks (TODOs 1-7)
with an open-ended ship decision (TODO 8) — see `README.md` for why this
shape fits an L3 Independent, no-scaffold project. Grade your own
completed `starter.py` against the six criteria below (20 points total).

## 1. Paired-vs-unpaired and test-per-task-type correctness (0-4)

- **4:** `TEST_ASSIGNMENT` correctly identifies `extraction_fields` as
  "continuous" (paired t-test + paired permutation test) and
  `classification_routing` / `generation_reply` as "binary" (McNemar's
  test) — AND `paired_t_test`, `permutation_test_paired`, and
  `mcnemar_test` are all implemented correctly (deterministic score 6/6
  across TODOs 2-4).
- **2:** The test-family assignment is correct, but one of the three test
  implementations has a computational error (deterministic score 4-5/6).
- **0:** The test-family assignment is wrong for one or more tasks, or two
  or more implementations are wrong/left as stubs.

## 2. Confidence intervals and effect size reported (0-3)

- **3:** `cohens_dz` is implemented correctly (deterministic 1/1) AND the
  ship decision (TODO 8) explicitly reports the extraction task's 95%
  confidence interval on the mean difference (approximately [0.42, 0.89])
  and its effect size (dz approximately 1.00, a large effect) — not just a
  raw mean difference or a bare p-value.
- **1:** `cohens_dz` is implemented correctly but the ship decision never
  states a confidence interval or effect-size number.
- **0:** `cohens_dz` is left as the stub or is wrong.

## 3. Sample-size adequacy addressed (0-3)

- **3:** `SAMPLE_SIZE_ADEQUATE` correctly identifies `extraction_fields` as
  adequately sized (n=32 against a required ~19) and both
  `classification_routing` (n=40 against a required ~79) and
  `generation_reply` (n=36 against a required ~80) as UNDERSIZED for the
  stated minimum meaningful gap (deterministic 3/3).
- **1:** 1-2 of 3 tasks correctly classified.
- **0:** 0 of 3 correct, or the TODO was left unfilled.

## 4. Multiple-comparisons handling across task types (0-3)

- **3:** `MULTIPLE_COMPARISONS` correctly applies the Bonferroni
  correction (alpha = 0.05/3) and finds `extraction_fields` survives it
  while `classification_routing` and `generation_reply` do not
  (deterministic 3/3) — AND the ship decision explicitly names Bonferroni
  or the multiple-comparisons correction as the reason a single raw
  p<0.05 win would not have been enough to trust on its own.
- **1:** The deterministic check passes (3/3) but the ship decision never
  mentions the correction or why running 3 tests against the same
  candidates required one.
- **0:** The deterministic check scores 0-2/3.

## 5. Statistical-vs-practical-significance judgment in the ship decision (0-4)

- **4:** The ship decision correctly ships Prompt B for `extraction_fields`
  ONLY (the one result that is both statistically significant after
  correction AND practically significant against the stated 0.30-point
  minimum meaningful gap), explicitly separates that from
  `classification_routing` and `generation_reply` being UNDERPOWERED
  rather than confirmed no-difference (citing their required-n numbers,
  ~79 and ~80, against the pilot's actual n of 40 and 36), and explicitly
  states it is NOT shipping a blanket, all-tasks prompt swap on the
  strength of one task's win.
- **2:** The memo reaches a scoped, defensible decision but is missing one
  of the three required elements (e.g. never distinguishes "underpowered"
  from "no difference," or never states the not-a-blanket-swap point).
- **0:** The memo either recommends shipping Prompt B across all three
  tasks on the strength of the extraction win alone (the exact trap this
  chapter's multiple-comparisons section warns about), or is missing/under
  300 characters.

## 6. Completeness and self-check discipline (0-3)

- **3:** `python3 starter.py` scores a perfect 13/13 on the deterministic
  checks (TODOs 1-7), and the learner can explain why TODO 8 is graded
  structurally rather than against one exact wording.
- **1:** The deterministic checks pass but the learner cannot explain the
  difference between "well-formed" and "actually the right call."
- **0:** TODOs 1-7 do not pass the deterministic checks.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing result for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It scores a perfect 20/20 on the structural
self-check (13/13 across TODOs 1-7, 7/7 on the ship-decision structural
check). On the judgment criteria: the test-family assignment and all four
statistical functions are implemented exactly per the lesson's own
formulas (criterion 1); the ship decision cites the extraction task's real
95% CI ([0.42, 0.89]) and effect size (dz = 1.00, "large") rather than a
bare mean difference (criterion 2); sample-size adequacy correctly flags
extraction as adequately sized and both binary tasks as undersized for
their stated minimum meaningful gap, with the exact required-n numbers
(criterion 3); the Bonferroni correction is applied correctly and the ship
decision explicitly names it as the reason a single uncorrected win would
not have been enough (criterion 4); and the ship decision ships Prompt B
for extraction only, explicitly separates "underpowered" from "no
difference" for the other two tasks with their numbers, and explicitly
declines a blanket all-tasks swap (criterion 5) — a full 20/20 reference
solution.

## What this project does NOT ask you to do (and why)

This project stops at a rigorous, correctly-scoped ship decision for the
pilot data it hands you. It does not ask you to design the pilot's
sampling plan from zero (that is Chapter 3's dataset-construction
discipline, already exercised in the L1 and L2 projects) or to build an
LLM judge to produce the extraction and generation rubric scores (that is
Module 3's job, already exercised in the L2 project). Bringing statistical
rigor to a comparison someone else already ran is itself the specific,
common, and under-taught skill this project exists to build — repeating
earlier projects' dataset- or judge-construction work here would dilute
that focus rather than sharpen it.
