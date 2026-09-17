# Chapter 11 Exercises: Evaluating Agents and Tool-Use

Scenario for these exercises (deliberately different from the lesson's
Stormridge Outdoor Gear Co./OrderPilot hook):

Millstone Regional Hospital Network is a fictional regional hospital
network. ApptPilot is an agent that handles patient appointment-scheduling
requests by calling tools: `look_up_patient`, `check_provider_availability`,
`book_appointment`, `cancel_appointment`, and `escalate_to_human`.

Eight tasks total. Three are marked production-gear — implementing a
single-call tool-match classifier (right tool vs. right arguments), a
dependency/order-violation checker, and a ground-truth task-completion
check compared against a naive proxy — not just concept recall.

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
