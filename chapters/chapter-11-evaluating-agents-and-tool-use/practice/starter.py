"""
Chapter 11 Practice Bank: Evaluating Agents and Tool-Use

Eight short, independent scenarios, each its own fictional system -- none of
them Stormridge Outdoor Gear Co./OrderPilot, Millstone Regional Hospital
Network/ApptPilot, or Wrenfall Public Transit Authority/RouteAssist again.
Speed and accuracy across many systems, the way a real agent-trajectory
evaluation review pass actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

CONCEPT_TAXONOMY = {
    "tool_selection_correctness": "Whether the agent called the right tool at all, independent of arguments or position.",
    "argument_correctness": "Whether a tool call used the right tool with the right argument VALUES.",
    "dependency_order_violation": "Whether calls with a real dependency between them were made in the correct relative order.",
    "task_completion_vs_naive_proxy": "Checking whether the trajectory reached the ACTUAL correct outcome, not just whether some action-shaped call occurred.",
    "completion_trajectory_divergence": "A correct final outcome can still hide a real process violation, or vice versa -- these are separate signals.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Cragfield Auto Repair Network: a customer asks a scheduling
# agent to RESCHEDULE a repair appointment. The agent calls
# cancel_appointment and never books a replacement slot. Which concept
# names this gap?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: one of CONCEPT_TAXONOMY's keys

# ---------------------------------------------------------------------------
# Scenario 2 -- Alderwick Insurance Group: a claims agent calls the correct
# issue_payout tool for the correct claim, but with a payout amount that has
# two digits transposed from the correct value. Which concept names this?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Foxmere Grocery Delivery: a delivery-support agent issues a
# refund for a "missing delivery" claim BEFORE calling the tool that checks
# whether the order was actually marked undelivered by the courier. Which
# concept catches this?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Harrowdale Legal Services: a dashboard reports that 90% of
# client-intake tickets resulted in "some case action" (a filing or a
# scheduling call), with no check of whether the RIGHT filing was actually
# made for each client's real situation. Which concept names the gap in
# this dashboard?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Brackenford Utilities Cooperative: Team A's
# outage-dispatch agent has a 95% task completion rate but 3 real
# dependency-order violations (sometimes dispatching a repair crew before
# verifying the outage report, sometimes after). Team B's agent has an 80%
# task completion rate with ZERO order violations. For a safety-critical
# dispatch system, which team's agent is RISKIER to launch? Answer "a" or
# "b".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Oldmarsh Veterinary Network: a scheduling agent's
# trajectory calls the WRONG tool first (cancel_appointment on an existing
# visit by mistake), then corrects itself and books the exact right
# replacement slot as its final call. Does a correct FINAL outcome, by
# itself, guarantee the trajectory was launch-ready? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Ravensworth Home Security: a subscription
# agent's gold call is
# {"customer_id": "CUST-88", "plan": "premium", "start_date": "2026-11-01"}.
# Its actual call is
# {"customer_id": "CUST-88", "plan": "standard", "start_date": "2026-11-01"}.
# Using this chapter's own per-key exact-match args_match_score, which of
# these four scores is CORRECT: (a) 0.333, (b) 0.667, (c) 1.0, (d) 0.5?
# Answer with the option's letter.
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Hallowick Pet Care Network: a team (1)
# implemented a tool-NAME-match check comparing actual vs. gold tool
# choices, (2) implemented an order-violation checker comparing call
# positions for the same customer ID, and (3) never implemented any
# ground-truth outcome check against each ticket's actual correct result.
# Name ALL concepts from CONCEPT_TAXONOMY that were ACTUALLY applied (not
# skipped) as a list, e.g. ["tool_selection_correctness"].
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of applied concept keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Cragfield Auto Repair Network)", scenario_1_answer == "tool_selection_correctness", 1))
    results.append(("Scenario 2 (Alderwick Insurance Group)", scenario_2_answer == "argument_correctness", 1))
    results.append(("Scenario 3 (Foxmere Grocery Delivery)", scenario_3_answer == "dependency_order_violation", 1))
    results.append(("Scenario 4 (Harrowdale Legal Services)", scenario_4_answer == "task_completion_vs_naive_proxy", 1))
    results.append(("Scenario 5 (Brackenford Utilities Cooperative, judgment)", scenario_5_answer.strip().lower() == "a", 1))
    results.append(("Scenario 6 (Oldmarsh Veterinary Network, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Ravensworth Home Security)", scenario_7_answer.strip().lower() == "b", 1))

    s8_key = {"tool_selection_correctness", "dependency_order_violation"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Hallowick Pet Care Network)", s8_given == s8_key, 1))

    return results


def main():
    results = score()
    total_correct = sum(1 for _, ok, pts in results if ok)
    total_possible = sum(pts for _, _, pts in results)
    print("Chapter 11 Practice Bank -- Score Report")
    print("=" * 60)
    for label, ok, pts in results:
        print(f"{label}: {'PASS' if ok else 'FAIL'} ({pts if ok else 0}/{pts})")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_correct == total_possible:
        print("Perfect score -- every scenario correctly diagnosed.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
