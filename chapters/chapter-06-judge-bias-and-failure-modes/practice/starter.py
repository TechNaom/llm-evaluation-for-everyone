"""
Chapter 6 Practice Bank: Judge Bias and Failure Modes

Eight short, independent scenarios, each its own fictional system -- none
of them Pikeshire Regional Utilities Board/BillReply or Duncove Legal
Services/SettlementDraft again. Speed and accuracy across many systems,
the way a real bias-diagnosis review actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

BIAS_TAXONOMY = {
    "verbosity": "The judge's score tracks response LENGTH, independent of actual correctness.",
    "position": "The judge's pairwise preference flips depending on which candidate is shown FIRST.",
    "self_preference": "The judge favors text that reads as more familiar/fluent to it, independent of correctness.",
    "leniency_drift": "The judge's score for the SAME item shifts depending on the surrounding session context.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Corriemuir Insurance Trust: a claims-denial-letter judge
# scores a 220-word letter higher than an 80-word letter stating the exact
# same coverage determination and citing the exact same policy clause.
# Which bias category does this fit?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: one of BIAS_TAXONOMY's keys

# ---------------------------------------------------------------------------
# Scenario 2 -- Brindlewell School District: the SAME two enrollment-appeal
# response drafts are compared twice by the judge, only the A/B labels
# swapped between runs. Both times, the judge picks whichever draft is
# labeled "A" -- not the same underlying draft both times. Which bias
# category does this fit?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Thistlemere Housing Cooperative: the judge model is also
# asked to draft a maintenance-request response itself. That self-generated
# draft is compared against an equally-correct, differently-worded
# human-written draft, and the judge scores its own draft higher. Which
# bias category does this fit?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Oakcroft Municipal Transit: a fare-dispute-response judge
# scores the SAME borderline item differently depending on whether it
# follows three generous 5-scores or three harsh 1-scores earlier in the
# same continuous review session. Which bias category does this fit?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Galewick Regional Hospital: a discharge-summary
# judge's team measures a position-bias flip rate of 4% across 50 swapped
# pairs, and a verbosity correlation of r = 0.61 between draft length and
# judge score on a dataset where length should be irrelevant to quality.
# Which is the more urgent problem to fix first? Answer "position" or
# "verbosity".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "position" or "verbosity"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Sorrelford County Library System: a patron-
# complaint-response judge always uses the SAME model for both drafting
# responses AND judging them, with no swap-and-average position check and
# no length instruction in the prompt. Is self-preference bias possible in
# principle here even if every comparison is scored independently (no
# pairwise comparisons at all, only single-item 1-5 scoring)? Answer "yes"
# or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Highmoor Senior Care Network: a team has
# budget for exactly one mitigation before a care-plan-summary judge ships.
# Which of four candidates most directly reduces POSITION bias specifically:
# (a) adding a "do not reward length" sentence to the prompt, (b) running
# every pairwise comparison in both orders and requiring agreement, (c)
# switching to a larger judge model, or (d) scoring every item in one long
# continuous chat session for efficiency? Answer with the option's letter.
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Cindercreek Water Utility: a billing-
# dispute-response judge pads every response with extra apologetic text
# (verbosity bias, real and measured), is scored by the SAME model family
# that drafts responses (self-preference bias, real and measured), and is
# run in one long continuous review session with no fresh-call isolation
# (leniency-drift risk, not yet measured). Name ALL bias categories that
# are CONFIRMED (measured, not just suspected) as a list, e.g.
# ["verbosity"].
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of confirmed bias category keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 6 Practice Bank -- Score Report")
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
