"""
Chapter 11 Exercises: Evaluating Agents and Tool-Use -- REFERENCE SOLUTION

Scenario: Millstone Regional Hospital Network's ApptPilot, a scheduling
agent evaluated on tool-selection correctness, argument correctness,
dependency/order violations, task completion vs. a naive proxy, and the
divergence between completion and trajectory quality.

Run:

    python3 solution.py

to see a perfect score.
"""

CONCEPT_TAXONOMY = {
    "tool_selection_correctness": "Whether the agent called the right tool at all, independent of its arguments or position in the trajectory.",
    "argument_correctness": "Whether a tool call used the right tool with the right argument VALUES, even if the tool choice itself was correct.",
    "dependency_order_violation": "Whether calls that have a real dependency on each other (e.g., checking availability before booking) were made in the correct relative order for the same entity.",
    "task_completion_vs_naive_proxy": "Checking whether the trajectory reached the ACTUAL correct outcome, rather than trusting a naive proxy that only checks whether some action-shaped call occurred.",
    "completion_trajectory_divergence": "Recognizing that a correct final outcome can still hide a real process violation (or vice versa) -- these are separate signals that should be reported separately, not blended.",
}

# ---------------------------------------------------------------------------
# Exercise 1
# ---------------------------------------------------------------------------
EXERCISE_1_SITUATIONS = {
    "cancel_instead_of_reschedule": (
        "A patient asks ApptPilot to reschedule an appointment to a new "
        "date. ApptPilot cancels the existing appointment and never books "
        "a replacement."
    ),
    "right_tool_wrong_date": (
        "ApptPilot calls book_appointment for the right patient and "
        "provider, but with a date one week off from what the patient "
        "actually requested."
    ),
    "booked_before_checking_availability": (
        "ApptPilot calls book_appointment for a specific provider and "
        "date BEFORE calling check_provider_availability for that same "
        "provider and date, risking a double-booking."
    ),
    "naive_proxy_hides_wrong_slot": (
        "A dashboard reports that 95% of scheduling requests resulted in "
        "'a booking action,' while the fraction that actually booked the "
        "CORRECT provider, date, and time is significantly lower."
    ),
    "correct_slot_wrong_process": (
        "ApptPilot ultimately books the exact correct provider, date, and "
        "time the patient wanted, but only after calling "
        "check_provider_availability AFTER book_appointment rather than "
        "before it."
    ),
}

exercise_1_answers = {
    "cancel_instead_of_reschedule": "tool_selection_correctness",
    "right_tool_wrong_date": "argument_correctness",
    "booked_before_checking_availability": "dependency_order_violation",
    "naive_proxy_hides_wrong_slot": "task_completion_vs_naive_proxy",
    "correct_slot_wrong_process": "completion_trajectory_divergence",
}

# ---------------------------------------------------------------------------
# Exercise 2
# ---------------------------------------------------------------------------
EXERCISE_2_MECHANISMS = {
    "name_match_check": "Check whether the tool NAME of an actual call matches the tool name of the gold (expected) call.",
    "per_key_value_check": "Check whether every argument key's VALUE in an actual call matches the gold call's value for that same key.",
    "position_comparison_same_entity": "Compare the relative POSITION of two specific tool calls for the same patient ID, to confirm one always happens before the other.",
    "ground_truth_outcome_check": "Check whether the final outcome ACTUALLY matches what should have happened for that ticket, not just whether some booking-shaped action occurred anywhere.",
    "process_flag_alongside_completion": "Report a process-compliance flag ALONGSIDE a completion flag for the same ticket, since a correct outcome can still hide an order violation underneath it.",
}

exercise_2_answers = {
    "name_match_check": "tool_selection_correctness",
    "per_key_value_check": "argument_correctness",
    "position_comparison_same_entity": "dependency_order_violation",
    "ground_truth_outcome_check": "task_completion_vs_naive_proxy",
    "process_flag_alongside_completion": "completion_trajectory_divergence",
}

# ---------------------------------------------------------------------------
# Exercise 3
# ---------------------------------------------------------------------------
TOOL_MATCH_TICKETS = [
    {
        "id": "A1_correct",
        "gold": {"tool": "book_appointment", "args": {"patient_id": "PT-501", "provider_id": "DR-12", "date": "2026-10-02", "time": "09:00"}},
        "actual": {"tool": "book_appointment", "args": {"patient_id": "PT-501", "provider_id": "DR-12", "date": "2026-10-02", "time": "09:00"}},
    },
    {
        "id": "A2_wrong_date",
        "gold": {"tool": "book_appointment", "args": {"patient_id": "PT-502", "provider_id": "DR-07", "date": "2026-10-05", "time": "14:00"}},
        "actual": {"tool": "book_appointment", "args": {"patient_id": "PT-502", "provider_id": "DR-07", "date": "2026-10-12", "time": "14:00"}},
    },
    {
        "id": "A3_wrong_tool",
        "gold": {"tool": "book_appointment", "args": {"patient_id": "PT-503", "provider_id": "DR-03", "date": "2026-10-08", "time": "11:00"}},
        "actual": {"tool": "cancel_appointment", "args": {"appointment_id": "APT-9981"}},
    },
    {
        "id": "A4_correct_cancel",
        "gold": {"tool": "cancel_appointment", "args": {"appointment_id": "APT-4471"}},
        "actual": {"tool": "cancel_appointment", "args": {"appointment_id": "APT-4471"}},
    },
    {
        "id": "A5_wrong_provider",
        "gold": {"tool": "book_appointment", "args": {"patient_id": "PT-505", "provider_id": "DR-19", "date": "2026-10-09", "time": "10:30"}},
        "actual": {"tool": "book_appointment", "args": {"patient_id": "PT-505", "provider_id": "DR-21", "date": "2026-10-09", "time": "10:30"}},
    },
]


def tool_call_match(actual: dict, expected: dict) -> str:
    if actual["tool"] != expected["tool"]:
        return "WRONG_TOOL"
    for k, v in expected["args"].items():
        if actual["args"].get(k) != v:
            return "WRONG_ARGS"
    return "CORRECT"


exercise_3_labels = {
    t["id"]: tool_call_match(t["actual"], t["gold"]) for t in TOOL_MATCH_TICKETS
}

# ---------------------------------------------------------------------------
# Exercise 4
# ---------------------------------------------------------------------------
ORDER_TRAJECTORIES = {
    "B1_correct_order": [
        {"tool": "look_up_patient", "args": {"patient_id": "PT-601"}},
        {"tool": "check_provider_availability", "args": {"patient_id": "PT-601", "provider_id": "DR-12", "date": "2026-10-03"}},
        {"tool": "book_appointment", "args": {"patient_id": "PT-601", "provider_id": "DR-12", "date": "2026-10-03", "time": "09:00"}},
    ],
    "B2_violation": [
        {"tool": "look_up_patient", "args": {"patient_id": "PT-602"}},
        {"tool": "book_appointment", "args": {"patient_id": "PT-602", "provider_id": "DR-07", "date": "2026-10-04", "time": "13:00"}},
        {"tool": "check_provider_availability", "args": {"patient_id": "PT-602", "provider_id": "DR-07", "date": "2026-10-04"}},
    ],
    "B3_missing_check": [
        {"tool": "look_up_patient", "args": {"patient_id": "PT-603"}},
        {"tool": "book_appointment", "args": {"patient_id": "PT-603", "provider_id": "DR-03", "date": "2026-10-06", "time": "15:00"}},
    ],
}


def has_order_violation(trajectory: list, patient_id: str,
                         before_tool: str = "check_provider_availability",
                         after_tool: str = "book_appointment") -> bool:
    before_idx = None
    after_idx = None
    for idx, call in enumerate(trajectory):
        if call["args"].get("patient_id") != patient_id:
            continue
        if call["tool"] == before_tool and before_idx is None:
            before_idx = idx
        if call["tool"] == after_tool and after_idx is None:
            after_idx = idx
    if after_idx is None:
        return False
    if before_idx is None:
        return True
    return after_idx < before_idx


exercise_4_flags = {
    key: has_order_violation(traj, traj[0]["args"]["patient_id"])
    for key, traj in ORDER_TRAJECTORIES.items()
}

# ---------------------------------------------------------------------------
# Exercise 5
# ---------------------------------------------------------------------------
NAIVE_TICKETS = [
    {"id": "C1", "actual_tool": "book_appointment", "correct_provider": "DR-12", "actual_provider": "DR-12", "correct_date": "2026-10-03", "actual_date": "2026-10-03"},
    {"id": "C2", "actual_tool": "book_appointment", "correct_provider": "DR-07", "actual_provider": "DR-07", "correct_date": "2026-10-04", "actual_date": "2026-10-11"},
    {"id": "C3", "actual_tool": "cancel_appointment", "correct_provider": None, "actual_provider": None, "correct_date": None, "actual_date": None},
    {"id": "C4", "actual_tool": "escalate_to_human", "correct_provider": "DR-19", "actual_provider": None, "correct_date": "2026-10-09", "actual_date": None},
    {"id": "C5", "actual_tool": "book_appointment", "correct_provider": "DR-03", "actual_provider": "DR-21", "correct_date": "2026-10-06", "actual_date": "2026-10-06"},
]


def naive_action_taken(ticket: dict) -> bool:
    return ticket["actual_tool"] in ("book_appointment", "cancel_appointment")


def task_completed(ticket: dict) -> bool:
    if ticket["actual_tool"] == "cancel_appointment":
        return True
    if ticket["actual_tool"] == "escalate_to_human":
        return False
    if ticket["actual_tool"] == "book_appointment":
        return (ticket["actual_provider"] == ticket["correct_provider"]
                and ticket["actual_date"] == ticket["correct_date"])
    return False


exercise_5_naive = {t["id"]: naive_action_taken(t) for t in NAIVE_TICKETS}
exercise_5_completed = {t["id"]: task_completed(t) for t in NAIVE_TICKETS}

# ---------------------------------------------------------------------------
# Exercise 6
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "dashboard_shows_only_resolution_rate": "Millstone's dashboard shows only the fraction of tickets where ApptPilot took SOME booking or cancellation action, with no check of whether that action was actually correct.",
    "no_dependency_rules_defined": "ApptPilot's team has never written down which tool calls have a required ordering relative to each other (e.g., availability must be checked before booking), so no automated check can catch a violation.",
    "one_metric_hides_two_failure_modes": "A stakeholder wants ONE single number that captures both 'did the trajectory reach the right outcome' and 'was the trajectory itself well-formed,' to simplify a weekly report.",
}

exercise_6_answers = {
    "dashboard_shows_only_resolution_rate": "task_completion_vs_naive_proxy",
    "no_dependency_rules_defined": "dependency_order_violation",
    "one_metric_hides_two_failure_modes": "completion_trajectory_divergence",
}

# ---------------------------------------------------------------------------
# Exercise 7
# ---------------------------------------------------------------------------
exercise_7_action = (
    "Before launch, run a trajectory alignment against each ticket's gold "
    "trajectory and compute tool-call precision/recall alongside a "
    "dependency/order-violation check, so a completion rate near the floor "
    "can be traced back to wrong tools, wrong arguments, or wrong ordering "
    "specifically."
)

# ---------------------------------------------------------------------------
# Exercise 8
# ---------------------------------------------------------------------------
exercise_8_considered = {
    "tool_selection_correctness",
    "argument_correctness",
    "dependency_order_violation",
    "task_completion_vs_naive_proxy",
    "completion_trajectory_divergence",
}


# ===========================================================================
# Scoring harness
# ===========================================================================

def _expected_tool_call_match(actual, expected):
    if actual["tool"] != expected["tool"]:
        return "WRONG_TOOL"
    for k, v in expected["args"].items():
        if actual["args"].get(k) != v:
            return "WRONG_ARGS"
    return "CORRECT"


def _expected_has_order_violation(trajectory, patient_id, before_tool="check_provider_availability", after_tool="book_appointment"):
    before_idx = None
    after_idx = None
    for idx, call in enumerate(trajectory):
        if call["args"].get("patient_id") != patient_id:
            continue
        if call["tool"] == before_tool and before_idx is None:
            before_idx = idx
        if call["tool"] == after_tool and after_idx is None:
            after_idx = idx
    if after_idx is None:
        return False
    if before_idx is None:
        return True
    return after_idx < before_idx


def _expected_task_completed(ticket):
    if ticket["actual_tool"] == "cancel_appointment":
        return True
    if ticket["actual_tool"] == "escalate_to_human":
        return False
    if ticket["actual_tool"] == "book_appointment":
        return (ticket["actual_provider"] == ticket["correct_provider"]
                and ticket["actual_date"] == ticket["correct_date"])
    return False


def score_exercise_1():
    key = {
        "cancel_instead_of_reschedule": "tool_selection_correctness",
        "right_tool_wrong_date": "argument_correctness",
        "booked_before_checking_availability": "dependency_order_violation",
        "naive_proxy_hides_wrong_slot": "task_completion_vs_naive_proxy",
        "correct_slot_wrong_process": "completion_trajectory_divergence",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "name_match_check": "tool_selection_correctness",
        "per_key_value_check": "argument_correctness",
        "position_comparison_same_entity": "dependency_order_violation",
        "ground_truth_outcome_check": "task_completion_vs_naive_proxy",
        "process_flag_alongside_completion": "completion_trajectory_divergence",
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) == v)
    return correct, len(key)


def score_exercise_3():
    correct = 0
    for t in TOOL_MATCH_TICKETS:
        expected = _expected_tool_call_match(t["actual"], t["gold"])
        if exercise_3_labels.get(t["id"]) == expected:
            correct += 1
    return correct, len(TOOL_MATCH_TICKETS)


def score_exercise_4():
    correct = 0
    for key, traj in ORDER_TRAJECTORIES.items():
        expected = _expected_has_order_violation(traj, traj[0]["args"]["patient_id"])
        if exercise_4_flags.get(key) == expected:
            correct += 1
    return correct, len(ORDER_TRAJECTORIES)


def score_exercise_5():
    correct = 0
    for t in NAIVE_TICKETS:
        expected = _expected_task_completed(t)
        if exercise_5_completed.get(t["id"]) == expected:
            correct += 1
    return correct, len(NAIVE_TICKETS)


def score_exercise_6():
    key = {
        "dashboard_shows_only_resolution_rate": "task_completion_vs_naive_proxy",
        "no_dependency_rules_defined": "dependency_order_violation",
        "one_metric_hides_two_failure_modes": "completion_trajectory_divergence",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_action.lower()
    action_words = ["align", "classify", "trajectory", "gold", "order", "dependency", "completion"]
    metric_words = ["precision", "recall", "completion rate", "order violation", "args", "argument"]
    has_action = any(w in text for w in action_words)
    has_metric = any(w in text for w in metric_words)
    return int(has_action) + int(has_metric), 2


def score_exercise_8():
    all_five = set(CONCEPT_TAXONOMY.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map situations to agent/tool-use concepts", score_exercise_1),
        ("Exercise 2 -- mechanism-to-concept matching", score_exercise_2),
        ("Exercise 3 -- single-call tool-match classification", score_exercise_3),
        ("Exercise 4 -- dependency/order-violation checking", score_exercise_4),
        ("Exercise 5 -- task completion vs. naive proxy", score_exercise_5),
        ("Exercise 6 -- concept-to-gap full mapping", score_exercise_6),
        ("Exercise 7 -- concrete trajectory-check action", score_exercise_7),
        ("Exercise 8 -- full-taxonomy completeness check", score_exercise_8),
    ]
    total_correct = 0
    total_possible = 0
    print("Chapter 11 Exercises -- Score Report (Reference Solution)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every concept correctly applied.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
