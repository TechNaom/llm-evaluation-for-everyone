# Chapter 2 Exercises: Metrics That Measure What You Think They Measure

These exercises use a second scenario, deliberately different from the
lesson's Vellichor Publishing House/BlurbCraft hook: **Talus Peak Search
and Rescue**, a fictional volunteer mountain rescue organization. After
every mission, a team lead files an after-action report drafted from raw
radio-log transcripts. **IncidentDraft** is an LLM tool that drafts that
report automatically, for a team lead to review and sign off on before
it's filed with the county emergency management office. Applying the
Metric Selection and Validation Recipe to a fresh scenario is the point —
recalling the lesson's answers by heart won't get you through these.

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
   to five IncidentDraft evaluation failures.
2. **Recipe dependency reasoning** — decide whether one gap makes another
   gap's failure more likely, or genuinely independent.
3. **(Production-gear) Task-shape matching** — decide whether the metric
   currently used on four IncidentDraft sub-tasks actually fits each
   task's shape.
4. **(Production-gear) Correlation arithmetic** — compute the Pearson
   correlation coefficient by hand from five metric-score/human-rating
   pairs.
5. **(Production-gear) Choosing the right first fix** — pick the correct
   next step after discovering a metric scores 0% across the board.
6. **(Production-gear) Task-shape assignment** — name the recommended
   metric family for three fresh task descriptions.
7. **(Production-gear) Concrete validation step** — name a real step
   (action plus statistic) that validates a metric before trusting it.
8. **(Production-gear) Full-recipe completeness check** — confirm all
   five recipe steps were at least considered while working through
   Exercises 1-7, the same completeness gate a real team runs before
   trusting a metric with a rollout decision.

## Checking your work

`score_exercise_*()` functions built into both `starter.py` and
`solution.py` grade your work automatically. Run either file directly to
see a score report. `solution.py` is the fully filled-in reference and
scores a perfect total when run. Your own wording for the open-ended
tasks (Exercise 4's number must match within a small tolerance;
Exercise 7's validation step just needs a real action and a real
statistic named, not exact wording) is checked for substance, not an
exact string match.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise: you
diagnose a fresh scenario yourself first, then review a
plausible-but-flawed AI-generated diagnosis of the same scenario and
catch what it got wrong.
