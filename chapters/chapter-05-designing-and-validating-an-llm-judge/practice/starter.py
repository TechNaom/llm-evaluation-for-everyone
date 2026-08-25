"""
Chapter 5 Practice Bank: Designing and Validating an LLM Judge

Eight short, independent scenarios, each its own fictional system -- none
of them Pikeshire Regional Utilities Board/BillReply or Halden University
Financial Aid Office/AppealDraft again. Each scenario is a few sentences
and one judgment question. The point isn't depth on one system (that's
what the exercises did) -- it's speed and accuracy across many different
systems, the way a real judge-validation review actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

RECIPE = {
    "J1": "Translate the human rubric into a judge prompt with concrete scoring anchors tied to the same criteria a human rubric uses.",
    "J2": "Choose and justify a judge model deliberately -- cost, latency, and capability tradeoffs, not just whatever's already integrated.",
    "J3": "Validate the judge's scores against real human gold labels with a computed agreement statistic (correlation or kappa), not on rubric quality alone.",
    "J4": "Check the judge's own self-consistency across repeated calls on the same input before trusting a single run's scores.",
    "J5": "Flag known judge failure patterns (verbosity, position, self-preference bias) early, even before the full mitigation playbook.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Stonewell Credit Union: a loan-denial-explanation drafter's
# judge prompt is "Rate this explanation 1-5 for quality," with no mention
# of which specific regulatory disclosures a high score requires. Which
# recipe step does this violate?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: "J1".."J5"

# ---------------------------------------------------------------------------
# Scenario 2 -- Bellcross Home Health Agency: a care-visit-summary judge
# was picked because "it was already wired up for the team's chatbot," with
# no comparison of cost, latency, or accuracy against any local or hosted
# alternative. Which recipe step does this violate?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Kettlebrook Public Defenders Office: a case-note-drafting
# judge has been scoring every draft in production for six weeks. Nobody
# has ever compared its scores to the office's own golden-set gold labels.
# Which recipe step does this violate?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Dunbridge Regional Airport Authority: a passenger-complaint-
# response judge has only ever scored each item once -- nobody knows
# whether re-running the same item through the judge gives the same score.
# Which recipe step does this violate?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Longmere Veterans Support Network: a benefits-
# appeal-response judge's team ran a self-consistency check (J4) and found
# a tight score range across three repeats. They conclude the judge is
# fully validated and skip a separate check against human gold labels
# (J3). Does passing J4 alone make a separate J3 check unnecessary?
# Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Cloverdale Family Law Clinic: two real, unequal
# gaps, only one fixable before a board review deadline: (a) a custody-
# filing-summary judge has never been checked against human gold labels at
# all (J3 fully skipped), or (b) the judge's system prompt uses the word
# "great" once in an otherwise well-anchored rubric. Which is the
# higher-priority fix? Answer "a" or "b".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Rosemont Municipal Court: a team has
# budget for one investment in a court-notice-response judge. Which of
# four candidates -- a faster judge model with no rubric-grounding, a
# rubric-grounded judge prompt validated against real human gold labels
# with a computed correlation, a nicer score-display dashboard, or a
# larger context window for the judge model -- most directly checks
# whether the resulting judge scores can actually be trusted? Answer with
# the option's letter: "a" (faster model, no rubric), "b" (rubric-grounded
# + validated), "c" (nicer dashboard), or "d" (larger context window).
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Grovemont School District: a parent-
# communication-response judge uses a one-sentence vague prompt, has never
# been checked against human gold labels, and has never been re-run on the
# same item to check consistency. Name ALL THREE recipe steps most
# directly missing (as a list of three IDs, e.g. ["J1", "J2", "J3"]).
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of three recipe step IDs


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
