# Chapter 6 Extension: Judge Calibration + Bias Mitigation for Yewbridge Regional Health Network's CarePlanDraft

This is the **judge-calibration half** of the course's L2 Assisted
project, applied on top of the golden-set-and-ratings half that shipped
with Chapter 4 (`../README.md`, `../starter.py`, `../solution.py`). Read
that directory in full before starting this one -- this extension does
NOT re-derive the taxonomy, the golden set, or the two-rater data; it
takes them as a given input, exactly the way Chapter 5's own hook took
Pikeshire's golden set and human gold labels as a given.

## Why an "extension" directory, not new files dropped into `project/`

Chapter 4's own `project/` directory is a complete, gradeable, previously
shipped artifact -- `README.md`, `RUBRIC.md`, `starter.py`, `solution.py`,
and `index.html` all describe and grade ONLY the composition-audit-plus-
kappa scope. Editing those files to add judge-calibration scope would
silently change what a learner who already completed Chapter 4's project
sees, and would conflate two different chapters' grading criteria in one
scoring harness. This chapter instead adds a sibling directory,
`chapter6-extension/`, that:

- **imports the exact same fixed data** (`TAXONOMY`, `GOLDEN_SET_COMPOSITION`,
  `RATER_A`, `RATER_B`, `IDS`, `CATEGORIES`) from Chapter 4's own
  `starter.py` by literal copy (not a live import across chapter
  directories, to keep each chapter's own folder self-contained and
  runnable in isolation, matching every other `starter.py` in this
  course) -- so the numbers are provably the same data, not a fresh
  re-invention;
- ships its own `starter.py`, `solution.py`, `README.md` (this file),
  `RUBRIC.md`, and `index.html`, scoped ONLY to the judge-calibration and
  bias-mitigation material Chapter 4's own project explicitly deferred;
- is linked from Chapter 4's project page and this chapter's own lesson,
  so a learner reaches it naturally from either direction.

This is the first project extension in this course's history (see
`quality-audits/chapter-06-audit.md`'s "Project extension mechanism"
section for the full reasoning), and this sibling-directory pattern is
the one future chapters should follow if they ever need to extend an
earlier chapter's project again.

## What you're given (do not edit)

- The exact same 18-item golden set, visit-type taxonomy, and RATER_A/
  RATER_B human ratings Chapter 4's project used.
- `HUMAN_GOLD`, a single per-item ground-truth score derived
  deterministically from RATER_A and RATER_B: the rounded mean of the two
  raters for every item except YB-109 (the one item Chapter 4's own
  adjudication process flagged for a 2+ point gap), which uses the
  adjudicated resolution value of 3 (the documented midpoint between
  Priya's 2 and Wes's 4) -- exactly the adjudication outcome Chapter 4's
  own recipe would produce, not a fresh invented number.
- A rubric-grounded CarePlanDraft judge prompt (`CAREPLAN_RUBRIC_SYSTEM`)
  covering diagnosis accuracy and follow-up completeness, already
  designed following Chapter 5's own J1 discipline.
- Real, live-captured judge scores for a 6-item sub-sample of the golden
  set (`JUDGE_SAMPLE_SCORES`) -- captured this session against
  `llama3.2:latest`, not invented -- plus a real, live-captured verbosity
  probe (`VERBOSITY_PROBE`) on one additional CarePlanDraft item, pairing
  a short and a heavily padded summary of identical clinical content.

## The task

1. **J3 validation** (Chapter 5 discipline) -- implement `pearson_r` and
   compute it between `JUDGE_SAMPLE_SCORES` and the matching `HUMAN_GOLD`
   entries for the 6 sampled items.
2. **Verbosity-bias check** (this chapter's discipline) -- using
   `VERBOSITY_PROBE`'s real short/long scores, decide whether this single
   real probe shows a verbosity-bias signal on CarePlanDraft (same
   direction as this chapter's own Pikeshire finding) or not.
3. **Mitigation selection** -- for each of the four bias categories this
   chapter covers (verbosity, position, self-preference, leniency-drift),
   select the ONE concrete mitigation from this chapter's own playbook
   that applies most directly to CarePlanDraft's specific deployment
   shape (single-item scoring, no pairwise comparisons currently used,
   judge and drafting model are the same local model, currently run in
   ad hoc single calls not a shared session).
4. **Combined readiness memo** -- in your own words, using SPECIFIC
   numbers from your own TODOs above AND Chapter 4's own project findings
   (the composition gaps, the kappa = 0.575 moderate agreement), state
   honestly whether CarePlanDraft's judge is ready for production use,
   and name every concrete gap still blocking that.

## How to run it

```bash
python3 starter.py
```

TODOs 1-3 are deterministic and graded exactly. TODO 4 (the combined
readiness memo) is graded structurally, not against one exact wording.

## Files

- `starter.py` -- the extension scaffold (imported fixed data, real
  captured judge output, your TODOs, and the scoring harness).
- `solution.py` -- one complete, valid reference solution.
- `RUBRIC.md` -- the grading criteria.
- `index.html` -- the styled extension page (same content as this file,
  for browser reading).
