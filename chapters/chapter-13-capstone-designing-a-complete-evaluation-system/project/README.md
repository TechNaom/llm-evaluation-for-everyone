# Chapter 13 Project: Corranmoor Health Network's CarePath Evaluation System Design

This is the course's Level 4 "Architecture Challenge" — the final project
of the course, and the L4 tier the curriculum map has been building toward
since Chapter 1's L1 project. Chapters 1-12 each gave you either fixture
data with TODOs (L1-L3) or a worked example to reuse. This project gives
you a **business problem only, no scaffold, no provided pipeline** — the
same shape a real evaluation-system architecture review actually arrives
in.

## The business problem

Corranmoor Health Network is a fictional health network running
**CarePath**, a patient-facing product with two components:

- **CarePath Answers** — a RAG surface. Patients ask care-navigation
  questions and CarePath Answers retrieves from the network's
  benefits/policy knowledge base and drafts an answer.
- **CarePath Scheduler** — an agent/tool-use surface. Based on the
  conversation, CarePath Scheduler calls internal tools to book a
  specialist referral, reschedule an appointment, or escalate to a human
  care coordinator.

Both components will be evaluated by the same small Corranmoor evaluation
team.

## What you produce

A complete design document, using `DESIGN_DOCUMENT_TEMPLATE.md` as your
starting structure, covering **both** components:

1. For each component, all 8 steps of this course's own Evaluation System
   Design Recipe (task-type decomposition, golden-set design, metric
   validity, human baseline, judge validation and bias mitigation,
   statistical rigor, task-type metric, infrastructure), named specifically
   against CarePath's own scenario, not generic best practices.
2. For each component, a `checks` dict recording an honest current state
   (not all `True` — a real capstone names real gaps) and a `verdict`
   ("PASS" or "HOLD") that follows arithmetically from those checks.
3. A cross-component synthesis: why the two components need genuinely
   different task-type metrics, what would change each component's
   evaluation design in the future, and one real shared-infrastructure
   risk from having both evaluated by the same small team.

## Why this artifact shape, not a `starter.py`

A business problem with no provided pipeline and no scaffold has no
fixture data for a Python script to grade against — the actual deliverable
is closer to a real architecture-decision-record-style document than a
filled-in exercise file, the same reasoning this course's own sibling
capstone (`ai-engineering-for-everyone`'s Chapter 13) used for its own L4
project. This project still includes real, objectively-checkable logic
(the `checks`-to-`verdict` arithmetic, checked mechanically by
`self_check.py` using this chapter's own `system_readiness_gate()` logic,
reused directly), but the rest — the reasoning behind each design
decision — is graded qualitatively, against `RUBRIC.md`, the same way a
real architecture review would be.

## How to do this project

1. Copy `DESIGN_DOCUMENT_TEMPLATE.md` to your own file (e.g.
   `my_design_document.md`) and fill in every section for both
   components. Keep the ```` ```python ```` code blocks' structure exactly
   as given — `self_check.py` parses them directly.
2. Run the structural self-check against your own file:

   ```bash
   python3 self_check.py my_design_document.md
   ```

   This confirms every required section is present and that your declared
   `checks`/`verdict` are internally consistent — it does not grade your
   prose.
3. Compare your document against
   `solution/SOLUTION_DESIGN_DOCUMENT.md` — not to match its exact
   wording, but to check whether your reasoning names real, specific
   mechanisms from Chapters 1-12 the way the reference does.
4. Self-grade against `RUBRIC.md`.

## Files

- `DESIGN_DOCUMENT_TEMPLATE.md` — the business problem's required document
  structure, with TODOs.
- `self_check.py` — the structural self-check (section-presence and
  checks-to-verdict arithmetic only).
- `solution.py` — runs `self_check.py` against the reference document and
  confirms it passes.
- `solution/SOLUTION_DESIGN_DOCUMENT.md` — one complete, valid reference
  response.
- `RUBRIC.md` — the qualitative grading criteria.
- `index.html` — the styled project page (same content as this file, for
  browser reading).
