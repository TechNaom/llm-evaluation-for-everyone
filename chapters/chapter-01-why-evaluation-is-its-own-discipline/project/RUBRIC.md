# Chapter 1 Project Rubric: Diagnose Talbrook Freight Underwriters' Evaluation Gaps

This chapter's project is a diagnosis-and-prioritization task (see
`README.md` for why this shape, not a build task, is the right first
project). Grade your own completed `starter.py` against the five
criteria below, each worth up to 4 points (20 points total).

## 1. Checklist-question mapping accuracy (0-4)

- **4:** All five facts are mapped to five distinct checklist questions,
  and each mapping is defensible on the fact's actual content (not just
  a plausible-sounding guess) — e.g., fact 3 (the score measures
  formatting, not the stated factual-accuracy goal) maps to Q3, not Q1.
- **2:** Most (3-4) facts are mapped to the correct question, or all
  five are mapped but one or two collide onto the same question when
  the scenario clearly describes five distinct gaps.
- **0:** Most mappings are incorrect, or fewer than three facts are
  mapped to a valid question ID at all.

## 2. Evidence quality (0-4)

- **4:** Each fact's `evidence` restates the specific mechanism from
  the scenario in the learner's own words (not copy-pasted verbatim
  from `starter.py`'s docstring), showing the evidence was actually
  understood, not just located.
- **2:** Evidence is present for all five facts but is copy-pasted
  verbatim or is too generic to show real understanding of the
  specific mechanism.
- **0:** Evidence is missing or is a placeholder for most facts.

## 3. Fix concreteness (0-4)

- **4:** Every fix is a specific, actionable step (names a real
  action: writing a target definition, reading and specifying an
  opaque metric's mechanics, replacing a mismatched metric, adding
  adversarial dataset examples, computing a chance-corrected agreement
  statistic) — never a vague "be more careful" or "double-check it."
- **2:** Fixes are present for all five facts but some are vague or
  restate the problem rather than proposing a real step.
- **0:** Most fixes are missing, vague, or not actually actionable
  steps.

## 4. Prioritization reasoning (0-4)

- **4:** `PRIORITIZED_ORDER` uses all five questions exactly once, and
  `JUSTIFICATION` gives a real, specific reason for the ordering —
  referencing why naming the real target and checking metric-goal
  alignment (Q2/Q3) has to come before breaking-case testing or
  agreement statistics can mean anything (Q4/Q5), the same reasoning
  the lesson's own checklist-ordering logic makes.
- **2:** The order is well-formed, but the justification is generic
  ("these are all important, roughly in this order") without real
  reasoning about dependency between questions.
- **0:** `PRIORITIZED_ORDER` is missing, malformed, or the
  justification is missing or under 40 characters.

## 5. Completeness and self-check discipline (0-4)

- **4:** `python3 starter.py` passes the structural self-check with no
  errors, and the learner can explain in their own words why the
  self-check only verifies structure (completeness, distinct
  questions, non-trivial field lengths) and not the specific wisdom of
  any one fix — i.e., understands the difference between "well-formed"
  and "correct," and checked the latter by hand against `solution.py`.
- **2:** The self-check passes, but the learner cannot explain what it
  does and doesn't verify.
- **0:** The self-check does not pass.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing diagnosis for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It passes the structural self-check with no
errors (all five facts mapped to five distinct questions, every
evidence and fix field well above the minimum length,
`PRIORITIZED_ORDER` a valid permutation of all five question IDs,
`JUSTIFICATION` well above 40 characters). On the four judgment
criteria: question mappings are each directly traceable to the specific
mechanism in the corresponding fact (criterion 1); evidence restates
the mechanism rather than quoting the scenario verbatim (criterion 2);
every fix names a specific, real step — writing a target definition,
reading and specifying the opaque score's mechanics, replacing the
mismatched metric, adding adversarial dataset examples, computing
Cohen's kappa (criterion 3); and the prioritization justification
explicitly reasons about why Q2/Q3 (naming and checking the real
target) has to be resolved before Q4/Q5 (breaking-case testing and
agreement statistics) can mean anything (criterion 4) — a full 20/20
reference diagnosis.
