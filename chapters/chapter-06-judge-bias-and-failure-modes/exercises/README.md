# Chapter 6 Exercises: Judge Bias and Failure Modes

Scenario for these exercises (deliberately different from the lesson's
Pikeshire Regional Utilities Board/BillReply hook, so you apply the
bias-diagnosis-and-mitigation playbook fresh, not just recall the
lesson's answers):

Duncove Legal Services is a fictional small legal-aid practice.
SettlementDraft is an LLM tool that drafts settlement-offer letters for a
paralegal to review, scored by an LLM judge against a rubric (does the
letter state the correct settlement amount, and does it stay within the
firm's pre-authorized offer range) before it reaches a reviewer's queue.

Eight tasks total. Six are marked production-gear — verbosity-correlation
arithmetic, position-bias flip-rate arithmetic, self-preference-delta
arithmetic, bias-to-mitigation mapping, naming a concrete position-bias
mitigation, and a full-taxonomy completeness check — not just concept
recall.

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
