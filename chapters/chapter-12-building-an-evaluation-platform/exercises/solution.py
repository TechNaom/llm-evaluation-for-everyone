"""
Chapter 12 Exercises: Building an Evaluation Platform -- SOLUTION

Scenario: Maplecrest Municipal Transit Authority / RiderReplyBot.
See starter.py's own docstring for the full scenario description.
"""

CONCEPT_TAXONOMY = {
    "dataset_versioning": "Detecting when a golden set has changed since a prior comparison point, via content hashing rather than trusting an unstated claim that it stayed the same.",
    "run_registry": "Recording every eval run as an immutable, timestamped record instead of overwriting a single latest-score variable.",
    "drift_detection": "Checking whether a score DISTRIBUTION has shifted shape between two time windows, not just whether the mean moved.",
    "regression_gate": "An automatic, CI-style check for whether a candidate run is significantly worse than a recorded baseline.",
    "ownership_governance": "Assigning a named owner, alert threshold, and re-baseline cadence so the other checks actually get run and responded to.",
}

# ---------------------------------------------------------------------------
# Exercise 1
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

exercise_1_answers = {
    "typo_fix_no_bump": "dataset_versioning",
    "overwritten_latest_score": "run_registry",
    "same_mean_different_shape": "drift_detection",
    "nobody_gets_paged": "ownership_governance",
    "automatic_significance_check": "regression_gate",
}

# ---------------------------------------------------------------------------
# Exercise 2
# ---------------------------------------------------------------------------
EXERCISE_2_MECHANISMS = {
    "content_hash_snapshot": "Hash every golden-set item, then hash the sorted set of item hashes into one version fingerprint.",
    "append_only_log": "Append every eval run's record to a growing log rather than replacing a single stored value.",
    "bin_proportion_comparison": "Bin scores into buckets and compare the proportion of scores in each bucket between two time windows.",
    "baseline_vs_candidate_significance_test": "Run a statistical significance test between a candidate run's scores and a recorded baseline run's scores.",
    "named_alert_threshold": "Record a specific person's name, an alert threshold, and how often the eval set should be re-baselined.",
}

exercise_2_answers = {
    "content_hash_snapshot": "dataset_versioning",
    "append_only_log": "run_registry",
    "bin_proportion_comparison": "drift_detection",
    "baseline_vs_candidate_significance_test": "regression_gate",
    "named_alert_threshold": "ownership_governance",
}

# ---------------------------------------------------------------------------
# Exercise 3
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
    return any(hashes_after.get(k) != v for k, v in hashes_before.items() if k in hashes_after)


def changed_item_ids(hashes_before: dict, hashes_after: dict) -> list:
    return sorted(k for k, v in hashes_before.items() if k in hashes_after and hashes_after[k] != v)


exercise_3_changed_flags = {
    s["id"]: dataset_changed(s["before"], s["after"]) for s in HASH_SNAPSHOTS
}
exercise_3_changed_ids = {
    s["id"]: changed_item_ids(s["before"], s["after"]) for s in HASH_SNAPSHOTS
}

# ---------------------------------------------------------------------------
# Exercise 4
# ---------------------------------------------------------------------------
SCORE_BATCHES = {
    "E1_all_high": [0.95, 0.92, 0.91, 0.96, 0.93, 0.94, 0.90, 0.97, 0.92, 0.95],
    "E2_all_low": [0.15, 0.12, 0.18, 0.11, 0.14, 0.16, 0.13, 0.17, 0.10, 0.19],
    "E3_evenly_spread": [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],
}


def bin_proportions(scores: list, n_bins: int = 5) -> list:
    counts = [0] * n_bins
    for s in scores:
        idx = min(int(s * n_bins), n_bins - 1)
        counts[idx] += 1
    total = len(scores)
    return [c / total for c in counts]


exercise_4_proportions = {
    key: bin_proportions(scores, n_bins=5) for key, scores in SCORE_BATCHES.items()
}

# ---------------------------------------------------------------------------
# Exercise 5
# ---------------------------------------------------------------------------
REGRESSION_PAIRS = [
    {"id": "F1_no_change", "baseline_mean": 0.85, "candidate_mean": 0.85},
    {"id": "F2_small_noise", "baseline_mean": 0.85, "candidate_mean": 0.83},
    {"id": "F3_real_drop", "baseline_mean": 0.85, "candidate_mean": 0.74},
    {"id": "F4_improvement", "baseline_mean": 0.80, "candidate_mean": 0.88},
    {"id": "F5_borderline", "baseline_mean": 0.85, "candidate_mean": 0.815},
]


def is_regression(baseline_mean: float, candidate_mean: float, min_drop: float = 0.03) -> bool:
    return candidate_mean <= baseline_mean - min_drop


exercise_5_flags = {
    p["id"]: is_regression(p["baseline_mean"], p["candidate_mean"]) for p in REGRESSION_PAIRS
}

# ---------------------------------------------------------------------------
# Exercise 6
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "no_history_to_compare": "Maplecrest's eval team can tell you today's score but cannot tell you what last month's score was, because nothing was ever saved.",
    "silent_dataset_drift": "Two golden-set items were hand-edited last quarter with no record of it, and nobody can say whether a later score change was the model or the golden set moving.",
    "nobody_owns_the_fare_dispute_eval": "The fare-dispute eval was built by a contractor who has since left; no current employee is assigned to run or respond to it.",
}

exercise_6_answers = {
    "no_history_to_compare": "run_registry",
    "silent_dataset_drift": "dataset_versioning",
    "nobody_owns_the_fare_dispute_eval": "ownership_governance",
}

# ---------------------------------------------------------------------------
# Exercise 7
# ---------------------------------------------------------------------------
exercise_7_action = (
    "Version-hash RiderReplyBot's golden set today, log every future eval "
    "run's raw scores into an append-only registry, and run a PSI drift "
    "check plus a regression gate against a recorded baseline before "
    "merging the next prompt change."
)

# ---------------------------------------------------------------------------
# Exercise 8
# ---------------------------------------------------------------------------
exercise_8_considered = {
    "dataset_versioning",
    "run_registry",
    "drift_detection",
    "regression_gate",
    "ownership_governance",
}


# ===========================================================================
# Scoring harness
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
