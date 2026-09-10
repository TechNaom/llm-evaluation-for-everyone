# Chapter 8 Project (L3 Independent): Stonecombe Department of Public Works' ServiceDeskDraft, Prompt A vs. Prompt B Across Three Task Types

This is the course's third project — the **L3 Independent** project (per
the curriculum map's project ladder: "run a statistically rigorous
comparison of two prompt/model candidates across multiple task types, no
scaffold"). It ships after Chapter 8 because it needs both halves of
Module 4: Chapter 7's sample-size and confidence-interval discipline, and
Chapter 8's significance-testing toolkit (paired vs. unpaired design, the
paired permutation test, the paired t-test, McNemar's test, effect size,
and the multiple-comparisons trap).

## Why "no scaffold," specifically

The L1 project (Chapter 1) handed you nothing but a scenario and asked you
to diagnose it from scratch. The L2 project (Chapters 4/6) handed you real
pre-built data and asked you to audit it using functions you had to
implement. This project goes one step further: it hands you real
fixed-seed pilot data and the handful of helper functions Chapters 1-7
already taught (`mean_`, `variance_and_se`, `proportion_min_n`, a T-table)
— but **none of Chapter 8's own tools are pre-built**. You write
`paired_t_test`, `permutation_test_paired`, `mcnemar_test`, and Cohen's
`dz` yourself, and you make every design decision this course has been
building toward: which test applies to which task type, whether the
sample sizes are even adequate to answer the question, how to correct for
testing three task types against the same two candidates, and — the part
no formula answers for you — what to actually ship.

## The task

Stonecombe Department of Public Works is deciding between **Prompt A**
(the current default) and **Prompt B** (a candidate revision tuned for
stricter structured extraction) for its ServiceDeskDraft assistant. A
two-week pilot ran the same resident requests through both prompts across
three task types in the same pipeline — classification-style routing
(binary correct/incorrect), field extraction (a continuous 0-5 rubric
score), and reply generation (binary pass/fail against a quality bar) —
and `starter.py` gives you that already-collected, fixed-seed simulated
pilot data. Your job:

1. **Design** — for each task type, decide which family of paired test
   applies (continuous vs. binary) and implement it.
2. **Size** — for each task, decide whether the pilot's sample size is
   actually large enough to resolve a stated minimum meaningful gap, using
   Chapter 7's margin-of-error inversion.
3. **Test** — compute a paired t-test and paired permutation test for the
   continuous task, McNemar's test for both binary tasks, and Cohen's
   `dz` effect size for the continuous task's result.
4. **Correct** — this project deliberately tests three task types against
   the same two candidates, which is exactly the multiple-comparisons trap
   Chapter 8 named. Apply a Bonferroni correction and decide which
   result(s) actually survive it.
5. **Decide** — write a ship decision that separates statistical
   significance from practical significance, distinguishes "no difference"
   from "underpowered to tell," and does not ship a blanket prompt swap on
   the strength of a single task's win.

## Why this data is simulated, disclosed honestly

Whether a measured gap between two candidates is real is exactly as
teachable on realistic, disclosed, fixed-seed simulated paired data as on
a live model capture — the same judgment call Chapters 7 and 8 each made
and disclosed for their own lesson data. Ollama was checked fresh for this
project's build session; the pilot data below is simulated, not a live
capture, and is never presented as anything else. Every random draw uses a
fixed, disclosed seed (101, 202, 303 for the three tasks' pilot data; 2026
for every permutation test), so the whole project is exactly reproducible.

## How to run it

```bash
python3 starter.py
```

TODOs 1-7 are deterministic and graded exactly against a reference
implementation. TODO 8 (the ship decision) is graded structurally (does it
cite the specific numbers your own TODOs found, does it separate
statistical from practical significance, does it correctly distinguish
underpowered tasks from genuinely-no-difference ones) — not against one
exact wording. Compare your ship decision's actual judgment quality
against `solution.py` and self-grade against `RUBRIC.md`.

## How to check your work for real

1. Run `python3 starter.py` until TODOs 1-7 pass exactly and TODO 8 scores
   at least 5/7 structurally.
2. Compare your ship decision against `solution.py`'s — not to match its
   wording, but to check whether you reached the same category of
   conclusion: one task's result is both statistically and practically
   significant after correction, the other two are underpowered rather
   than confirmed-null, and a single win does not justify an all-tasks
   swap.
3. Self-grade against `RUBRIC.md`.

## Files

- `starter.py` — the scenario, the fixed-seed pilot data, every TODO, and
  the scoring harness.
- `solution.py` — one complete, valid reference solution.
- `RUBRIC.md` — the grading criteria.
- `index.html` — the styled project page (same content as this file, for
  browser reading).
