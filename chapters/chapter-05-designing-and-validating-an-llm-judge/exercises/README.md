# Chapter 5 Exercises: Designing and Validating an LLM Judge

These exercises use a second scenario, deliberately different from the
lesson's Pikeshire Regional Utilities Board/BillReply hook: **Halden
University Financial Aid Office**, a fictional public university's
financial aid office. **AppealDraft** drafts responses to student
financial-aid appeal letters for an aid officer to review, and an LLM
judge scores each draft against the office's appeal-response rubric
before it reaches a reviewer's queue. Applying the Judge Validation
Recipe to a fresh scenario is the point -- recalling the lesson's answers
by heart won't get you through these.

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
   to five AppealDraft judge-process failures.
2. **Recipe dependency reasoning** -- decide whether one gap makes
   another gap's failure more likely, or genuinely independent.
3. **(Production-gear) Pearson r arithmetic** -- implement the Pearson
   correlation formula this course has used since Chapter 2 and compute
   it for a fresh judge-vs-human score pair.
4. **(Production-gear) Weighted kappa arithmetic** -- implement Chapter
   4's linear-weighted Cohen's kappa formula and compute it on a fresh
   judge-vs-human confusion matrix.
5. **(Production-gear) Self-consistency threshold decision** -- decide,
   for five items each scored three times by the same judge, which
   items show unacceptable score variance.
6. **(Production-gear) Recipe step assignment** -- name the recipe step
   most directly missing for three fresh gaps.
7. **(Production-gear) Concrete re-validation action** -- name a real
   step (an action plus a cadence/trigger) that keeps a judge from
   silently drifting out of agreement with human raters.
8. **(Production-gear) Full-recipe completeness check** -- confirm all
   five recipe steps were at least considered while working through
   Exercises 1-7, the same completeness gate a real team runs before
   trusting an LLM judge as a substitute for human ratings.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run. Exercises 3 and 4's numbers must match
exactly (deterministic formulas); Exercise 7's re-validation step just
needs a real action and a real cadence/trigger named, not exact wording.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise: you
diagnose a fresh scenario yourself first, then review a
plausible-but-flawed AI-generated diagnosis of the same scenario and
catch what it got wrong.
