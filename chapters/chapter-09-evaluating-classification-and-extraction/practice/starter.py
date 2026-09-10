"""
Chapter 9 Practice Bank: Evaluating Classification and Extraction

Eight short, independent scenarios, each its own fictional system -- none of
them Vosswick Home Insurance/ClaimRoute, Nettlebridge Credit Union/
DisputeSort, or Quarrymont Municipal Utilities/ServiceRequestRoute again.
Speed and accuracy across many systems, the way a real classification-and-
extraction evaluation review pass actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

CONCEPT_TAXONOMY = {
    "macro_averaging": "Averaging per-class metrics with equal weight per class -- exposes a collapsed rare class.",
    "micro_averaging": "Pooling TP/FP/FN across all classes first, then computing one score -- equals accuracy for single-label multiclass.",
    "token_level_partial_match": "Scoring extraction as bag-of-tokens overlap, crediting formatting-only near-misses.",
    "threshold_selection": "Choosing a decision threshold to satisfy a stated business constraint, not a default cutoff.",
    "calibration": "Checking whether a stated confidence matches actual empirical accuracy.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Copperlane Logistics Cooperative: a shipment-status
# classifier's team wants an averaging scheme that treats every one of its
# 6 status categories as equally important, regardless of how many
# shipments fall into each one, to make sure a rare "damaged" category
# isn't hidden behind the common "in_transit" category. Which concept?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: one of CONCEPT_TAXONOMY's keys

# ---------------------------------------------------------------------------
# Scenario 2 -- Brackendale Veterinary Alliance: an intake-triage
# classifier's team reports an F1 score for their single-label 4-class
# system, and it comes out numerically identical to their reported overall
# accuracy. Which concept explains why that's expected, not a coincidence?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Harrowmere Public Transit Board: a route-code extraction
# step correctly identifies "RT-4471" but outputs "Route RT-4471" with an
# extra leading word, and the team's byte-exact scorer marks it completely
# wrong. Which concept is the fix?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Silverquill Publishing Collective: a manuscript-genre
# classifier's team wants to pick the confidence cutoff for auto-tagging
# such that at least 90% of auto-tagged items are confirmed correct, while
# tagging as many eligible manuscripts as possible. Which concept?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Marlowick Regional Airport: Team A's classifier
# has 96% overall accuracy and a macro F1 of 0.94 (both high, classes are
# roughly balanced). Team B's classifier has 96% overall accuracy and a
# macro F1 of 0.61 (large gap, one rare class is being missed heavily).
# Which team's classifier is more likely to have a hidden rare-class
# problem? Answer "a" or "b".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Cindergate Volunteer Ambulance Corps: a
# dispatch-priority flag currently uses a 0.5 confidence threshold picked
# by default, with no calibration check ever run. If the model turns out to
# be OVER-confident (its stated confidence is higher than its actual
# accuracy), does the model's TRUE precision at that threshold tend to be
# HIGHER or LOWER than the threshold's face-value confidence suggests?
# Answer "higher" or "lower".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "higher" or "lower"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Thistlebrook Community Bank: a
# fraud-alert classifier has these (true_label, confidence) pairs:
# [(1,0.9),(0,0.8),(1,0.7),(0,0.6),(1,0.5),(0,0.4),(0,0.3),(0,0.2)]
# At threshold 0.6, which of the four (precision, recall) pairs below is
# CORRECT: (a) (0.500, 0.667), (b) (1.000, 0.667), (c) (0.667, 1.000),
# (d) (0.500, 1.000)? Answer with the option's letter.
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Oakenfield School District: an
# enrollment-form extraction team (1) reported per-class precision/recall/
# F1 AND macro F1 for their category classifier, (2) scored their field
# extraction with byte-exact string match only, and (3) never checked
# calibration for their auto-approval confidence threshold. Name ALL
# concepts from CONCEPT_TAXONOMY that were ACTUALLY applied (not skipped)
# as a list, e.g. ["macro_averaging"].
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of applied concept keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Copperlane Logistics Cooperative)", scenario_1_answer == "macro_averaging", 1))
    results.append(("Scenario 2 (Brackendale Veterinary Alliance)", scenario_2_answer == "micro_averaging", 1))
    results.append(("Scenario 3 (Harrowmere Public Transit Board)", scenario_3_answer == "token_level_partial_match", 1))
    results.append(("Scenario 4 (Silverquill Publishing Collective)", scenario_4_answer == "threshold_selection", 1))
    results.append(("Scenario 5 (Marlowick Regional Airport, judgment)", scenario_5_answer.strip().lower() == "b", 1))
    results.append(("Scenario 6 (Cindergate Volunteer Ambulance Corps, judgment)", scenario_6_answer.strip().lower() == "lower", 1))
    results.append(("Scenario 7 (Thistlebrook Community Bank)", scenario_7_answer.strip().lower() == "a", 1))

    s8_key = {"macro_averaging"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Oakenfield School District)", s8_given == s8_key, 1))

    return results


def main():
    results = score()
    total_correct = sum(1 for _, ok, pts in results if ok)
    total_possible = sum(pts for _, _, pts in results)
    print("Chapter 9 Practice Bank -- Score Report")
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
