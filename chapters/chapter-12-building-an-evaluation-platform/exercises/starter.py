"""
Chapter 12 Exercises: Building an Evaluation Platform

Scenario for these exercises (deliberately different from the lesson's
Thornquist Home Services Group hook, so you apply the evaluation-platform
toolkit fresh, not just recall the lesson's answers):

    Maplecrest Municipal Transit Authority is a fictional regional transit
    agency. RiderReplyBot answers rider questions about routes, delays,
    and fare disputes. The agency's eval team built a correct golden-set
    eval at launch (Chapters 1-11's own discipline) but has no shared
    infrastructure across it: no dataset versioning, no run registry, no
    drift check, and no regression gate.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

CONCEPT_TAXONOMY = {
    "dataset_versioning": "Detecting when a golden set has changed since a prior comparison point, via content hashing rather than trusting an unstated claim that it stayed the same.",
    "run_registry": "Recording every eval run as an immutable, timestamped record instead of overwriting a single latest-score variable.",
    "drift_detection": "Checking whether a score DISTRIBUTION has shifted shape between two time windows, not just whether the mean moved.",
    "regression_gate": "An automatic, CI-style check for whether a candidate run is significantly worse than a recorded baseline.",
    "ownership_governance": "Assigning a named owner, alert threshold, and re-baseline cadence so the other checks actually get run and responded to.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five RiderReplyBot situations to the single concept
# (from CONCEPT_TAXONOMY's keys) that best explains each one.
# ---------------------------------------------------------------------------
EXERCISE_1_SITUATIONS = {
    "typo_fix_no_bump": (
        "A teammate edits the expected answer text for three golden-set "
        "items to fix a typo, with no new version label and no announcement."
    ),
    "overwritten_latest_score": (
        "RiderReplyBot's eval script prints a mean score to the terminal "
        "each time it runs, but nothing saves last week's number anywhere "
        "-- only today's run is ever visible."
    ),
    "same_mean_different_shape": (
        "This week's mean score is nearly identical to last week's, but "
        "the score distribution shifted from 'mostly high scores' to 'a "
        "mix of very high and much lower scores.'"
    ),
    "nobody_gets_paged": (
        "RiderReplyBot's fare-dispute eval has been failing its own "
        "internal threshold for two weeks, but no alert fired and no "
        "person is assigned to respond to it."
    ),
    "automatic_significance_check": (
        "Before merging a prompt change, a script automatically compares "
        "the new prompt's scores against last release's recorded baseline "
        "and blocks the merge if the drop is statistically significant."
    ),
}

# TODO 1: fill in the concept key (e.g. "drift_detection") for each
# situation above that fits one of the five CONCEPT_TAXONOMY keys.
exercise_1_answers = {
    "typo_fix_no_bump": "",             # TODO
    "overwritten_latest_score": "",     # TODO
    "same_mean_different_shape": "",    # TODO
    "nobody_gets_paged": "",            # TODO
    "automatic_significance_check": "", # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Mechanism-to-concept matching. For each mechanism
# description below, name the concept category (from CONCEPT_TAXONOMY's
# keys) it belongs to.
# ---------------------------------------------------------------------------
EXERCISE_2_MECHANISMS = {
    "content_hash_snapshot": "Hash every golden-set item, then hash the sorted set of item hashes into one version fingerprint.",
    "append_only_log": "Append every eval run's record to a growing log rather than replacing a single stored value.",
    "bin_proportion_comparison": "Bin scores into buckets and compare the proportion of scores in each bucket between two time windows.",
    "baseline_vs_candidate_significance_test": "Run a statistical significance test between a candidate run's scores and a recorded baseline run's scores.",
    "named_alert_threshold": "Record a specific person's name, an alert threshold, and how often the eval set should be re-baselined.",
}

# TODO 2: fill in the concept category key each mechanism above most
# directly belongs to.
exercise_2_answers = {
    "content_hash_snapshot": "",                     # TODO
    "append_only_log": "",                           # TODO
    "bin_proportion_comparison": "",                 # TODO
    "baseline_vs_candidate_significance_test": "",   # TODO
    "named_alert_threshold": "",                     # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: dataset-version diffing) -- implement
# dataset_changed() and changed_item_ids() from precomputed item hashes.
# ---------------------------------------------------------------------------
HASH_SNAPSHOTS = [
    {
        "id": "D1_no_change",
        "before": {"r-01": "aa11", "r-02": "bb22", "r-03": "cc33"},
        "after": {"r-01": "aa11", "r-02": "bb22", "r-03": "cc33"},
    },
    {
        "id": "D2_one_item_edited",
        "before": {"r-01": "aa11", "r-02": "bb22", "r-03": "cc33"},
        "after": {"r-01": "aa11", "r-02": "bb99", "r-03": "cc33"},
    },
    {
        "id": "D3_two_items_edited",
        "before": {"r-01": "aa11", "r-02": "bb22", "r-03": "cc33", "r-04": "dd44"},
        "after": {"r-01": "aa11", "r-02": "bb99", "r-03": "cc99", "r-04": "dd44"},
    },
    {
        "id": "D4_no_change_larger",
        "before": {"r-01": "aa11", "r-02": "bb22", "r-03": "cc33", "r-04": "dd44", "r-05": "ee55"},
        "after": {"r-01": "aa11", "r-02": "bb22", "r-03": "cc33", "r-04": "dd44", "r-05": "ee55"},
    },
    {
        "id": "D5_all_edited",
        "before": {"r-01": "aa11", "r-02": "bb22"},
        "after": {"r-01": "aa99", "r-02": "bb99"},
    },
]


def dataset_changed(hashes_before: dict, hashes_after: dict) -> bool:
    """TODO 3a: return True if ANY item id present in both dicts has a
    different hash value between hashes_before and hashes_after."""
    return False  # TODO: replace with real computed bool


def changed_item_ids(hashes_before: dict, hashes_after: dict) -> list:
    """TODO 3b: return a SORTED list of item ids present in both dicts
    whose hash value differs between hashes_before and hashes_after."""
    return []  # TODO: replace with real computed sorted list


exercise_3_changed_flags = {
    s["id"]: dataset_changed(s["before"], s["after"]) for s in HASH_SNAPSHOTS
}
exercise_3_changed_ids = {
    s["id"]: changed_item_ids(s["before"], s["after"]) for s in HASH_SNAPSHOTS
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: distribution binning) -- implement
# bin_proportions() for 3 RiderReplyBot score batches.
# ---------------------------------------------------------------------------
SCORE_BATCHES = {
    "E1_all_high": [0.95, 0.92, 0.91, 0.96, 0.93, 0.94, 0.90, 0.97, 0.92, 0.95],
    "E2_all_low": [0.15, 0.12, 0.18, 0.11, 0.14, 0.16, 0.13, 0.17, 0.10, 0.19],
    "E3_evenly_spread": [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],
}


def bin_proportions(scores: list, n_bins: int = 5) -> list:
    """TODO 4: bin scores into n_bins equal-width buckets across [0, 1]
    (bucket i covers [i/n_bins, (i+1)/n_bins), with the top bucket also
    including a score of exactly 1.0). Return a list of length n_bins
    where element i is the PROPORTION (count / total) of scores landing
    in bucket i. Hint: bucket index for a score s is
    min(int(s * n_bins), n_bins - 1)."""
    return [0.0] * n_bins  # TODO: replace with real computed proportions


exercise_4_proportions = {
    key: bin_proportions(scores, n_bins=5) for key, scores in SCORE_BATCHES.items()
}

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: a simplified regression gate) -- implement
# is_regression() for 5 baseline/candidate mean-score pairs.
# ---------------------------------------------------------------------------
REGRESSION_PAIRS = [
    {"id": "F1_no_change", "baseline_mean": 0.85, "candidate_mean": 0.85},
    {"id": "F2_small_noise", "baseline_mean": 0.85, "candidate_mean": 0.83},
    {"id": "F3_real_drop", "baseline_mean": 0.85, "candidate_mean": 0.74},
    {"id": "F4_improvement", "baseline_mean": 0.80, "candidate_mean": 0.88},
    {"id": "F5_borderline", "baseline_mean": 0.85, "candidate_mean": 0.815},
]


def is_regression(baseline_mean: float, candidate_mean: float, min_drop: float = 0.03) -> bool:
    """TODO 5: a simplified regression check (no significance test --
    that's Chapter 8's own machinery, reused as-is in the lesson). Return
    True if candidate_mean is AT LEAST min_drop below baseline_mean, i.e.
    candidate_mean <= baseline_mean - min_drop."""
    return False  # TODO: replace with real computed bool


exercise_5_flags = {
    p["id"]: is_regression(p["baseline_mean"], p["candidate_mean"]) for p in REGRESSION_PAIRS
}

# ---------------------------------------------------------------------------
# Exercise 6 -- Concept-to-gap full mapping. Fill in the CONCEPT_TAXONOMY
# key that is the SINGLE best-fit concept for each of the three fresh gaps.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "no_history_to_compare": "Maplecrest's eval team can tell you today's score but cannot tell you what last month's score was, because nothing was ever saved.",
    "silent_dataset_drift": "Two golden-set items were hand-edited last quarter with no record of it, and nobody can say whether a later score change was the model or the golden set moving.",
    "nobody_owns_the_fare_dispute_eval": "The fare-dispute eval was built by a contractor who has since left; no current employee is assigned to run or respond to it.",
}

# TODO 6: fill in the concept category key for each gap above.
exercise_6_answers = {
    "no_history_to_compare": "",             # TODO
    "silent_dataset_drift": "",               # TODO
    "nobody_owns_the_fare_dispute_eval": "",  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete action) -- Name ONE concrete action
# Maplecrest's team should take before trusting RiderReplyBot's eval
# numbers as still valid six months after launch. Must name both a
# concrete ACTION (a specific check to run) and a concrete METRIC/TOOL
# used to run it.
# ---------------------------------------------------------------------------
exercise_7_action = ""  # TODO: one concrete sentence

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting a
# reported "RiderReplyBot's eval is production-grade" claim, confirm every
# concept was at least considered. Fill in exercise_8_considered with all 5
# CONCEPT_TAXONOMY keys you considered while working through Exercises 1-7.
# ---------------------------------------------------------------------------
exercise_8_considered = set()  # TODO: add all 5 concept keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def _expected_dataset_changed(before, after):
    return any(after.get(k) != v for k, v in before.items() if k in after)


def _expected_changed_item_ids(before, after):
    return sorted(k for k, v in before.items() if k in after and after[k] != v)


def _expected_bin_proportions(scores, n_bins=5):
    counts = [0] * n_bins
    for s in scores:
        idx = min(int(s * n_bins), n_bins - 1)
        counts[idx] += 1
    total = len(scores)
    return [c / total for c in counts]


def _expected_is_regression(baseline_mean, candidate_mean, min_drop=0.03):
    return candidate_mean <= baseline_mean - min_drop


def score_exercise_1():
    key = {
        "typo_fix_no_bump": "dataset_versioning",
        "overwritten_latest_score": "run_registry",
        "same_mean_different_shape": "drift_detection",
        "nobody_gets_paged": "ownership_governance",
        "automatic_significance_check": "regression_gate",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "content_hash_snapshot": "dataset_versioning",
        "append_only_log": "run_registry",
        "bin_proportion_comparison": "drift_detection",
        "baseline_vs_candidate_significance_test": "regression_gate",
        "named_alert_threshold": "ownership_governance",
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) == v)
    return correct, len(key)


def score_exercise_3():
    correct = 0
    total = 0
    for s in HASH_SNAPSHOTS:
        expected_flag = _expected_dataset_changed(s["before"], s["after"])
        expected_ids = _expected_changed_item_ids(s["before"], s["after"])
        if exercise_3_changed_flags.get(s["id"]) == expected_flag:
            correct += 1
        total += 1
        if exercise_3_changed_ids.get(s["id"]) == expected_ids:
            correct += 1
        total += 1
    return correct, total


def score_exercise_4():
    correct = 0
    for key, scores in SCORE_BATCHES.items():
        expected = _expected_bin_proportions(scores, n_bins=5)
        got = exercise_4_proportions.get(key)
        if got and len(got) == 5 and all(abs(g - e) < 1e-9 for g, e in zip(got, expected)):
            correct += 1
    return correct, len(SCORE_BATCHES)


def score_exercise_5():
    correct = 0
    for p in REGRESSION_PAIRS:
        expected = _expected_is_regression(p["baseline_mean"], p["candidate_mean"])
        if exercise_5_flags.get(p["id"]) == expected:
            correct += 1
    return correct, len(REGRESSION_PAIRS)


def score_exercise_6():
    key = {
        "no_history_to_compare": "run_registry",
        "silent_dataset_drift": "dataset_versioning",
        "nobody_owns_the_fare_dispute_eval": "ownership_governance",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_action.lower()
    action_words = ["version", "hash", "log", "registry", "drift", "regression", "gate", "owner", "baseline"]
    metric_words = ["psi", "permutation", "significance", "p-value", "p value", "threshold", "cadence"]
    has_action = any(w in text for w in action_words)
    has_metric = any(w in text for w in metric_words)
    return int(has_action) + int(has_metric), 2


def score_exercise_8():
    all_five = set(CONCEPT_TAXONOMY.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map situations to platform concepts", score_exercise_1),
        ("Exercise 2 -- mechanism-to-concept matching", score_exercise_2),
        ("Exercise 3 -- dataset-version diffing", score_exercise_3),
        ("Exercise 4 -- distribution binning", score_exercise_4),
        ("Exercise 5 -- simplified regression gate", score_exercise_5),
        ("Exercise 6 -- concept-to-gap full mapping", score_exercise_6),
        ("Exercise 7 -- concrete platform-hardening action", score_exercise_7),
        ("Exercise 8 -- full-taxonomy completeness check", score_exercise_8),
    ]
    total_correct = 0
    total_possible = 0
    print("Chapter 12 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every concept correctly applied.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
