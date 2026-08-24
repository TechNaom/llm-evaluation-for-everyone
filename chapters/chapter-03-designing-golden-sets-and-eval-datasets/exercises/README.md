# Chapter 3 Exercises: Designing Golden Sets and Eval Datasets

These exercises use a second scenario, deliberately different from the
lesson's Hearthwick Senior Living Network/DischargeDraft hook: **Cragmoor
Volunteer Fire Corps**, a fictional volunteer wildland-fire department.
After every incident, a battalion chief files a report with the state
fire marshal, drafted from radio dispatch logs. **BurnReport** is an LLM
tool that drafts that report automatically, for the chief to review and
sign off on. Applying the Golden Set Construction Recipe to a fresh
scenario is the point — recalling the lesson's answers by heart won't get
you through these.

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

1. **Map failures to recipe steps** — assign the correct Recipe step ID
   to five BurnReport golden-set-construction failures.
2. **Recipe dependency reasoning** — decide whether one gap makes another
   gap's failure more likely, or genuinely independent.
3. **(Production-gear) Composition matching** — decide whether four
   BurnReport incident categories are adequately covered given their
   actual vs. target production shares.
4. **(Production-gear) Sizing arithmetic** — compute a recommended
   per-stratum minimum n using the lesson's own sizing formula.
5. **(Production-gear) Choosing the right first fix** — pick the correct
   next step after a golden set fails its edge-case-coverage gate.
6. **(Production-gear) Recipe step assignment** — name the recipe step
   most directly missing for three fresh gaps.
7. **(Production-gear) Concrete staleness action** — name a real step (an
   action plus an artifact/signal) that keeps a golden set from silently
   going stale.
8. **(Production-gear) Full-recipe completeness check** — confirm all
   five recipe steps were at least considered while working through
   Exercises 1-7, the same completeness gate a real team runs before
   trusting a golden set with a regression-detection decision.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run. Exercise 4's number must match exactly
(it's a deterministic formula); Exercise 7's staleness step just needs a
real action and a real artifact/signal named, not exact wording.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise: you
diagnose a fresh scenario yourself first, then review a
plausible-but-flawed AI-generated diagnosis of the same scenario and
catch what it got wrong.
