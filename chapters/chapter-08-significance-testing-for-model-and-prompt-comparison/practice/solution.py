"""
Chapter 8 Practice Bank: Significance Testing for Model and Prompt Comparison -- REFERENCE SOLUTION

See starter.py for the full scenario descriptions. This file is the fully
filled-in reference and scores a perfect total when run.
"""

import math

CONCEPT_TAXONOMY = {
    "paired_test": "Comparing two candidates scored on the SAME items using their per-item differences.",
    "unpaired_pitfall": "Treating two paired samples as independent, which discards the pairing and loses power.",
    "mcnemar": "The paired test for BINARY pass/fail outcomes on the same items, built from discordant pairs only.",
    "effect_size": "A measure of how BIG a difference is, separate from whether it's statistically significant.",
    "multiple_comparisons": "Correcting for false-positive inflation when testing many candidates against the same fixed set.",
}

# TODO 1
scenario_1_answer = "paired_test"

# TODO 2
scenario_2_answer = "unpaired_pitfall"

# TODO 3
scenario_3_answer = "mcnemar"

# TODO 4
scenario_4_answer = "effect_size"

# TODO 5
scenario_5_answer = "b"

# TODO 6
scenario_6_answer = "increase"

# TODO 7
scenario_7_answer = "a"

# TODO 8
scenario_8_answers = ["paired_test"]


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Amberfield Grain Cooperative)", scenario_1_answer == "paired_test", 1))
    results.append(("Scenario 2 (Duskfield Metro Transit Authority)", scenario_2_answer == "unpaired_pitfall", 1))
    results.append(("Scenario 3 (Cresthill Ski & Resort Company)", scenario_3_answer == "mcnemar", 1))
    results.append(("Scenario 4 (Fallowmere Regional Newspaper)", scenario_4_answer == "effect_size", 1))
    results.append(("Scenario 5 (Hartsbrook Veterinary Group, judgment)", scenario_5_answer.strip().lower() == "b", 1))
    results.append(("Scenario 6 (Winterbrook Public Library System, judgment)", scenario_6_answer.strip().lower() == "increase", 1))
    results.append(("Scenario 7 (Dunridge Craft Brewers Guild)", scenario_7_answer.strip().lower() == "a", 1))

    s8_key = {"paired_test"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Pallisworth Wildlife Sanctuary)", s8_given == s8_key, 1))

    return results


def main():
    print("Chapter 8 Practice Bank -- Score Report (REFERENCE SOLUTION)")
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
