# Chapter 10 Project (Module 5 Applied Lab): Redmere Home Appliance Company's ManualAssist

Build a RAG-answer faithfulness/groundedness eval — per
`docs/curriculum/CURRICULUM_MAP.md`'s own Module 5 lab description for this
chapter. This is a single-chapter applied deliverable, distinct from the
course's numbered L1-L4 ladder projects (L1 after Ch. 2, L2 after Ch. 4/6,
L3 after Ch. 8, L4 the Ch. 13 capstone — none of which land in Module 5).

## The scenario

Redmere Home Appliance Company is a fictional home-appliance manufacturer.
**ManualAssist** retrieves passages from product manuals and generates
answers to customer questions about warranty terms, maintenance schedules,
error codes, and return policy.

You are handed real, fixed pilot data — 10 retrieved-context/question/answer
triples — and asked to implement Chapter 10's own toolkit yourself: claim
decomposition, faithfulness scoring, relevance scoring, a combined per-item
quality report, a combined SHIP/HOLD gate, and an open-ended launch
decision memo.

## How to run this

```bash
python3 starter.py
```

Fill in every `# TODO`, then run this file to see your score. Compare
against `solution.py`, which scores a perfect total, and self-grade your
own launch decision memo's judgment quality against `RUBRIC.md`.

## Files

- `starter.py` — the fixed pilot data, TODOs, and scoring harness.
- `solution.py` — one complete, valid reference solution.
- `RUBRIC.md` — a 5-criterion rubric for self-grading the open-ended
  launch decision memo (TODO 5) beyond what the automated score checks.
- `index.html` — the styled project page (same content, for browser
  reading).
