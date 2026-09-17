# Chapter 10 Exercises: Evaluating Generation, RAG, and Multi-Turn Systems

Scenario for these exercises (deliberately different from the lesson's
Mossvale Regional Library Network/StackFinder hook):

Larkhaven Community College is a fictional two-year community college.
CourseAdvisor is an LLM tool that answers student questions about
prerequisites, deadlines, credit limits, and transfer policy by retrieving
passages from the college catalog and generating an answer.

Eight tasks total. Five are marked production-gear — implementing
faithfulness scoring (claim decomposition + overlap check), relevance
scoring, multi-turn slot-consistency checking, naming a concrete
faithfulness-check action, and a full-taxonomy completeness check — not
just concept recall.

## How to run these

```bash
python3 starter.py
```

Fill in every `# TODO`, then run this file to see your score. Compare
against `solution.py`, which scores a perfect total.

## Files

- `starter.py` — the exercises and scoring harness.
- `solution.py` — one complete, valid reference solution.
- `index.html` — the styled exercises page (same content, for browser
  reading).
- `ai-paired.html` — a fresh scenario, worked solo first, then critiqued
  against a plausible-but-flawed AI diagnosis.
