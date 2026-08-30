"""
Chapter 7 Practice Bank: Sample Size, Variance, and Confidence Intervals
-- REFERENCE SOLUTION

See starter.py for the full scenarios. This file is the fully filled-in
reference and scores a perfect total when run.
"""

import math

CONCEPT_TAXONOMY = {
    "standard_error": "How much a sample MEAN would wobble across repeated samples of the same size.",
    "ci_mean": "A range that plausibly contains the TRUE mean score.",
    "ci_proportion": "A range that plausibly contains the TRUE pass rate, staying inside [0, 1].",
    "sample_size": "How many items are needed to reliably detect a real gap of a given size.",
    "bootstrap": "A confidence interval built by resampling the observed data itself, with replacement.",
}

scenario_1_answer = "standard_error"
scenario_2_answer = "ci_proportion"
scenario_3_answer = "sample_size"
scenario_4_answer = "bootstrap"
scenario_5_answer = "a"
scenario_6_answer = "halve"
scenario_7_answer = "a"
scenario_8_answers = ["ci_proportion", "bootstrap"]


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Wrenholt Family Services)", scenario_1_answer == "standard_error", 1))
    results.append(("Scenario 2 (Rookwood County Assessor's Office)", scenario_2_answer == "ci_proportion", 1))
    results.append(("Scenario 3 (Bellcastle Retail Bank)", scenario_3_answer == "sample_size", 1))
    results.append(("Scenario 4 (Graymoor Freight Exchange)", scenario_4_answer == "bootstrap", 1))
    results.append(("Scenario 5 (Pennlevue Vocational College, judgment)", scenario_5_answer.strip().lower() == "a", 1))
    results.append(("Scenario 6 (Fennwick Veterinary Network, judgment)", scenario_6_answer.strip().lower() == "halve", 1))
    results.append(("Scenario 7 (Larkmoor Import Brokerage)", scenario_7_answer.strip().lower() == "a", 1))

    s8_key = {"ci_proportion", "bootstrap"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Marrowdale Community Radio Network)", s8_given == s8_key, 1))

    return results


def main():
    print("Chapter 7 Practice Bank -- Score Report (REFERENCE SOLUTION)")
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
