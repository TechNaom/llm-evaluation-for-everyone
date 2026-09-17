# Chapter 11 Project (Module 5 Applied Lab): Wickfield IT Services' HelpDeskPilot

Build an agent-trajectory eval — per `docs/curriculum/CURRICULUM_MAP.md`'s
own Module 5 lab description for this chapter. This is a single-chapter
applied deliverable, distinct from the course's numbered L1-L4 ladder
projects (L1 after Ch. 2, L2 after Ch. 4/6, L3 after Ch. 8, L4 the Ch. 13
capstone — none of which land in Module 5).

## The scenario

Wickfield IT Services is a fictional corporate IT support provider.
**HelpDeskPilot** handles employee tickets — password resets, access
grants, and hardware escalations — by calling tools:
`verify_identity`, `look_up_ticket`, `reset_password`, `grant_access`, and
`escalate_to_human`.

You are handed real, fixed pilot data — 10 tickets, each with an actual
trajectory HelpDeskPilot really produced and a gold (reference) trajectory
— and asked to implement this chapter's own toolkit yourself: per-step
trajectory classification (right tool, right arguments), a
dependency/order-violation checker (identity must be verified before any
password reset or access grant — a real security requirement, not just a
process nicety), a ground-truth task-completion check, a combined
Agent-Trajectory Eval gate, and an open-ended launch decision memo.

## How to run this

```bash
python3 starter.py
```

Fill in every `# TODO`, then run this file to see your score. Compare
against `solution.py`, which scores a perfect total, and self-grade your
own launch decision memo's judgment quality against `RUBRIC.md`.

## Files

- `starter.py` — the fixed pilot data, given helper functions
  (`align_by_tool_name`, `args_match_score`), TODOs, and scoring harness.
- `solution.py` — one complete, valid reference solution.
- `RUBRIC.md` — a 5-criterion rubric for self-grading the open-ended
  launch decision memo (TODO 5) beyond what the automated score checks.
- `index.html` — the styled project page (same content, for browser
  reading).
