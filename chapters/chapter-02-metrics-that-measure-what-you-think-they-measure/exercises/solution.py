"""
Chapter 2 Exercises: Metrics That Measure What You Think They Measure -- REFERENCE SOLUTION

See starter.py for the full scenario description (Talus Peak Search and
Rescue's IncidentDraft) and task instructions. This file is the fully
filled-in reference and scores a perfect total when run.
"""

RECIPE = {
    "S1": "Match the metric family to the task's shape.",
    "S2": "Get a small set of real outputs with real human quality judgments.",
    "S3": "Compute a real correlation between the metric's scores and the human judgments.",
    "S4": "If more than one candidate metric is plausible, compare correlations side by side.",
    "S5": "Check whether the chosen metric could be gamed before trusting it in production.",
}

EXERCISE_1_FAILURES = {
    "wrong_family": (
        "IncidentDraft's after-action report narratives (open-ended, no "
        "single correct wording) are scored with exact string match "
        "against a fixed template report -- the same kind of mismatch "
        "Corvasse made in Chapter 1, applied to a new team."
    ),
    "no_human_ratings": (
        "The team computes an automatic similarity score for every "
        "report but has never once collected a real human team lead's "
        "quality rating on any of the reports to check the score against."
    ),
    "no_correlation_computed": (
        "The team looked at a handful of automatic scores next to a "
        "handful of reports that 'seemed fine' and concluded the metric "
        "was working -- no correlation statistic was ever computed "
        "between the metric's scores and any human rating."
    ),
    "single_candidate_only": (
        "The team has only ever tried one metric (a similarity score) "
        "and never compared it against any alternative, such as a "
        "targeted LLM judge, using the same human-labeled sample."
    ),
    "no_gaming_check": (
        "Nobody has ever tried to see whether a report could be revised "
        "to score higher without actually becoming a more accurate "
        "account of the mission -- before trusting the metric to gate a "
        "production rollout."
    ),
}

# Exercise 1: map each failure to its recipe step.
# - wrong_family: open-ended task scored with exact match -> S1
# - no_human_ratings: never collected real human quality ratings -> S2
# - no_correlation_computed: no correlation statistic ever computed -> S3
# - single_candidate_only: never compared against an alternative metric -> S4
# - no_gaming_check: never checked whether the metric could be gamed -> S5
exercise_1_answers = {
    "wrong_family": "S1",
    "no_human_ratings": "S2",
    "no_correlation_computed": "S3",
    "single_candidate_only": "S4",
    "no_gaming_check": "S5",
}

EXERCISE_2_PAIRS = [
    ("The team never collected real human ratings on real outputs (S2 skipped)", "No correlation statistic can ever actually be computed (S3 is impossible)"),
    ("The team's report-formatting template uses the wrong font size (unrelated)", "A metric's score can be gamed by keyword stuffing (S5 fails)"),
    ("The team only ever tried one candidate metric (S4 skipped)", "A worse-correlating metric gets shipped, unnoticed, because there was nothing to compare it against"),
]

# Exercise 2: recipe dependency reasoning.
# Pair 1: True -- without human ratings (S2), step S3's correlation
#   computation is literally impossible; there's nothing to correlate
#   against.
# Pair 2: False -- an unrelated formatting bug and a gaming vulnerability
#   are independent failures.
# Pair 3: True -- skipping S4 (comparing candidates) is exactly what lets
#   a worse-correlating metric ship unnoticed, the same shape of gap this
#   chapter's own live comparison (0.50 vs. 0.78) was built to catch.
exercise_2_answers = [True, False, True]

EXERCISE_3_TASKS = {
    "hazard_tag": "Assign each mission one hazard-type tag from a fixed eight-category taxonomy; currently scored with exact match.",
    "narrative_summary": "Draft the open-ended mission-narrative paragraph; currently scored with exact match against a template report.",
    "coordinate_extraction": "Extract the last-known-position coordinates and time from the radio log; currently scored with F1 over the extracted field values.",
    "severity_rating": "Draft a one-paragraph severity assessment for county records; currently scored with F1 word-overlap against a reference paragraph.",
}

# Exercise 3: task-shape matching.
# - hazard_tag: closed-answer, exact match is correct -> True
# - narrative_summary: open-ended, exact match is a mismatch -> False
# - coordinate_extraction: multi-field extraction, F1 is correct -> True
# - severity_rating: open-ended paragraph, F1 word-overlap is a mismatch
#   (same failure mode as Chapter 1's word-overlap F1 on ClaimBrief) -> False
exercise_3_answers = {
    "hazard_tag": True,
    "narrative_summary": False,
    "coordinate_extraction": True,
    "severity_rating": False,
}

EXERCISE_4_METRIC_SCORES = [0.9, 0.7, 0.8, 0.4, 0.6]
EXERCISE_4_HUMAN_SCORES = [5, 4, 5, 2, 3]

# Exercise 4: correlation arithmetic.
#   mean_x = 0.68 ; mean_y = 3.8
#   r = cov(x, y) / sqrt(var_x * var_y) = 0.98 (rounded to 2 decimals)
_n = len(EXERCISE_4_METRIC_SCORES)
_mean_x = sum(EXERCISE_4_METRIC_SCORES) / _n
_mean_y = sum(EXERCISE_4_HUMAN_SCORES) / _n
_cov = sum((x - _mean_x) * (y - _mean_y) for x, y in zip(EXERCISE_4_METRIC_SCORES, EXERCISE_4_HUMAN_SCORES))
_var_x = sum((x - _mean_x) ** 2 for x in EXERCISE_4_METRIC_SCORES)
_var_y = sum((y - _mean_y) ** 2 for y in EXERCISE_4_HUMAN_SCORES)
exercise_4_r = round(_cov / (_var_x ** 0.5 * _var_y ** 0.5), 2)

# Exercise 5: reclassify the task's shape, choose a fitting metric family,
# then validate it against real human ratings -- the actual fix, and the
# opposite of blindly trusting a "smarter-sounding" replacement metric
# unvalidated.
exercise_5_answer = "b"

EXERCISE_6_TASKS = {
    "route_classification": "Classify which of four rescue-team routes was used for a mission.",
    "gear_list_extraction": "Extract the list of gear items mentioned in the radio log.",
    "debrief_paragraph": "Draft a one-paragraph debrief summary of what happened on the mission.",
}

# Exercise 6: task-shape assignment.
exercise_6_answers = {
    "route_classification": "exact match",
    "gear_list_extraction": "F1",
    "debrief_paragraph": "semantic-similarity/LLM-judge",
}

# Exercise 7: a concrete validation step needs both an action and a
# statistic -- "collect human ratings and compute Pearson correlation"
# names both.
exercise_7_validation_step = (
    "Collect real team-lead quality ratings on a sample of narrative "
    "reports, and compute the Pearson correlation between the candidate "
    "metric's scores and those ratings before trusting the metric for a "
    "rollout decision."
)

# Exercise 8: all five recipe steps were considered across Exercises 1-7
# above.
exercise_8_considered = {"S1", "S2", "S3", "S4", "S5"}


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def score_exercise_1():
    key = {
        "wrong_family": "S1",
        "no_human_ratings": "S2",
        "no_correlation_computed": "S3",
        "single_candidate_only": "S4",
        "no_gaming_check": "S5",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = [True, False, True]
    correct = sum(
        1 for i, v in enumerate(key)
        if i < len(exercise_2_answers) and exercise_2_answers[i] is v
    )
    return correct, len(key)


def score_exercise_3():
    key = {
        "hazard_tag": True,
        "narrative_summary": False,
        "coordinate_extraction": True,
        "severity_rating": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_3_answers.get(k) is v)
    return correct, len(key)


def score_exercise_4():
    n = len(EXERCISE_4_METRIC_SCORES)
    mean_x = sum(EXERCISE_4_METRIC_SCORES) / n
    mean_y = sum(EXERCISE_4_HUMAN_SCORES) / n
    cov = sum((x - mean_x) * (y - mean_y) for x, y in zip(EXERCISE_4_METRIC_SCORES, EXERCISE_4_HUMAN_SCORES))
    var_x = sum((x - mean_x) ** 2 for x in EXERCISE_4_METRIC_SCORES)
    var_y = sum((y - mean_y) ** 2 for y in EXERCISE_4_HUMAN_SCORES)
    expected_r = round(cov / (var_x ** 0.5 * var_y ** 0.5), 2)
    correct = 1 if exercise_4_r is not None and abs(exercise_4_r - expected_r) < 0.01 else 0
    return correct, 1


def score_exercise_5():
    correct = 1 if exercise_5_answer.strip().lower() == "b" else 0
    return correct, 1


def score_exercise_6():
    key = {
        "route_classification": "exact match",
        "gear_list_extraction": "f1",
        "debrief_paragraph": "semantic-similarity/llm-judge",
    }
    correct = 0
    for k, v in key.items():
        given = exercise_6_answers.get(k, "").strip().lower().replace(" ", "").replace("-", "")
        target = v.replace(" ", "").replace("-", "")
        if given == target or (v == "f1" and given == "f1") or (v.startswith("semantic") and "semantic" in given):
            correct += 1
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_validation_step.lower()
    action_words = ["compare", "check", "calibrate", "validate", "test", "sample", "review", "measure", "collect"]
    stat_words = ["correlation", "pearson", "r=", "kappa", "agreement", "precision", "recall", "f1", "confidence", "significance"]
    has_action = any(w in text for w in action_words)
    has_stat = any(w in text for w in stat_words)
    correct = int(has_action) + int(has_stat)
    return correct, 2


def score_exercise_8():
    all_five = set(RECIPE.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map failures to recipe steps", score_exercise_1),
        ("Exercise 2 -- recipe dependency reasoning", score_exercise_2),
        ("Exercise 3 -- task-shape matching", score_exercise_3),
        ("Exercise 4 -- correlation arithmetic", score_exercise_4),
        ("Exercise 5 -- choosing the right first fix", score_exercise_5),
        ("Exercise 6 -- task-shape assignment", score_exercise_6),
        ("Exercise 7 -- concrete validation step", score_exercise_7),
        ("Exercise 8 -- full-recipe completeness check", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 2 Exercises -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    print(f"Correlation computed: {exercise_4_r}")


if __name__ == "__main__":
    main()
