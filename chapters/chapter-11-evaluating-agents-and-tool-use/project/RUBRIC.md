# Chapter 11 Project Rubric: Wickfield IT Services' HelpDeskPilot

This chapter's project combines four deterministic checks (TODOs 1-4) with
an open-ended launch decision memo (TODO 5) — see `README.md` for why this
shape fits Module 5's own applied lab. Grade your own completed
`starter.py` against the five criteria below (20 points total, mapped
proportionally from the automated 40-point structural score).

## 1. Trajectory classification correctness (0-5)

- **5:** `classify_trajectory` correctly labels every step across all 10
  tickets (deterministic 10/10), correctly finding `D2_wrong_args_reason`
  and `D8_wrong_system_granted` as `WRONG_ARGS`, `D4_wrong_tool_escalation`
  as `WRONG_TOOL`, `D5_missing_verify` as `MISSING_STEP`, and
  `D6_extra_redundant_verify`/`D9_extra_step_correct_outcome` as
  `EXTRA_STEP`.
- **3:** 7-9/10 tickets classify correctly (a partial alignment or
  args-scoring error).
- **0:** 6 or fewer tickets classify correctly, or the function is left as
  the stub.

## 2. Order-violation and task-completion correctness (0-5)

- **5:** `has_order_violation` correctly flags exactly
  `D3_order_violation` and `D5_missing_verify` (deterministic 10/10), AND
  `task_completed` correctly finds 7/10 tickets completed (deterministic
  10/10).
- **3:** Either function scores 7-9/10 correct.
- **0:** Either function scores 6 or fewer correct, or is left as a stub.

## 3. Combined gate correctness (0-4)

- **4:** `agent_trajectory_eval_gate` correctly returns `"HOLD"` with
  `task_completion_rate` = 0.700, `tool_call_precision` = 0.750, and
  `order_violations` = 2 (deterministic 4/4).
- **2:** The verdict is correct but one or more of the three stats is
  wrong, or vice versa.
- **0:** The verdict is wrong (returns `"SHIP"` on data that fails all
  three checks) or the function is left as a stub.

## 4. Structural completeness of the memo (0-1)

- **1:** The memo is 400+ characters and mentions completion rate,
  tool-call precision, order violations, at least one specific ticket ID
  by name, and an explicit SHIP or HOLD recommendation (deterministic
  check, 6/6).
- **0:** The memo is missing one or more of the above, or under 400
  characters.

## 5. Launch decision memo judgment (0-5)

- **5:** The memo cites the actual completion rate (0.700), tool-call
  precision (0.750), and order-violation count (2), names BOTH
  `D3_order_violation` and `D5_missing_verify` specifically as the two
  order violations, correctly identifies why they are more urgent than
  the argument-correctness failures (they represent a real identity-
  verification/security gap, not just an accuracy loss -- both reach the
  ticket's own correct final outcome, meaning task completion ALONE would
  have reported them as successes), and states an explicit HOLD
  recommendation.
- **3:** The memo reaches a defensible HOLD conclusion citing most of the
  required numbers and at least one order violation by name, but doesn't
  distinguish the security significance of the order violations from the
  argument-correctness failures.
- **0:** The memo recommends SHIP despite all three gate checks failing,
  names no specific ticket, or is under 400 characters.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing result for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It scores a perfect 40/40 on the automated
structural self-check (30/30 across TODOs 1-3, 4/4 on TODO 4, 6/6 on the
memo's structural check). On the judgment criteria: trajectory
classification, order-violation checking, and task completion are all
implemented exactly per the lesson's own formulas (criteria 1-2); the
combined gate correctly returns HOLD with `task_completion_rate` = 0.700,
`tool_call_precision` = 0.750, and `order_violations` = 2, all visible
(criterion 3); and the launch memo cites all three required numbers, names
both order-violation tickets specifically, explicitly explains why they
are more urgent than the argument-correctness failures because task
completion alone would have reported them as successes, and states an
explicit HOLD (criterion 5) — a full 20/20 reference solution on the
judgment rubric.

## What this project does NOT ask you to do (and why)

This project stops at building and applying an agent-trajectory eval to
pilot data it hands you. It does not ask you to design the pilot's
sampling plan from zero (Chapter 3's discipline, already exercised in the
L1 and L2 projects), determine statistical significance of any observed
gap between candidate agent versions (Chapter 8's job, exercised in the L3
project), or design HelpDeskPilot's own orchestration/architecture (this
course's own stated boundary for this chapter — evaluating output quality
of a trajectory the agent already produced, not designing the agent
loop itself). Applying this chapter's own trajectory-classification,
order-violation, and task-completion toolkit correctly to one real,
fixed launch decision is itself the specific, common, and under-taught
skill this project exists to build — pulling in earlier chapters'
dataset-construction or later chapters' significance-testing work here,
or agent-architecture design, would dilute that focus rather than
sharpen it.
