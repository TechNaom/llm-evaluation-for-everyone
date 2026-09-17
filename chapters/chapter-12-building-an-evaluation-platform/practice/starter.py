"""
Chapter 12 Practice Bank: Building an Evaluation Platform

Eight short, independent scenarios, each its own fictional system -- none of
them Thornquist Home Services Group, Maplecrest Municipal Transit
Authority/RiderReplyBot, or Larchfield Community Bank/LoanNoteDraft again.
Speed and accuracy across many systems, the way a real evaluation-platform
review pass actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

CONCEPT_TAXONOMY = {
    "dataset_versioning": "Detecting when a golden set has changed since a prior comparison point, via content hashing.",
    "run_registry": "Recording every eval run as an immutable, timestamped record instead of overwriting a single latest-score variable.",
    "drift_detection": "Checking whether a score DISTRIBUTION has shifted shape between two time windows, not just whether the mean moved.",
    "regression_gate": "An automatic, CI-style check for whether a candidate run is significantly worse than a recorded baseline.",
    "ownership_governance": "Assigning a named owner, alert threshold, and re-baseline cadence so the other checks actually get run and responded to.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Hollowfen Behavioral Health Partners: a teammate edits a
# single golden-set item's expected phrase to fix a wording issue, with no
# new version label and no announcement to the rest of the team. Which
# concept names this gap?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: one of CONCEPT_TAXONOMY's keys

# ---------------------------------------------------------------------------
# Scenario 2 -- Marrowick Grain & Feed Cooperative: the eval script writes
# its result to a single file named last_score.txt each time it runs,
# overwriting whatever number was there before. Last month's score is gone.
# Which concept names this gap?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Cairnhollow Independent Bookstore Guild: this week's mean
# score is nearly identical to last week's, but a bin-proportion comparison
# shows a meaningfully larger share of scores landing in the bottom bucket
# than before. Which concept catches this?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Cloverfen Dairy Cooperative: before merging a prompt
# change, nobody runs any automated check comparing the new prompt's
# scores against a recorded baseline with a significance test -- the team
# just eyeballs today's dashboard and decides it "looks fine." Which
# concept names the missing piece?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Ravenglass Ferry Authority: Team A built the
# full technical stack (dataset versioning, a run registry, drift
# detection, a regression gate) but assigned no owner to respond to any of
# it. Team B has a diligent named owner but built none of the technical
# infrastructure, relying on manually re-running an old script every few
# months. Based on this chapter's own DispatchNotes finding (missing
# ownership was the actual root cause the other three failures traced back
# to), which team's setup is RISKIER over a 6-month window? Answer "a" or
# "b".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Wickmere Home Warranty Group: a team logs one
# new live-captured eval run into their registry and, seeing it score well,
# concludes there's no drift in their product. Is a SINGLE new run, by
# itself, sufficient to rule out drift? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Faldstone Legal Document Services: a
# baseline run has mean_score=0.80. A candidate run has mean_score=0.75.
# Using this chapter's own is_regression() rule (candidate_mean <=
# baseline_mean - min_drop, with min_drop=0.03), is this flagged as a
# regression? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Grimsdale Regional Power Cooperative: a
# team (1) implemented content-hash dataset-version snapshots, (2) built an
# append-only run registry logging every eval run, and (3) never
# implemented any drift check or regression gate, and never assigned an
# owner. Name ALL concepts from CONCEPT_TAXONOMY that were ACTUALLY applied
# (not skipped) as a list, e.g. ["dataset_versioning"].
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of applied concept keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Hollowfen Behavioral Health Partners)", scenario_1_answer == "dataset_versioning", 1))
    results.append(("Scenario 2 (Marrowick Grain & Feed Cooperative)", scenario_2_answer == "run_registry", 1))
    results.append(("Scenario 3 (Cairnhollow Independent Bookstore Guild)", scenario_3_answer == "drift_detection", 1))
    results.append(("Scenario 4 (Cloverfen Dairy Cooperative)", scenario_4_answer == "regression_gate", 1))
    results.append(("Scenario 5 (Ravenglass Ferry Authority, judgment)", scenario_5_answer.strip().lower() == "a", 1))
    results.append(("Scenario 6 (Wickmere Home Warranty Group, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Faldstone Legal Document Services)", scenario_7_answer.strip().lower() == "yes", 1))

    s8_key = {"dataset_versioning", "run_registry"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Grimsdale Regional Power Cooperative)", s8_given == s8_key, 1))

    return results


def main():
    results = score()
    total_correct = sum(1 for _, ok, pts in results if ok)
    total_possible = sum(pts for _, _, pts in results)
    print("Chapter 12 Practice Bank -- Score Report")
    print("=" * 60)
    for label, ok, pts in results:
        print(f"{label}: {'PASS' if ok else 'FAIL'} ({pts if ok else 0}/{pts})")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_correct == total_possible:
        print("Perfect score -- every scenario correctly diagnosed.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
