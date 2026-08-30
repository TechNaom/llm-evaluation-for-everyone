"""
Chapter 7 Practice Bank: Sample Size, Variance, and Confidence Intervals

Eight short, independent scenarios, each its own fictional system -- none
of them Emberdale Logistics Group/DelayReplyDraft, Briarcombe Telecom/
OutageReplyDraft, or Cranmere Credit Union/DisputeLetterDraft again. Speed
and accuracy across many systems, the way a real statistical-review pass
actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

import math

CONCEPT_TAXONOMY = {
    "standard_error": "How much a sample MEAN would wobble across repeated samples of the same size.",
    "ci_mean": "A range that plausibly contains the TRUE mean score.",
    "ci_proportion": "A range that plausibly contains the TRUE pass rate, staying inside [0, 1].",
    "sample_size": "How many items are needed to reliably detect a real gap of a given size.",
    "bootstrap": "A confidence interval built by resampling the observed data itself, with replacement.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Wrenholt Family Services: a caseworker-note judge's team
# wants to know how much the average judge score would move around if they
# pulled a different sample of the same size from the same underlying
# quality. Which concept does this fit?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: one of CONCEPT_TAXONOMY's keys

# ---------------------------------------------------------------------------
# Scenario 2 -- Rookwood County Assessor's Office: an appeal-response
# judge's team wants a range for the TRUE pass rate that can never claim
# more than 100% or less than 0%, even for a small sample. Which concept
# does this fit?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Bellcastle Retail Bank: before collecting any data, a
# dispute-response judge's team wants to know how many items they need to
# reliably tell a 90% pass rate apart from an 82% one. Which concept does
# this fit?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Graymoor Freight Exchange: a claim-summary judge's score
# distribution is heavily skewed with a long tail of very low scores, and
# no standard textbook formula for its confidence interval fits cleanly, so
# the team resamples the observed data itself many times instead. Which
# concept does this fit?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Pennlevue Vocational College: Admissions Office A
# reports a pass rate from n=200 with a 95% CI of [0.816, 0.910], comfortably
# above the 80% launch bar. Admissions Office B reports a pass rate of 100%
# (8/8) from n=8, with a 95% CI of [0.676, 1.000] that also touches numbers
# below 80%. Which office's evidence is the STRONGER basis for believing the
# true pass rate clears 80%? Answer "a" or "b".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Fennwick Veterinary Network: an intake-summary
# judge's team currently has n=25 and wants to know: if they grow the
# sample to n=100 (4x as many items, same underlying variance), does the
# standard error of the mean roughly HALVE, QUARTER, or stay the SAME?
# Answer "halve", "quarter", or "same".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Larkmoor Import Brokerage: a
# compliance-note judge has an observed pass rate of p_hat=0.85 and wants
# to reliably detect a true gap of 0.06 (6 percentage points). Which of the
# four computed sample-size requirements below is the CORRECT one for
# these exact numbers: (a) 137, (b) 49, (c) 267, or (d) 545? Answer with
# the option's letter.
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Marrowdale Community Radio Network: a
# membership-reply judge's team (1) computed a Wilson CI for their pass
# rate, (2) ran a bootstrap CI for the same pass rate as a cross-check
# because the score distribution looked unusual, and (3) reported the mean
# score with no variance or CI at all. Name ALL concepts from
# CONCEPT_TAXONOMY that were ACTUALLY applied (not skipped) as a list, e.g.
# ["ci_proportion"].
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of applied concept keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 7 Practice Bank -- Score Report")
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
