"""
Chapter 8 Practice Bank: Significance Testing for Model and Prompt Comparison

Eight short, independent scenarios, each its own fictional system -- none of
them Calderwood Mutual Insurance/ClaimDecisionDraft, Brackfield Regional
Airport Authority/GateChangeAlertDraft, or Fairwick County Elections
Office/VoterNoticeDraft again. Speed and accuracy across many systems, the
way a real statistical-review pass actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

import math

CONCEPT_TAXONOMY = {
    "paired_test": "Comparing two candidates scored on the SAME items using their per-item differences.",
    "unpaired_pitfall": "Treating two paired samples as independent, which discards the pairing and loses power.",
    "mcnemar": "The paired test for BINARY pass/fail outcomes on the same items, built from discordant pairs only.",
    "effect_size": "A measure of how BIG a difference is, separate from whether it's statistically significant.",
    "multiple_comparisons": "Correcting for false-positive inflation when testing many candidates against the same fixed set.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Amberfield Grain Cooperative: a load-report judge's team
# scored the SAME 25-item golden set under both Prompt A and Prompt B and
# wants to compare each item's own A-vs-B difference to zero. Which concept
# does this fit?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: one of CONCEPT_TAXONOMY's keys

# ---------------------------------------------------------------------------
# Scenario 2 -- Duskfield Metro Transit Authority: a delay-notice judge's
# team pooled 50 scores from Prompt A and 50 scores from Prompt B and
# shuffled them as if independent, even though the SAME 50 route reports
# were scored under both prompts. Which concept does this fit?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Cresthill Ski & Resort Company: a trail-condition judge's
# team wants to know if Prompt B's pass/fail outcome differs from Prompt A's
# on the SAME items, using only the items where the two prompts disagreed.
# Which concept does this fit?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Fallowmere Regional Newspaper: a correction-notice judge's
# comparison came back statistically significant at n=600, but the actual
# gap between the two prompts turned out to be too small to matter for
# readers. Which concept does this fit?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Hartsbrook Veterinary Group: Team A ran a paired
# t-test on n=300 items and got p=0.001 with Cohen's dz=0.05 (negligible).
# Team B ran a paired t-test on n=40 items and got p=0.04 with Cohen's
# dz=0.60 (medium-large). Which team's evidence is the STRONGER basis for
# believing the improvement is PRACTICALLY meaningful? Answer "a" or "b".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Winterbrook Public Library System: a due-date-
# reminder judge's team currently compares Prompt A and Prompt B (scored on
# the SAME items) using an UNPAIRED test. If they switch to the CORRECT
# paired test on the exact same underlying data, does their statistical
# power to detect a real difference INCREASE, DECREASE, or stay the SAME?
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "increase", "decrease", or "same"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Dunridge Craft Brewers Guild: a
# tasting-note judge's team has these 20 paired differences (B minus A):
# [1,1,0,1,2,1,0,1,1,0,1,1,2,1,0,1,1,0,1,1]
# Which of the four computed paired t-statistics below is the CORRECT one
# for this exact data: (a) 6.47, (b) 2.09, (c) 0.85, (d) 13.09? Answer with
# the option's letter.
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Pallisworth Wildlife Sanctuary: a
# sighting-report judge's team (1) ran a paired t-test comparing Prompt A
# and Prompt B on the same items, (2) reported the resulting p-value with NO
# effect size at all, and (3) tested only ONE candidate prompt, with no
# repeated checks against the same golden set. Name ALL concepts from
# CONCEPT_TAXONOMY that were ACTUALLY applied (not skipped) as a list, e.g.
# ["paired_test"].
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of applied concept keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 8 Practice Bank -- Score Report")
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
