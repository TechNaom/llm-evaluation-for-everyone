# Chapter 4 Project Rubric: Golden Set + Human Ratings for Yewbridge Regional Health Network's CarePlanDraft

This chapter's project combines a deterministic audit (TODOs 1-3) with an
open-ended readiness memo (TODO 4) — see `README.md` for why this shape
fits an L2 Assisted, partial-scaffold project. Grade your own completed
`starter.py` against the five criteria below, each worth up to 4 points
(20 points total).

## 1. Composition audit accuracy (0-4)

- **4:** All four categories correctly classified as adequately covered
  or not, using the actual_share >= target_share * 0.5 rule — including
  correctly flagging `new_diagnosis` (under its floor) and
  `end_of_life_or_palliative` (zero coverage) as both inadequate.
- **2:** 2-3 of 4 categories classified correctly.
- **0:** 0-1 of 4 categories classified correctly, or the TODO was left
  unfilled.

## 2. Kappa computation correctness (0-4)

- **4:** `cohens_kappa_multiclass` is implemented correctly and produces
  the exact expected value (kappa = 0.575, "moderate" agreement) when run
  against the real 18-item two-rater data.
- **2:** The function is implemented but has a computational error (e.g.
  wrong expected-agreement formula) producing an incorrect but
  plausible-looking value.
- **0:** The function is left as the stub (returns 0.0) or crashes.

## 3. Adjudication threshold accuracy (0-4)

- **4:** Correctly identifies `YB-109` (the only item with a 2+ point
  gap) as needing adjudication, and no others.
- **2:** The list includes YB-109 but also incorrectly includes 1-point
  gaps, or vice versa.
- **0:** The TODO is left empty or the threshold logic is fundamentally
  wrong (e.g. checks for exact equality instead of a gap).

## 4. Readiness memo quality (0-4)

- **4:** The memo explicitly states the golden set is NOT yet ready,
  names both composition gaps (the missing `end_of_life_or_palliative`
  stratum AND the under-floor `new_diagnosis` stratum) by name, cites
  the actual computed kappa (0.575, moderate) rather than a vague
  "agreement seems okay," and names the missing re-calibration cadence
  (H5) as a real, ongoing gap — not just a snapshot of today's numbers.
- **2:** The memo passes the structural check (120+ characters, names
  at least two of the four required elements) but is generic, or reaches
  a false "ready" conclusion despite the real gaps found in TODOs 1-3.
- **0:** The memo is missing, under 120 characters, or contradicts the
  learner's own TODO 1-3 findings (e.g. claims full coverage while
  TODO 1 correctly found two inadequate categories).

## 5. Completeness and self-check discipline (0-4)

- **4:** `python3 starter.py` scores a perfect 10/10 on the deterministic
  checks, and the learner can explain why TODO 4 is graded structurally
  rather than against one exact wording — i.e. understands the
  difference between "well-formed" and "actually a good judgment call,"
  and checked the latter by hand against `solution.py`.
- **2:** The deterministic checks (TODOs 1-3) pass, but the learner
  cannot explain what TODO 4's structural check does and doesn't verify.
- **0:** TODOs 1-3 do not pass the deterministic checks.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing result for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It scores a perfect 10/10 on the deterministic
checks (all four composition categories correctly classified, kappa
computed exactly as 0.575, `YB-109` the sole correctly-identified
adjudication case) and a full 4/4 structural pass on the readiness memo.
On the judgment criteria: the composition audit correctly distinguishes
an under-floor stratum from a fully-missing one (criterion 1); the kappa
computation matches the lesson's own formula exactly, not an
approximation (criterion 2); the adjudication list is exact, neither
over- nor under-inclusive (criterion 3); and the readiness memo names
every required concrete gap by name and number, reaches the honest "not
yet ready" conclusion the learner's own TODO 1-3 findings support, and
explicitly separates a snapshot-in-time kappa from the still-missing
re-calibration cadence (criterion 4) — a full 20/20 reference solution.

## What this project does NOT ask you to do (and why)

This project stops at a validated golden set and honestly-assessed human
ground truth. It does not ask you to build, prompt, or calibrate an LLM
judge against that ground truth — that is deliberately Chapter 6's job,
once Module 3's LLM-as-judge material (Chapters 5-6) has taught judge
design, rubric-to-prompt translation, and bias mitigation. Building a
judge against ground truth this project itself found still has real,
named gaps would repeat the exact mistake this course exists to teach
people out of: treating an unvalidated signal as if it were settled.
