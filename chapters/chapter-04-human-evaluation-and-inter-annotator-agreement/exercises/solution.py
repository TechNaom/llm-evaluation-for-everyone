"""
Chapter 4 Exercises: Human Evaluation and Inter-Annotator Agreement -- REFERENCE SOLUTION

See starter.py for the full scenario description (Cresthaven Transit
Authority's RiderReply) and task instructions. This file is the fully
filled-in reference and scores a perfect total when run.
"""

RECIPE = {
    "H1": "Write a concrete, example-anchored rater rubric before any rating begins.",
    "H2": "Calibrate raters against a shared reference set before independent rating.",
    "H3": "At least two independent raters rate every item; measure agreement with a chance-corrected statistic (kappa), not raw percent agreement alone.",
    "H4": "Route disagreements above a defined threshold to a real adjudication process, not a silent average.",
    "H5": "Re-check agreement on a fixed cadence going forward, to catch rater drift.",
}

EXERCISE_1_FAILURES = {
    "vague_instruction": (
        "The only guidance supervisors got was 'rate the response 1-5 "
        "based on how satisfied the rider would probably be' -- no "
        "mention of what the response is actually required to contain."
    ),
    "no_dry_run": (
        "Two supervisors were assigned to rate the same complaints, but "
        "started rating the real dataset independently the same day they "
        "were assigned, with no shared practice set or discussion first."
    ),
    "single_number_only": (
        "The team reports '91% of ratings from the two supervisors "
        "matched exactly' as proof the process is solid, with no "
        "chance-corrected statistic computed alongside that number."
    ),
    "silent_averaging": (
        "Whenever the two supervisors' scores differed by any amount, "
        "the team just averaged the two numbers and moved on, even for "
        "pairs that were 4 points apart on a 5-point scale."
    ),
    "no_recheck": (
        "The agreement statistic was computed once, eight months ago, "
        "and has never been recomputed since, even though one of the two "
        "original supervisors has since left the team."
    ),
}

# Exercise 1: map each failure to its recipe step.
# - vague_instruction: guidance names nothing concrete or checkable -> H1
#   (a rubric problem, not a calibration or agreement problem)
# - no_dry_run: two raters go straight to independent rating with no
#   shared reference-set discussion first -> H2
# - single_number_only: raw percent agreement reported with no
#   chance-corrected statistic alongside it -> H3
# - silent_averaging: disagreements averaged away with no threshold or
#   adjudicator, even at 4 points apart -> H4
# - no_recheck: agreement computed once and never revisited despite a
#   staffing change -> H5
exercise_1_answers = {
    "vague_instruction": "H1",
    "no_dry_run": "H2",
    "single_number_only": "H3",
    "silent_averaging": "H4",
    "no_recheck": "H5",
}

EXERCISE_2_PAIRS = [
    ("No written rubric exists (H1 skipped)", "A calibration session (H2) has nothing concrete to calibrate raters against"),
    ("The transit agency's bus fleet was repainted a new color (unrelated)", "Two raters' kappa on complaint-response ratings drops this quarter"),
    ("Disagreements are silently averaged instead of adjudicated (H4 skipped)", "A systematic bias shared by neither rater alone stays invisible in the final ground truth"),
]

# Exercise 2: recipe dependency reasoning.
# Pair 1: True -- without a rubric (H1), a calibration session (H2) has no
#   concrete criteria to discuss disagreements against.
# Pair 2: False -- a fleet repaint and a kappa drop are unrelated.
# Pair 3: True -- silent averaging (H4 skipped) is exactly what lets a
#   shared bias in the final ground truth go undetected, the same
#   mechanism the lesson's own Sedgemoor adjudication step demonstrated.
exercise_2_answers = [True, False, True]

EXERCISE_3_CONFUSION = {
    1: {1: 3, 2: 1, 3: 0},
    2: {1: 1, 2: 4, 3: 1},
    3: {1: 0, 2: 1, 3: 1},
}
EXERCISE_3_CATEGORIES = [1, 2, 3]


def cohens_kappa_from_confusion(confusion: dict, categories: list) -> float:
    """General multiclass Cohen's kappa, same formula as the lesson's
    cohens_kappa_multiclass: observed agreement is the diagonal sum over
    n, expected agreement is the sum of each category's row-marginal
    times column-marginal, and kappa is (p_o - p_e) / (1 - p_e)."""
    n = sum(sum(row.values()) for row in confusion.values())
    p_observed = sum(confusion[c][c] for c in categories) / n
    a_marginal = {c: sum(confusion[c].values()) / n for c in categories}
    b_marginal = {c: sum(confusion[r][c] for r in categories) / n for c in categories}
    p_expected = sum(a_marginal[c] * b_marginal[c] for c in categories)
    if p_expected == 1.0:
        return 1.0 if p_observed == 1.0 else 0.0
    return (p_observed - p_expected) / (1 - p_expected)


exercise_3_kappa = cohens_kappa_from_confusion(EXERCISE_3_CONFUSION, EXERCISE_3_CATEGORIES)

# Exercise 4: weighted vs. unweighted reasoning.
# Pattern A's disagreements are all near-misses (1 point apart on a 1-5
# scale) -- linear weighting gives those substantial partial credit, so
# weighted kappa rises a lot relative to unweighted. Pattern B's
# disagreements are all opposite-ends (4 points apart) -- linear
# weighting gives those almost no credit (weight near 0), so weighted
# kappa stays close to unweighted. The bigger unweighted-vs-weighted gap
# belongs to Pattern A.
exercise_4_answer = "A"

EXERCISE_5_PAIRS = {
    "FC-1": {"priya": 5, "wes": 4},
    "FC-2": {"priya": 5, "wes": 2},
    "FC-3": {"priya": 3, "wes": 1},
    "FC-4": {"priya": 2, "wes": 2},
    "FC-5": {"priya": 1, "wes": 4},
}

# Exercise 5: adjudication threshold (|a - b| >= 2 routes to adjudication).
# FC-1: |5-4|=1 -> False   FC-2: |5-2|=3 -> True   FC-3: |3-1|=2 -> True
# FC-4: |2-2|=0 -> False   FC-5: |1-4|=3 -> True
exercise_5_answers = {
    "FC-1": False,
    "FC-2": True,
    "FC-3": True,
    "FC-4": False,
    "FC-5": True,
}

EXERCISE_6_GAPS = {
    "one_rater_gap": "RiderReply's ground truth still comes from a single supervisor -- no second rater has ever rated the same items independently.",
    "no_chance_correction_gap": "The team reports 85% raw agreement between two raters as proof the process works, with no chance-corrected statistic computed.",
    "drift_gap": "Kappa was 0.62 when first measured a year ago; nobody has recomputed it since, despite two staffing changes on the rating team.",
}

# Exercise 6: recipe step assignment.
# - one_rater_gap: only one rater exists at all -> H3 (needs at least two
#   independent raters before agreement can even be computed)
# - no_chance_correction_gap: raw percent used with no chance-corrected
#   statistic alongside it -> H3
# - drift_gap: a stale, never-recomputed kappa despite staffing changes -> H5
exercise_6_answers = {
    "one_rater_gap": "H3",
    "no_chance_correction_gap": "H3",
    "drift_gap": "H5",
}

# Exercise 7: a real re-calibration action needs both a concrete action
# and a concrete cadence/trigger.
exercise_7_recheck_step = (
    "Recompute Cohen's kappa on a fresh 20-item shared sample every "
    "quarter, and immediately whenever a rater on the team changes, "
    "rather than relying on the year-old calibration."
)

# Exercise 8: all five recipe steps were considered across Exercises 1-7
# above.
exercise_8_considered = {"H1", "H2", "H3", "H4", "H5"}


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def _expected_kappa(confusion, categories):
    n = sum(sum(row.values()) for row in confusion.values())
    p_observed = sum(confusion[c][c] for c in categories) / n
    a_marg = {c: sum(confusion[c].values()) / n for c in categories}
    b_marg = {c: sum(confusion[r][c] for r in categories) / n for c in categories}
    p_expected = sum(a_marg[c] * b_marg[c] for c in categories)
    if p_expected == 1.0:
        return 1.0 if p_observed == 1.0 else 0.0
    return (p_observed - p_expected) / (1 - p_expected)


def score_exercise_1():
    key = {
        "vague_instruction": "H1",
        "no_dry_run": "H2",
        "single_number_only": "H3",
        "silent_averaging": "H4",
        "no_recheck": "H5",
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
    expected = _expected_kappa(EXERCISE_3_CONFUSION, EXERCISE_3_CATEGORIES)
    correct = 1 if abs(exercise_3_kappa - expected) < 0.001 else 0
    return correct, 1


def score_exercise_4():
    correct = 1 if exercise_4_answer.strip().upper() == "A" else 0
    return correct, 1


def score_exercise_5():
    key = {}
    for item_id, scores in EXERCISE_5_PAIRS.items():
        key[item_id] = abs(scores["priya"] - scores["wes"]) >= 2
    correct = sum(1 for k, v in key.items() if exercise_5_answers.get(k) is v)
    return correct, len(key)


def score_exercise_6():
    key = {
        "one_rater_gap": "H3",
        "no_chance_correction_gap": "H3",
        "drift_gap": "H5",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_recheck_step.lower()
    action_words = ["recompute", "recalibrate", "re-calibrate", "recheck", "re-check", "review", "audit", "re-run", "rerun"]
    cadence_words = ["every", "quarter", "month", "week", "day", "cadence", "whenever", "each time", "staffing", "changes"]
    has_action = any(w in text for w in action_words)
    has_cadence = any(w in text for w in cadence_words)
    correct = int(has_action) + int(has_cadence)
    return correct, 2


def score_exercise_8():
    all_five = set(RECIPE.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map failures to recipe steps", score_exercise_1),
        ("Exercise 2 -- recipe dependency reasoning", score_exercise_2),
        ("Exercise 3 -- kappa arithmetic", score_exercise_3),
        ("Exercise 4 -- weighted vs. unweighted reasoning", score_exercise_4),
        ("Exercise 5 -- adjudication threshold decision", score_exercise_5),
        ("Exercise 6 -- recipe step assignment", score_exercise_6),
        ("Exercise 7 -- concrete re-calibration action", score_exercise_7),
        ("Exercise 8 -- full-recipe completeness check", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 4 Exercises -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    print(f"Exercise 3 kappa: {exercise_3_kappa:.4f}")


if __name__ == "__main__":
    main()
