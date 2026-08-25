"""
Chapter 4 Practice Bank: Human Evaluation and Inter-Annotator Agreement -- REFERENCE SOLUTION

See starter.py for the full scenario descriptions. This file is the
fully filled-in reference and scores a perfect total when run.
"""

RECIPE = {
    "H1": "Write a concrete, example-anchored rater rubric before any rating begins.",
    "H2": "Calibrate raters against a shared reference set before independent rating.",
    "H3": "At least two independent raters rate every item; measure agreement with a chance-corrected statistic (kappa), not raw percent agreement alone.",
    "H4": "Route disagreements above a defined threshold to a real adjudication process, not a silent average.",
    "H5": "Re-check agreement on a fixed cadence going forward, to catch rater drift.",
}

# Scenario 1: vague, non-anchored rating instruction with no named
# criteria -> H1.
scenario_1_answer = "H1"

# Scenario 2: two raters go straight to independent rating with no shared
# practice set or discussion first -> H2.
scenario_2_answer = "H2"

# Scenario 3: raw percent agreement reported with no chance-corrected
# statistic computed alongside it -> H3.
scenario_3_answer = "H3"

# Scenario 4: every disagreement silently averaged, no threshold, no
# adjudicator -> H4.
scenario_4_answer = "H4"

# Scenario 5 (judgment): re-rating the SAME small calibration set forever
# only ever tests whether raters still agree on those 8 specific,
# well-worn items -- it says nothing about whether they still agree on
# fresh, real golden-set or production items, which is exactly what H5's
# re-check is supposed to catch. A real gap remains.
scenario_5_answer = "no"

# Scenario 6 (judgment): (a) is a real, structural gap with real
# consequences (a systematic bias could be silently averaged into ground
# truth, as the lesson's own Sedgemoor example showed); (b) is an
# unrelated tooling inconvenience. (a) is higher priority.
scenario_6_answer = "a"

# Scenario 7 (production-gear): (b) a calibration session against a
# written rubric most directly builds trustworthy ground truth --
# without a rubric and calibration, more raters (a), a nicer UI (c), or a
# faster SLA (d) don't address whether the raters would even agree on
# what "good" means.
scenario_7_answer = "b"

# Scenario 8 (production-gear): a single rater with no written rubric and
# no re-check plan is missing H1 (no rubric), H3 (no second rater, so no
# agreement statistic is even possible), and H5 (no re-check cadence
# planned). H2 and H4 both presuppose a second rater already exists, so
# they aren't independently "missing" here in the same direct sense.
scenario_8_answers = ["H1", "H3", "H5"]


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def score():
    results = []

    results.append(("Scenario 1 (Oakhaven Tenant Advocacy Group)", scenario_1_answer == "H1", 1))
    results.append(("Scenario 2 (Millrace Housing Cooperative)", scenario_2_answer == "H2", 1))
    results.append(("Scenario 3 (Fenbrook County Clerk's Office)", scenario_3_answer == "H3", 1))
    results.append(("Scenario 4 (Aldermarsh School District)", scenario_4_answer == "H4", 1))
    results.append(("Scenario 5 (Cobbleton Senior Care Network, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Briarhollow Legal Aid Society, judgment)", scenario_6_answer.strip().lower() == "a", 1))
    results.append(("Scenario 7 (Ravensmere Community Health Alliance)", scenario_7_answer.strip().lower() == "b", 1))

    s8_key = {"H1", "H3", "H5"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Coldfen Transit Cooperative)", s8_given == s8_key, 1))

    return results


def main():
    print("Chapter 4 Practice Bank -- Score Report (REFERENCE SOLUTION)")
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
