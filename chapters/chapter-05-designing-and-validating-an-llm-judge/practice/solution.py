"""
Chapter 5 Practice Bank: Designing and Validating an LLM Judge -- REFERENCE SOLUTION

See starter.py for the full scenario descriptions. This file is the
fully filled-in reference and scores a perfect total when run.
"""

RECIPE = {
    "J1": "Translate the human rubric into a judge prompt with concrete scoring anchors tied to the same criteria a human rubric uses.",
    "J2": "Choose and justify a judge model deliberately -- cost, latency, and capability tradeoffs, not just whatever's already integrated.",
    "J3": "Validate the judge's scores against real human gold labels with a computed agreement statistic (correlation or kappa), not on rubric quality alone.",
    "J4": "Check the judge's own self-consistency across repeated calls on the same input before trusting a single run's scores.",
    "J5": "Flag known judge failure patterns (verbosity, position, self-preference bias) early, even before the full mitigation playbook.",
}

# Scenario 1: a vague "rate 1-5 for quality" judge prompt naming zero
# specific criteria -> J1.
scenario_1_answer = "J1"

# Scenario 2: judge model picked for convenience, no cost/latency/
# capability tradeoff ever named -> J2.
scenario_2_answer = "J2"

# Scenario 3: judge scoring in production for six weeks, never compared
# to the office's own gold labels -> J3.
scenario_3_answer = "J3"

# Scenario 4: every item scored once, no repeated-call check -> J4.
scenario_4_answer = "J4"

# Scenario 5 (judgment): self-consistency (J4) only proves the judge is
# stable, not that its stable answer is correct -- per this chapter's own
# Step J4 sourcing, a judge can have near-perfect repeat-call consistency
# while carrying severe systematic bias. A separate J3 check against real
# human labels is still necessary. A real gap remains.
scenario_5_answer = "no"

# Scenario 6 (judgment): (a) is a real, structural gap -- a judge that has
# never once been checked against human gold labels could be trusted for
# scoring that's systematically wrong in either direction, with real
# downstream consequences. (b) is a minor prompt-wording nitpick in an
# otherwise well-anchored rubric, not remotely comparable in stakes.
scenario_6_answer = "a"

# Scenario 7 (production-gear): (b) is the only option that actually
# checks whether the resulting judge can be trusted -- a rubric-grounded
# prompt validated against real human gold labels with a computed
# correlation directly performs J1 and J3. Speed, dashboards, and context
# window are all real engineering concerns, but none of them establish
# trustworthiness.
scenario_7_answer = "b"

# Scenario 8 (production-gear): a vague prompt (J1 missing), never
# validated against human labels (J3 missing), never checked for
# self-consistency (J4 missing). The judge's model choice and bias
# checking are not described as missing here, so J2 and J5 are not named.
scenario_8_answers = ["J1", "J3", "J4"]


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []

    results.append(("Scenario 1 (Stonewell Credit Union)", scenario_1_answer == "J1", 1))
    results.append(("Scenario 2 (Bellcross Home Health Agency)", scenario_2_answer == "J2", 1))
    results.append(("Scenario 3 (Kettlebrook Public Defenders Office)", scenario_3_answer == "J3", 1))
    results.append(("Scenario 4 (Dunbridge Regional Airport Authority)", scenario_4_answer == "J4", 1))
    results.append(("Scenario 5 (Longmere Veterans Support Network, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Cloverdale Family Law Clinic, judgment)", scenario_6_answer.strip().lower() == "a", 1))
    results.append(("Scenario 7 (Rosemont Municipal Court)", scenario_7_answer.strip().lower() == "b", 1))

    s8_key = {"J1", "J3", "J4"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Grovemont School District)", s8_given == s8_key, 1))

    return results


def main():
    print("Chapter 5 Practice Bank -- Score Report")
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
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every scenario correctly diagnosed.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
