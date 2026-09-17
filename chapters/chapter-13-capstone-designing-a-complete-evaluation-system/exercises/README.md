# Chapter 13 Exercises: Capstone — Designing a Complete LLM Evaluation System

Scenario for these exercises (deliberately different from the lesson's
Corvane Digital Bank / CorvaneAssist hook):

Thistlewick Regional Utilities is a fictional regional gas-and-electric
utility running UtilityAssist, a customer-support product with two
surfaces: BillingReply (a generation/RAG surface) and OutageAgent (an
agent/tool-use surface). Neither surface has ever been evaluated against
this course's own composed Evaluation System Design Recipe.

Eight tasks total. Three are marked production-gear — implementing
task-type decomposition, a RAG groundedness metric, and an agent
trajectory-match metric — not just concept recall.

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
