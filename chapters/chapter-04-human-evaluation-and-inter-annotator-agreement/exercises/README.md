# Chapter 4 Exercises: Human Evaluation and Inter-Annotator Agreement

These exercises use a second scenario, deliberately different from the
lesson's Sedgemoor Legal Aid Collective/PlainNotice hook: **Cresthaven
Transit Authority**, a fictional public bus transit agency. When a rider
files a complaint (delay, safety, accessibility, lost-item), a supervisor
reviews an LLM-drafted response before it goes out. **RiderReply** drafts
that response. Applying the Human Evaluation Recipe to a fresh scenario is
the point -- recalling the lesson's answers by heart won't get you through
these.

## How to run

You'll need Python 3 installed. Check with:

```bash
python3 --version
```

Then run the starter file:

```bash
python3 starter.py
```

It prints a score report. Fill in each `# TODO`, re-run, and watch your
score climb toward the total.

## The eight tasks

1. **Map failures to recipe steps** -- assign the correct Recipe step ID
   to five RiderReply rating-process failures.
2. **Recipe dependency reasoning** -- decide whether one gap makes another
   gap's failure more likely, or genuinely independent.
3. **(Production-gear) Kappa arithmetic** -- implement the general
   multiclass Cohen's kappa formula from the lesson and compute it on a
   fresh two-rater confusion matrix.
4. **(Production-gear) Weighted vs. unweighted reasoning** -- decide which
   of two disagreement patterns would show the bigger gap between
   unweighted and weighted kappa.
5. **(Production-gear) Adjudication threshold decision** -- decide, for
   five rater-pair scores, which items should be routed to adjudication
   under a defined threshold.
6. **(Production-gear) Recipe step assignment** -- name the recipe step
   most directly missing for three fresh gaps.
7. **(Production-gear) Concrete re-calibration action** -- name a real
   step (an action plus a cadence/trigger) that keeps a rating process
   from silently drifting.
8. **(Production-gear) Full-recipe completeness check** -- confirm all
   five recipe steps were at least considered while working through
   Exercises 1-7, the same completeness gate a real team runs before
   trusting a set of human ratings as ground truth.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run. Exercise 3's kappa value must match
exactly (it's a deterministic formula); Exercise 7's re-calibration step
just needs a real action and a real cadence/trigger named, not exact
wording.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise: you
diagnose a fresh scenario yourself first, then review a
plausible-but-flawed AI-generated diagnosis of the same scenario and
catch what it got wrong.
