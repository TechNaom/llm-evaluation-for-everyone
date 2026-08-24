# Chapter 1 Exercises: Why Evaluation Is Its Own Discipline

These exercises use a second scenario, deliberately different from the
lesson's Corvasse Claims Group/ClaimBrief hook: **Palmetto Utility
Co-op**, a fictional regional electric utility. Its outage-response
team writes a short incident report for every power outage.
**OutageBrief** is an LLM tool that drafts that report automatically
from raw field-crew notes, for a human dispatcher to review and approve
before it's filed. Applying the Metric Validity Checklist to a fresh
scenario is the point — recalling the lesson's answers by heart won't
get you through these.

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

1. **Map failures to checklist questions** — assign the correct
   checklist question ID to five OutageBrief evaluation failures.
2. **Checklist dependency reasoning** — decide whether one gap makes
   another gap's failure more likely.
3. **(Production-gear) Evaluate which metrics are actually valid** —
   given four candidate metrics, decide which ones are genuinely valid
   for measuring factual faithfulness specifically.
4. **(Production-gear) Kappa arithmetic** — compute observed agreement,
   expected (chance) agreement, and Cohen's kappa by hand from raw
   counts.
5. **(Production-gear) Choosing the right first fix** — pick the
   correct next step after discovering a metric is nearly useless.
6. **(Production-gear) Dataset design gap** — pick the change that
   closes a missing-adversarial-coverage gap specifically.
7. **(Production-gear) Concrete validation step** — name a real step
   (action plus statistic) that validates a metric before trusting it.
8. **(Production-gear) Full-checklist completeness check** — confirm
   all five checklist questions were at least considered while working
   through Exercises 1-7, the same completeness gate a real team runs
   before trusting a metric with a rollout decision.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly
to see a score report. `solution.py` is the fully filled-in reference
and scores a perfect total when run. Your own wording for the
open-ended tasks (Exercise 4's numbers must match within a small
tolerance; Exercise 7's validation step just needs a real action and a
real statistic named, not exact wording) is checked for substance, not
an exact string match.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise: you
diagnose a fresh scenario yourself first, then review a plausible-but-
flawed AI-generated diagnosis of the same scenario and catch what it
got wrong.
