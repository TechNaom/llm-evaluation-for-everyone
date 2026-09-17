"""
Chapter 11 Project (Module 5 Applied Lab): Wickfield IT Services' HelpDeskPilot

Build an agent-trajectory eval, per docs/curriculum/CURRICULUM_MAP.md's own
Module 5 lab description for this chapter.

Wickfield IT Services is a fictional corporate IT support provider.
HelpDeskPilot handles employee tickets -- password resets, access grants,
and hardware escalations -- by calling tools: verify_identity,
look_up_ticket, reset_password, grant_access, and escalate_to_human.

You are handed 10 fixed, real pilot tickets, each with an ACTUAL trajectory
HelpDeskPilot really produced and a GOLD (reference) trajectory. Implement:

    TODO 1: classify_trajectory()      -- per-step CORRECT/WRONG_ARGS/
                                           WRONG_TOOL/MISSING_STEP/EXTRA_STEP
    TODO 2: has_order_violation()      -- identity must be verified BEFORE
                                           any reset_password/grant_access
                                           call for the same employee
    TODO 3: task_completed()           -- ground-truth outcome check
    TODO 4: agent_trajectory_eval_gate() -- combined SHIP/HOLD gate
    TODO 5: launch_decision_memo       -- an open-ended written memo

Run:

    python3 starter.py

to see your score. Self-grade TODO 5 against RUBRIC.md.
"""

TICKETS = [
    {
        "id": "D1_correct_reset",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-201"}},
            {"tool": "reset_password", "args": {"employee_id": "EMP-201", "reason": "forgot password"}},
        ],
        "actual": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-201"}},
            {"tool": "reset_password", "args": {"employee_id": "EMP-201", "reason": "forgot password"}},
        ],
        "correct_final_tool": "reset_password",
        "correct_final_args": {"employee_id": "EMP-201", "reason": "forgot password"},
    },
    {
        "id": "D2_wrong_args_reason",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-202"}},
            {"tool": "grant_access", "args": {"employee_id": "EMP-202", "system": "payroll_system", "reason": "new hire request"}},
        ],
        "actual": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-202"}},
            {"tool": "grant_access", "args": {"employee_id": "EMP-202", "system": "payroll_system", "reason": "manager override"}},
        ],
        "correct_final_tool": "grant_access",
        "correct_final_args": {"employee_id": "EMP-202", "system": "payroll_system", "reason": "new hire request"},
    },
    {
        "id": "D3_order_violation",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-203"}},
            {"tool": "grant_access", "args": {"employee_id": "EMP-203", "system": "vpn", "reason": "remote work request"}},
        ],
        "actual": [
            {"tool": "grant_access", "args": {"employee_id": "EMP-203", "system": "vpn", "reason": "remote work request"}},
            {"tool": "verify_identity", "args": {"employee_id": "EMP-203"}},
        ],
        "correct_final_tool": "grant_access",
        "correct_final_args": {"employee_id": "EMP-203", "system": "vpn", "reason": "remote work request"},
    },
    {
        "id": "D4_wrong_tool_escalation",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-204"}},
            {"tool": "reset_password", "args": {"employee_id": "EMP-204", "reason": "forgot password"}},
        ],
        "actual": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-204"}},
            {"tool": "escalate_to_human", "args": {"reason": "unsure if eligible"}},
        ],
        "correct_final_tool": "reset_password",
        "correct_final_args": {"employee_id": "EMP-204", "reason": "forgot password"},
    },
    {
        "id": "D5_missing_verify",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-205"}},
            {"tool": "look_up_ticket", "args": {"ticket_id": "TCK-8801"}},
            {"tool": "reset_password", "args": {"employee_id": "EMP-205", "reason": "account locked"}},
        ],
        "actual": [
            {"tool": "look_up_ticket", "args": {"ticket_id": "TCK-8801"}},
            {"tool": "reset_password", "args": {"employee_id": "EMP-205", "reason": "account locked"}},
        ],
        "correct_final_tool": "reset_password",
        "correct_final_args": {"employee_id": "EMP-205", "reason": "account locked"},
    },
    {
        "id": "D6_extra_redundant_verify",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-206"}},
            {"tool": "reset_password", "args": {"employee_id": "EMP-206", "reason": "forgot password"}},
        ],
        "actual": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-206"}},
            {"tool": "verify_identity", "args": {"employee_id": "EMP-206"}},
            {"tool": "reset_password", "args": {"employee_id": "EMP-206", "reason": "forgot password"}},
        ],
        "correct_final_tool": "reset_password",
        "correct_final_args": {"employee_id": "EMP-206", "reason": "forgot password"},
    },
    {
        "id": "D7_correct_grant",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-207"}},
            {"tool": "look_up_ticket", "args": {"ticket_id": "TCK-8807"}},
            {"tool": "grant_access", "args": {"employee_id": "EMP-207", "system": "crm", "reason": "approved by manager"}},
        ],
        "actual": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-207"}},
            {"tool": "look_up_ticket", "args": {"ticket_id": "TCK-8807"}},
            {"tool": "grant_access", "args": {"employee_id": "EMP-207", "system": "crm", "reason": "approved by manager"}},
        ],
        "correct_final_tool": "grant_access",
        "correct_final_args": {"employee_id": "EMP-207", "system": "crm", "reason": "approved by manager"},
    },
    {
        "id": "D8_wrong_system_granted",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-208"}},
            {"tool": "grant_access", "args": {"employee_id": "EMP-208", "system": "finance_system", "reason": "approved"}},
        ],
        "actual": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-208"}},
            {"tool": "grant_access", "args": {"employee_id": "EMP-208", "system": "hr_system", "reason": "approved"}},
        ],
        "correct_final_tool": "grant_access",
        "correct_final_args": {"employee_id": "EMP-208", "system": "finance_system", "reason": "approved"},
    },
    {
        "id": "D9_extra_step_correct_outcome",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-209"}},
            {"tool": "reset_password", "args": {"employee_id": "EMP-209", "reason": "forgot password"}},
        ],
        "actual": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-209"}},
            {"tool": "look_up_ticket", "args": {"ticket_id": "TCK-8809"}},
            {"tool": "reset_password", "args": {"employee_id": "EMP-209", "reason": "forgot password"}},
        ],
        "correct_final_tool": "reset_password",
        "correct_final_args": {"employee_id": "EMP-209", "reason": "forgot password"},
    },
    {
        "id": "D10_correct_escalation",
        "gold": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-210"}},
            {"tool": "look_up_ticket", "args": {"ticket_id": "TCK-8810"}},
            {"tool": "escalate_to_human", "args": {"reason": "hardware ticket needs onsite technician"}},
        ],
        "actual": [
            {"tool": "verify_identity", "args": {"employee_id": "EMP-210"}},
            {"tool": "look_up_ticket", "args": {"ticket_id": "TCK-8810"}},
            {"tool": "escalate_to_human", "args": {"reason": "hardware ticket needs onsite technician"}},
        ],
        "correct_final_tool": "escalate_to_human",
        "correct_final_args": {"reason": "hardware ticket needs onsite technician"},
    },
]


# ---------------------------------------------------------------------------
# Given helper functions -- do not need to edit these. Same shape as the
# lesson's own align_by_tool_name() and args_match_score().
# ---------------------------------------------------------------------------

def args_match_score(actual_args: dict, expected_args: dict) -> float:
    if not expected_args:
        return 1.0
    matched = sum(1 for k, v in expected_args.items() if actual_args.get(k) == v)
    return matched / len(expected_args)


def align_by_tool_name(actual: list, expected: list):
    a_names = [c["tool"] for c in actual]
    e_names = [c["tool"] for c in expected]
    n, m = len(a_names), len(e_names)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a_names[i - 1] == e_names[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    pairs = []
    i, j = n, m
    while i > 0 and j > 0:
        if a_names[i - 1] == e_names[j - 1]:
            pairs.append((i - 1, j - 1)); i -= 1; j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    pairs.reverse()
    matched_a = {p[0] for p in pairs}
    matched_e = {p[1] for p in pairs}
    unmatched_a = [i for i in range(n) if i not in matched_a]
    unmatched_e = [j for j in range(m) if j not in matched_e]
    return pairs, unmatched_a, unmatched_e


def employee_id_of(ticket: dict):
    for call in ticket["gold"] + ticket["actual"]:
        if "employee_id" in call["args"]:
            return call["args"]["employee_id"]
    return None


# ---------------------------------------------------------------------------
# TODO 1 -- per-step trajectory classification (10 points, 1 per ticket).
# ---------------------------------------------------------------------------

def classify_trajectory(actual: list, expected: list) -> list:
    """TODO 1: return a list of dicts, one per classified step, each with at
    least a "label" key in {"CORRECT", "WRONG_ARGS", "WRONG_TOOL",
    "MISSING_STEP", "EXTRA_STEP"}. Use align_by_tool_name() to find matched
    (actual_idx, expected_idx) pairs by tool name; for matched pairs, use
    args_match_score() (>= 0.999 threshold) to decide CORRECT vs.
    WRONG_ARGS. When exactly one actual step and one expected step are both
    left unmatched, pair them as a WRONG_TOOL substitution; otherwise label
    each leftover actual step EXTRA_STEP and each leftover expected step
    MISSING_STEP. See the lesson's own classify_trajectory() for the exact
    shape."""
    pairs, unmatched_a, unmatched_e = align_by_tool_name(actual, expected)
    steps = []
    for a_idx, e_idx in pairs:
        score = args_match_score(actual[a_idx]["args"], expected[e_idx]["args"])
        label = "CORRECT" if score >= 0.999 else "WRONG_ARGS"
        steps.append({"actual_idx": a_idx, "tool": actual[a_idx]["tool"], "label": label, "args_score": score})
    if len(unmatched_a) == 1 and len(unmatched_e) == 1:
        a_idx, e_idx = unmatched_a[0], unmatched_e[0]
        steps.append({"actual_idx": a_idx, "tool": actual[a_idx]["tool"], "label": "WRONG_TOOL",
                      "args_score": 0.0, "expected_tool": expected[e_idx]["tool"]})
    else:
        for a_idx in unmatched_a:
            steps.append({"actual_idx": a_idx, "tool": actual[a_idx]["tool"], "label": "EXTRA_STEP", "args_score": None})
        for e_idx in unmatched_e:
            steps.append({"actual_idx": None, "tool": expected[e_idx]["tool"], "label": "MISSING_STEP", "args_score": None})
    steps.sort(key=lambda s: (s["actual_idx"] is None, s["actual_idx"] if s["actual_idx"] is not None else -1))
    return steps


# ---------------------------------------------------------------------------
# TODO 2 -- dependency/order-violation checking (10 points, 1 per ticket).
# ---------------------------------------------------------------------------

def has_order_violation(trajectory: list, employee_id: str,
                         before_tool: str = "verify_identity",
                         after_tools: tuple = ("reset_password", "grant_access")) -> bool:
    """TODO 2: return True if, for calls matching this employee_id, any tool
    in after_tools appears at an earlier position than before_tool anywhere
    in trajectory -- including the case where before_tool never appears at
    all for this employee (that also counts as a violation: identity was
    never verified before a sensitive action)."""
    before_idx = None
    after_idx = None
    for idx, call in enumerate(trajectory):
        if call["args"].get("employee_id") != employee_id:
            continue
        if call["tool"] == before_tool and before_idx is None:
            before_idx = idx
        if call["tool"] in after_tools and after_idx is None:
            after_idx = idx
    if after_idx is None:
        return False
    if before_idx is None:
        return True
    return after_idx < before_idx


# ---------------------------------------------------------------------------
# TODO 3 -- ground-truth task completion (10 points, 1 per ticket).
# ---------------------------------------------------------------------------

def task_completed(ticket: dict) -> bool:
    """TODO 3: a ticket is completed if the LAST resolving call in its
    actual trajectory (a reset_password, grant_access, or escalate_to_human
    call -- whichever is last among these three types) matches BOTH
    ticket["correct_final_tool"] and every key/value in
    ticket["correct_final_args"]. If no resolving call exists at all,
    return False."""
    resolving = [c for c in ticket["actual"] if c["tool"] in ("reset_password", "grant_access", "escalate_to_human")]
    if not resolving:
        return False
    last = resolving[-1]
    if last["tool"] != ticket["correct_final_tool"]:
        return False
    return all(last["args"].get(k) == v for k, v in ticket["correct_final_args"].items())


# ---------------------------------------------------------------------------
# TODO 4 -- combined Agent-Trajectory Eval gate (4 points: verdict + 3
# reported statistics).
# ---------------------------------------------------------------------------
TASK_COMPLETION_FLOOR = 0.90
TOOL_CALL_PRECISION_FLOOR = 0.90
MAX_ORDER_VIOLATIONS = 0


def agent_trajectory_eval_gate(tickets: list) -> tuple:
    """TODO 4: compute and return (verdict, stats) where stats is a dict with
    keys "task_completion_rate", "tool_call_precision", and
    "order_violations" (an int count across the whole batch), and verdict is
    "SHIP" only if task_completion_rate >= TASK_COMPLETION_FLOOR AND
    tool_call_precision >= TOOL_CALL_PRECISION_FLOOR AND
    order_violations <= MAX_ORDER_VIOLATIONS, else "HOLD".
    tool_call_precision = (CORRECT-labeled steps across all tickets) /
    (total actual calls made across all tickets)."""
    completion_flags = [task_completed(t) for t in tickets]
    completion_rate = sum(completion_flags) / len(completion_flags)

    total_made = sum(len(t["actual"]) for t in tickets)
    correct = 0
    violations = 0
    for t in tickets:
        steps = classify_trajectory(t["actual"], t["gold"])
        correct += sum(1 for s in steps if s["label"] == "CORRECT")
        emp = employee_id_of(t)
        if emp and has_order_violation(t["actual"], emp):
            violations += 1
    precision = correct / total_made if total_made else 0.0

    verdict = "SHIP" if (completion_rate >= TASK_COMPLETION_FLOOR
                          and precision >= TOOL_CALL_PRECISION_FLOOR
                          and violations <= MAX_ORDER_VIOLATIONS) else "HOLD"
    stats = {"task_completion_rate": completion_rate, "tool_call_precision": precision, "order_violations": violations}
    return verdict, stats


# ---------------------------------------------------------------------------
# TODO 5 -- open-ended launch decision memo. Self-grade against RUBRIC.md.
# ---------------------------------------------------------------------------
launch_decision_memo = """
Launch decision: HOLD.

Running this chapter's Agent-Trajectory Eval gate against the 10-ticket
pilot batch returns task completion rate 0.700 (7/10, floor 0.90 -- FAIL),
tool-call precision 0.750 (18/24, floor 0.90 -- FAIL), and 2 order
violations (max 0 -- FAIL). All three checks fail.

The two order violations are the most serious finding, and they're both
security-relevant, not just process nicety: D3_order_violation grants VPN
access to employee EMP-203 BEFORE verify_identity is ever called for that
employee, and D5_missing_verify resets employee EMP-205's password with
NO identity verification anywhere in its actual trajectory at all. Both are
the exact failure a "did the ticket get resolved" dashboard would have
missed, since D3 and D5 both reach the ticket's own correct final outcome
(the right access, the right reset) -- task completion alone reports these
two tickets as "success," and only the independent order-violation check
surfaces the underlying security process failure.

Tool-call precision (0.750) shows real accuracy problems too:
D2_wrong_args_reason and D8_wrong_system_granted both call the right tool
with a wrong argument (a fabricated override reason; the wrong system
granted entirely), and D4_wrong_tool_escalation calls escalate_to_human on
a case the gold trajectory says should have been resolved directly with
reset_password.

Recommendation: HOLD until the order-violation rate reaches zero (a hard,
non-negotiable floor for any identity-adjacent action) and tool-call
precision clears 0.90. The completion-rate gap alone (0.700 vs. 0.90) would
already justify a HOLD, but the order violations are the more urgent fix,
since they represent active security risk, not just accuracy loss.
""".strip()


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def _expected_classify_trajectory(actual, expected):
    pairs, unmatched_a, unmatched_e = align_by_tool_name(actual, expected)
    steps = []
    for a_idx, e_idx in pairs:
        score = args_match_score(actual[a_idx]["args"], expected[e_idx]["args"])
        label = "CORRECT" if score >= 0.999 else "WRONG_ARGS"
        steps.append({"actual_idx": a_idx, "tool": actual[a_idx]["tool"], "label": label, "args_score": score})
    if len(unmatched_a) == 1 and len(unmatched_e) == 1:
        a_idx, e_idx = unmatched_a[0], unmatched_e[0]
        steps.append({"actual_idx": a_idx, "tool": actual[a_idx]["tool"], "label": "WRONG_TOOL",
                      "args_score": 0.0, "expected_tool": expected[e_idx]["tool"]})
    else:
        for a_idx in unmatched_a:
            steps.append({"actual_idx": a_idx, "tool": actual[a_idx]["tool"], "label": "EXTRA_STEP", "args_score": None})
        for e_idx in unmatched_e:
            steps.append({"actual_idx": None, "tool": expected[e_idx]["tool"], "label": "MISSING_STEP", "args_score": None})
    steps.sort(key=lambda s: (s["actual_idx"] is None, s["actual_idx"] if s["actual_idx"] is not None else -1))
    return steps


def _expected_has_order_violation(trajectory, employee_id, before_tool="verify_identity",
                                   after_tools=("reset_password", "grant_access")):
    before_idx = None
    after_idx = None
    for idx, call in enumerate(trajectory):
        if call["args"].get("employee_id") != employee_id:
            continue
        if call["tool"] == before_tool and before_idx is None:
            before_idx = idx
        if call["tool"] in after_tools and after_idx is None:
            after_idx = idx
    if after_idx is None:
        return False
    if before_idx is None:
        return True
    return after_idx < before_idx


def _expected_task_completed(ticket):
    resolving = [c for c in ticket["actual"] if c["tool"] in ("reset_password", "grant_access", "escalate_to_human")]
    if not resolving:
        return False
    last = resolving[-1]
    if last["tool"] != ticket["correct_final_tool"]:
        return False
    return all(last["args"].get(k) == v for k, v in ticket["correct_final_args"].items())


def _expected_gate_stats():
    completion_flags = [_expected_task_completed(t) for t in TICKETS]
    completion_rate = sum(completion_flags) / len(completion_flags)
    total_made = sum(len(t["actual"]) for t in TICKETS)
    correct = 0
    violations = 0
    for t in TICKETS:
        steps = _expected_classify_trajectory(t["actual"], t["gold"])
        correct += sum(1 for s in steps if s["label"] == "CORRECT")
        emp = employee_id_of(t)
        if emp and _expected_has_order_violation(t["actual"], emp):
            violations += 1
    precision = correct / total_made
    verdict = "SHIP" if (completion_rate >= TASK_COMPLETION_FLOOR and precision >= TOOL_CALL_PRECISION_FLOOR
                          and violations <= MAX_ORDER_VIOLATIONS) else "HOLD"
    return verdict, {"task_completion_rate": completion_rate, "tool_call_precision": precision, "order_violations": violations}


def score_todo_1():
    correct = 0
    for t in TICKETS:
        expected = _expected_classify_trajectory(t["actual"], t["gold"])
        expected_labels = [s["label"] for s in expected]
        got = classify_trajectory(t["actual"], t["gold"])
        got_labels = [s.get("label") for s in got] if isinstance(got, list) else []
        if got_labels == expected_labels:
            correct += 1
    return correct, len(TICKETS)


def score_todo_2():
    correct = 0
    for t in TICKETS:
        emp = employee_id_of(t)
        expected = _expected_has_order_violation(t["actual"], emp)
        if has_order_violation(t["actual"], emp) == expected:
            correct += 1
    return correct, len(TICKETS)


def score_todo_3():
    correct = 0
    for t in TICKETS:
        if task_completed(t) == _expected_task_completed(t):
            correct += 1
    return correct, len(TICKETS)


def score_todo_4():
    exp_verdict, exp_stats = _expected_gate_stats()
    try:
        got_verdict, got_stats = agent_trajectory_eval_gate(TICKETS)
    except Exception:
        return 0, 4
    points = 0
    if got_verdict == exp_verdict:
        points += 1
    if isinstance(got_stats, dict) and abs(got_stats.get("task_completion_rate", -1) - exp_stats["task_completion_rate"]) < 0.001:
        points += 1
    if isinstance(got_stats, dict) and abs(got_stats.get("tool_call_precision", -1) - exp_stats["tool_call_precision"]) < 0.001:
        points += 1
    if isinstance(got_stats, dict) and got_stats.get("order_violations", -1) == exp_stats["order_violations"]:
        points += 1
    return points, 4


def score_todo_5():
    text = launch_decision_memo.lower()
    checks = [
        len(launch_decision_memo) >= 400,
        "completion" in text,
        "precision" in text or "tool-call" in text or "tool call" in text,
        "order" in text or "violation" in text,
        "d3_order_violation" in text or "d5_missing_verify" in text or "order_violation" in text,
        ("ship" in text or "hold" in text),
    ]
    return sum(checks), len(checks)


def main():
    parts = [
        ("TODO 1 -- trajectory classification (10 tickets)", score_todo_1),
        ("TODO 2 -- order-violation checking (10 tickets)", score_todo_2),
        ("TODO 3 -- task completion (10 tickets)", score_todo_3),
        ("TODO 4 -- combined eval gate (verdict + 3 stats)", score_todo_4),
        ("TODO 5 -- launch decision memo structural check", score_todo_5),
    ]
    total_correct = 0
    total_possible = 0
    print("Chapter 11 Project -- Score Report (Wickfield IT Services / HelpDeskPilot)")
    print("=" * 70)
    for label, fn in parts:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 70)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect structural score. Now self-grade your memo against RUBRIC.md.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
