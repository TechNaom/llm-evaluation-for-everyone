# Chapter 13 Project Rubric: Corranmoor Health Network's CarePath Evaluation System Design

Grade your own filled-in design document against the six criteria below,
each worth up to 5 points (30 points total). See `README.md` for the full
business problem.

## 1. Task-type decomposition, both components (0-5)

- **5:** Both components correctly identify their own task type (CarePath
  Answers: generation/RAG; CarePath Scheduler: agent/tool-use), each
  justified by a real structural signal (retrieves context vs. calls
  tools), not just an asserted label.
- **3:** Both task types are correctly identified, but the justification
  is generic ("it's a RAG system") rather than tied to a specific
  structural fact about CarePath's own product.
- **0:** A task type is missing or wrong (e.g., treating CarePath
  Scheduler as a RAG surface, or CarePath Answers as an agent surface).

## 2. Readiness checks and verdict arithmetic, both components (0-5)

- **5:** `self_check.py` passes cleanly on both components (all `checks`
  and `verdict` fields filled in, and the verdict correctly computed from
  the checks) AND the `checks` declared are an honest, defensible read of
  a realistic current state (not all `True` — a real capstone names real
  gaps, the way `solution/SOLUTION_DESIGN_DOCUMENT.md` names bias
  mitigations and a significance test each honestly left incomplete).
- **3:** `self_check.py` passes (the verdict is arithmetically consistent
  with the stated checks), but the declared checks read as uniformly
  `True` with no disclosed gap, undermining the honesty discipline this
  course has modeled since Chapter 1.
- **0:** `self_check.py` fails on one or both components (missing
  section, unparseable block, or a verdict that doesn't match the
  declared checks).

## 3. CarePath Answers' 8-step recipe plan (0-5)

- **5:** All 8 steps (task-type decomposition, golden-set design, metric
  validity, human baseline, judge validation and bias mitigation,
  statistical rigor, task-type metric, infrastructure) are present and
  each names a real, specific mechanism from its own chapter (e.g., a
  real stratification plan naming CarePath Answers' own traffic
  categories, a real groundedness-metric description, a real bias-check
  list) — not a generic restatement of "we'll validate the judge" with no
  mechanism named.
- **3:** All 8 steps are present, but two or more read as generic rather
  than naming CarePath Answers' own specific mechanism or scenario detail.
- **0:** One or more steps are missing, or the plan proposes a metric
  family (e.g., generic text similarity) that doesn't fit a RAG surface's
  actual failure mode.

## 4. CarePath Scheduler's 8-step recipe plan (0-5)

- **5:** All 8 steps are present, correctly using agent/tool-use
  methodology (trajectory match, not groundedness), and the golden-set
  plan includes a real, specific should-refuse stratum with a defensible
  reason tied to CarePath Scheduler's own actual risk (an agent taking an
  action it should have refused).
- **3:** The steps are correct and present, but the should-refuse stratum
  or the trajectory-match description is thin or generic.
- **0:** One or more steps are missing, or the plan proposes a RAG-shaped
  metric (e.g., groundedness) for an agent surface with no tool-selection
  or trajectory concept at all.

## 5. Cross-component synthesis (0-5)

- **5:** Section 3.1 names the specific failure modes (not labels) that
  make one shared metric impossible across the two components; 3.2
  proposes a real, concrete future change for each component and
  correctly identifies what would change in that component's golden-set,
  metric, or infrastructure plan as a result; 3.3 names a real, specific
  shared-team risk (not a generic "resourcing is hard" answer) tied to a
  concrete failure mode like Chapter 12's own DispatchNotes finding, with
  a real guard against it.
- **3:** All three subsections are present and reasonable, but one is
  generic rather than tied to a specific real fact or mechanism.
- **0:** One or more of the three subsections is missing or is a
  placeholder.

## 6. Overall document completeness and internal consistency (0-5)

- **5:** All 23 required sections are present (`self_check.py` confirms
  this mechanically); no section contradicts another (e.g., a component
  whose `checks` says `metric_validated_vs_human: False` but whose 1.3/2.3
  write-up claims validation is already complete); every honest gap named
  in the checks is reflected somewhere in the corresponding written plan,
  not silently dropped.
- **3:** All sections present, but at least one internal inconsistency
  exists between a stated check and its own written plan.
- **0:** One or more required sections are missing entirely.

## Passing bar

**24/30 (80%)** or higher, with no single criterion scoring 0, is a
passing response for this chapter's own self-graded check — the same 80%
bar every project since Chapter 5's has used.

## How this rubric was used to grade `solution/SOLUTION_DESIGN_DOCUMENT.md`

Run `python3 solution.py`. It passes the full structural self-check (all
23 sections present, both components' checks-to-verdict arithmetic
correct, both verdicts honestly HOLD). On the six qualitative criteria:
both task types are correctly identified with a real structural
justification (Criterion 1); both components' `checks` disclose real,
specific gaps (bias mitigations and a fabricated-claim finding for
CarePath Answers; a non-significant prompt comparison for CarePath
Scheduler) rather than an all-`True` claim (Criterion 2); CarePath
Answers' 8 steps each name a real mechanism, including the specific
stratification categories and the groundedness metric's per-claim
computation (Criterion 3); CarePath Scheduler's 8 steps correctly use
trajectory-match methodology with a defended should-refuse stratum
(Criterion 4); the cross-component synthesis names real failure modes for
the divergence, a real concrete future change (a new `cancel_referral`
tool), and a real shared-team risk tied directly to Chapter 12's own
DispatchNotes finding (Criterion 5); and the full document is internally
consistent, with every disclosed gap in each component's `checks`
reflected in its own written plan (Criterion 6) — a full 30/30 reference
response.

## Why this rubric, and not a scored `starter.py`

A rubric requiring an actual working CarePath Answers or CarePath
Scheduler pipeline would be testing implementation skill this course
doesn't teach at the capstone level, not the architect-level composition
judgment Module 6 is actually about. The six criteria above deliberately
mirror the shape every project since Chapter 5's has used
(objectively-checkable facts graded by a script, open-ended reasoning
graded by a rubric against a reference response) — the genuine difference
here, consistent with the L4 "Architecture Challenge" tier's own
no-scaffold, business-problem-only scope, is that the checkable facts are
a written document's structure and `checks`-to-`verdict` arithmetic rather
than a filled-in Python script's function calls, and the reference
response is a design document rather than a `solution.py` holding all the
answers. 24/30 (no criterion at 0) is set at the same proportional bar
(80%) as every project since Chapter 5's for the same reason: passing
requires getting every objectively-checkable fact right and showing real,
mechanism-specific reasoning on most of the judgment calls, not restating
this chapter's own worked CorvaneAssist example under new names.
