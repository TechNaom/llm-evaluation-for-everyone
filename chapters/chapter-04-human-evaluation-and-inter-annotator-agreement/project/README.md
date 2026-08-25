# Chapter 4 Project (L2 Assisted, partial scaffold): Golden Set + Human Ratings for Yewbridge Regional Health Network's CarePlanDraft

This is the course's second project — the **L2 Assisted** project (per the
curriculum map's project ladder: "build a golden set and a calibrated
LLM judge for a provided pipeline, partial scaffold"). It ships across
two chapters, not one: **this chapter ships the golden-set-and-human-
ratings half**, and Chapter 6 (Judge Bias and Failure Modes, the end of
Module 3's LLM-as-Judge material) adds the judge-calibration half on top
of exactly what you build here.

## Why it ships here, not Chapter 3 or Chapter 5

Chapter 3's own audit explicitly deferred the L2 project (see
`quality-audits/chapter-03-audit.md`'s "Project-timing decision"):
Chapter 3 alone only supplies dataset-construction discipline, not the
human-rating discipline a defensible golden set also needs. This chapter
supplies that second half — a real rubric, real calibration, a real
computed Cohen's kappa, and a real adjudication process — so this is the
first point in the course where both halves of "a golden set with
trustworthy ground truth" exist together. Waiting until Chapter 5 or 6
would either duplicate this chapter's own exercises in miniature or ship
a project whose scaffold sits unused for two more chapters.

## "Partial scaffold," specifically

Unlike the Chapter 1 project (L1 Guided — fully from-scratch diagnosis,
no pre-built data) or a future L3 project (no scaffold at all, per the
curriculum map), this project hands you real, pre-built structure in
`starter.py` that you must NOT edit: a visit-type taxonomy with target
shares, an already-assembled 18-item golden set counted by category, and
two charge nurses' already-collected, real two-rater scores on all 18
items. Your job is not to build any of that from zero — it's to **audit**
what's already there using both disciplines this course has taught so
far, and produce an honest readiness assessment. Chapter 6 will later
extend this exact scaffold with an LLM judge calibrated against the
ground truth you help establish here — which is also exactly why this
project explicitly does NOT ask you to build or call an LLM judge at all
yet.

## The task

1. **Composition audit** (Chapter 3 discipline) — for each of the four
   visit-type categories, decide whether the golden set's actual
   representation adequately covers its production target share, using
   the same rule Chapter 3's own recipe used.
2. **Kappa computation** (Chapter 4 discipline) — implement general
   multiclass Cohen's kappa and compute it for real on the two nurses'
   18-item ratings.
3. **Adjudication** (Chapter 4 discipline) — apply the same `|a - b| >= 2`
   threshold rule the lesson used to identify which item(s), if any,
   need independent adjudication rather than a silent average.
4. **Readiness memo** — in your own words, using the SPECIFIC numbers
   from your own audit above, state honestly whether this golden set and
   its ground truth are ready to hand to Chapter 6 as an LLM judge's
   calibration target, and name every concrete gap still blocking that.

## How to run it

```bash
python3 starter.py
```

TODOs 1-3 are deterministic and graded exactly. TODO 4 (the readiness
memo) is graded structurally (length, and whether it names the specific
gaps and numbers your own audit found) — not against one exact wording.
Compare your memo's actual judgment quality against `solution.py` and
self-grade against `RUBRIC.md`.

## How to check your work for real

1. Run `python3 starter.py` until TODOs 1-3 pass exactly and TODO 4
   scores at least 3/4 structurally.
2. Compare your readiness memo against `solution.py`'s — not to match
   its wording, but to check whether you named the same category of
   gaps (a missing-entirely stratum, an under-floor stratum, a
   moderate-not-substantial kappa, and the missing re-calibration
   cadence).
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the partial scaffold (taxonomy, golden-set composition,
  real two-rater data), your TODOs, and the scoring harness.
- `solution.py` — one complete, valid reference solution.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file,
  for browser reading).
