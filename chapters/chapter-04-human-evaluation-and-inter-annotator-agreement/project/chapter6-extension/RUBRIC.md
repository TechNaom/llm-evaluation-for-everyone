# Chapter 6 Extension Rubric: Judge Calibration + Bias Mitigation for Yewbridge Regional Health Network's CarePlanDraft

This extension combines a deterministic set of checks (TODOs 1-3) with an
open-ended readiness memo (TODO 4) — see `README.md` for why an extension
directory, not edits to Chapter 4's own project, is the right mechanism.
Grade your completed `starter.py` against the five criteria below, each
worth up to 4 points (20 points total).

## 1. J3 judge-vs-human validation (0-4)

- **4:** `pearson_r` is implemented correctly and `judge_human_r` matches
  the expected value (0.773) computed over `JUDGE_SAMPLE_SCORES` vs the
  matching `HUMAN_GOLD` entries for the six sampled items.
- **2:** The function is implemented but has a computational error
  producing a plausible-but-wrong value.
- **0:** The function is left as the stub (returns 0.0) or crashes.

## 2. Verbosity-bias check accuracy (0-4)

- **4:** Correctly answers `"no"` — the real probe's padded score (5)
  does not exceed its short score (5), so this single probe shows no
  verbosity-bias signal on CarePlanDraft, consistent with the chapter's
  own Pikeshire finding.
- **2:** Answers "no" but cannot explain why the content-anchored rubric
  makes this the expected result.
- **0:** Answers "yes", or leaves the TODO empty.

## 3. Mitigation selection accuracy (0-4)

- **4:** All four biases mapped to the correct menu key —
  position→`swap_and_require_agreement`,
  verbosity→`content_anchored_rubric_plus_length_blindness`,
  self_preference→`different_judge_model`,
  leniency_drift→`stateless_scoring` — and the learner can name which are
  ACUTE for CarePlanDraft's deployment shape (self-preference especially,
  since the same local model both drafts and judges).
- **2:** 2-3 of 4 mapped correctly.
- **0:** 0-1 correct, or the TODO left unfilled.

## 4. Readiness memo quality (0-4)

- **4:** The memo states the judge is NOT yet ready, cites the actual
  computed r (0.773) and flags the 6-item sample as too small, notes the
  verbosity probe showed no signal, names the same-model self-preference
  risk, AND carries forward Chapter 4's own gaps (kappa = 0.575 moderate,
  the two composition gaps) rather than treating this half in isolation.
- **2:** Passes the structural check (200+ chars, names at least two
  required elements) but is generic or reaches a false "ready" verdict.
- **0:** Missing, under 200 characters, or contradicts the learner's own
  TODO 1-3 findings.

## 5. Completeness and integration discipline (0-4)

- **4:** `python3 starter.py` scores a perfect 10/10 on the deterministic
  checks, and the learner can explain how this half sits ON TOP of
  Chapter 4's golden-set-and-ratings half — i.e. that calibrating a judge
  against ground truth Chapter 4 itself found still has gaps is progress,
  not a finished pipeline.
- **2:** The deterministic checks pass but the learner cannot explain the
  two-half project structure.
- **0:** TODOs 1-3 do not pass the deterministic checks.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0.
`solution.py` is one complete, valid reference scoring a full 20/20 (10/10
deterministic plus a 4/4 structural memo pass).

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It scores a perfect 10/10 on the deterministic
checks: `pearson_r` computes exactly 0.773 on the six-item sample
(criterion 1); the verbosity answer is the correct `"no"` the real probe
supports (criterion 2); all four biases map to the correct menu key,
with self-preference correctly identified as the acute one for a
same-model drafter/judge setup (criterion 3); and the readiness memo
reaches the honest "not yet ready" verdict, cites r = 0.773 and the
6-item small-sample caveat, notes the clean verbosity probe, names the
same-model self-preference risk, and carries forward Chapter 4's kappa =
0.575 and composition gaps (criterion 4) — a full 20/20 reference.

## What this extension deliberately does NOT do (and why)

It does not re-run the golden-set composition audit or the two-rater kappa
— those are Chapter 4's project, taken here as a given input, exactly as
Chapter 5's hook took Pikeshire's golden set as given. It also cannot
fully demonstrate the self-preference mitigation (a different judge model),
because this course's zero-cost policy runs a single local model as both
drafter and judge; the mitigation is specified and selected, but running a
second model is disclosed as out of scope, not silently skipped.
