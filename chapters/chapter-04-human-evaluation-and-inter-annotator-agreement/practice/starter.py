"""
Chapter 4 Practice Bank: Human Evaluation and Inter-Annotator Agreement

Eight short, independent scenarios, each its own fictional system -- none
of them Sedgemoor Legal Aid Collective/PlainNotice, Cresthaven Transit
Authority/RiderReply, or Nethergate Public Library Consortium/OverdueDraft
again. Each scenario is a few sentences and one judgment question. The
point isn't depth on one system (that's what the exercises did) -- it's
speed and accuracy across many different systems, the way a real
human-eval-process review actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

RECIPE = {
    "H1": "Write a concrete, example-anchored rater rubric before any rating begins.",
    "H2": "Calibrate raters against a shared reference set before independent rating.",
    "H3": "At least two independent raters rate every item; measure agreement with a chance-corrected statistic (kappa), not raw percent agreement alone.",
    "H4": "Route disagreements above a defined threshold to a real adjudication process, not a silent average.",
    "H5": "Re-check agreement on a fixed cadence going forward, to catch rater drift.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Oakhaven Tenant Advocacy Group: a lease-notice-summary
# drafter's only rater guidance is "rate 1-5 how helpful this looks to a
# tenant," with no mention of which specific lease terms must be present
# for a high score. Which recipe step does this violate?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: "H1".."H5"

# ---------------------------------------------------------------------------
# Scenario 2 -- Millrace Housing Cooperative: two raters were assigned to
# rate a maintenance-request-summary drafter's golden set, and started
# rating the real 30-item set independently the same afternoon they were
# assigned, with no shared practice set or discussion first. Which recipe
# step does this violate?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Fenbrook County Clerk's Office: a public-records-response
# drafter's team reports "95% raw agreement between our two raters" as
# proof their ground truth is solid, with no chance-corrected statistic
# computed alongside that number. Which recipe step does this violate?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Aldermarsh School District: an absence-excuse-letter
# drafter's team averages every rater disagreement, regardless of size --
# including several pairs that were 3-4 points apart on a 5-point scale --
# with no adjudicator and no defined threshold. Which recipe step does
# this violate?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Cobbleton Senior Care Network: a care-plan-
# summary drafter's team "re-checks agreement" every quarter by having the
# same two raters re-rate the SAME 8-item calibration set they originally
# calibrated on, rather than a fresh sample from the real golden set or
# recent production output. Does this count as a real H5 re-check, or does
# a real gap remain? Answer "yes" if it's an adequate re-check, "no" if a
# real gap remains.
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Briarhollow Legal Aid Society: two real,
# unequal gaps, only one fixable before a funding-review deadline: (a) an
# intake-summary drafter's team has no adjudication process at all --
# every disagreement, including several 3-4 point gaps, gets silently
# averaged, or (b) the online scheduling tool used to book rater
# calibration sessions recently changed vendors. Which is the
# higher-priority fix? Answer "a" or "b".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Ravensmere Community Health Alliance: a
# team has budget for one investment in a visit-summary drafter's
# human-rating process. Which of four candidates -- hiring more raters
# with no rubric or calibration in place, running a calibration session
# against a written rubric before independent rating begins, a prettier
# rating UI, or a faster turnaround SLA for raters -- most directly checks
# whether the resulting ground truth will actually be trustworthy? Answer
# with the option's letter: "a" (more raters, no rubric), "b" (calibration
# against a written rubric), "c" (prettier UI), or "d" (faster SLA).
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Coldfen Transit Cooperative: a
# delay-notification drafter's ground truth comes from a single rater,
# following no written rubric beyond a one-line verbal instruction, with
# no plan to ever add a second rater or re-check agreement over time. Name
# ALL THREE recipe steps most directly missing (as a list of three IDs,
# e.g. ["H1", "H2", "H3"]).
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of three recipe step IDs


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 4 Practice Bank -- Score Report")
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
