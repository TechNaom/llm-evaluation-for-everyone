"""
Chapter 6 Practice Bank: Judge Bias and Failure Modes -- REFERENCE SOLUTION

See starter.py for the full scenario and task instructions.
"""

BIAS_TAXONOMY = {
    "verbosity": "The judge's score tracks response LENGTH, independent of actual correctness.",
    "position": "The judge's pairwise preference flips depending on which candidate is shown FIRST.",
    "self_preference": "The judge favors text that reads as more familiar/fluent to it, independent of correctness.",
    "leniency_drift": "The judge's score for the SAME item shifts depending on the surrounding session context.",
}

scenario_1_answer = "verbosity"
scenario_2_answer = "position"
scenario_3_answer = "self_preference"
scenario_4_answer = "leniency_drift"
scenario_5_answer = "verbosity"  # r = 0.61 is a large, real correlation vs. a 4% flip rate near noise level
scenario_6_answer = "yes"  # perplexity-driven self-preference applies to absolute scoring too, not just pairwise
scenario_7_answer = "b"
scenario_8_answers = ["verbosity", "self_preference"]  # leniency-drift risk is named but explicitly "not yet measured"


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Corriemuir Insurance Trust)", scenario_1_answer == "verbosity", 1))
    results.append(("Scenario 2 (Brindlewell School District)", scenario_2_answer == "position", 1))
    results.append(("Scenario 3 (Thistlemere Housing Cooperative)", scenario_3_answer == "self_preference", 1))
    results.append(("Scenario 4 (Oakcroft Municipal Transit)", scenario_4_answer == "leniency_drift", 1))
    results.append(("Scenario 5 (Galewick Regional Hospital, judgment)", scenario_5_answer.strip().lower() == "verbosity", 1))
    results.append(("Scenario 6 (Sorrelford County Library System, judgment)", scenario_6_answer.strip().lower() == "yes", 1))
    results.append(("Scenario 7 (Highmoor Senior Care Network)", scenario_7_answer.strip().lower() == "b", 1))

    s8_key = {"verbosity", "self_preference"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Cindercreek Water Utility)", s8_given == s8_key, 1))

    return results


def main():
    print("Chapter 6 Practice Bank -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    results = score()
    total_correct = 0
    total_possible = 0
    for label, correct, possible in results:
        total_correct += int(correct) * possible
        total_possible += possible
        mark = "PASS" if correct else "FAIL"
        print(f"{label}: {mark}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")


if __name__ == "__main__":
    main()
