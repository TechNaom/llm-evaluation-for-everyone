"""
Chapter 4 Exercises: Human Evaluation and Inter-Annotator Agreement

Scenario for these exercises (deliberately different from the lesson's
Sedgemoor Legal Aid Collective/PlainNotice hook, so you apply the recipe
fresh, not just recall the lesson's answers):

    Cresthaven Transit Authority is a fictional public bus transit
    agency. When a rider files a complaint (delay, safety, accessibility,
    lost-item), a supervisor reviews an LLM-drafted response before it
    goes out. RiderReply drafts that response automatically.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

RECIPE = {
    "H1": "Write a concrete, example-anchored rater rubric before any rating begins.",
    "H2": "Calibrate raters against a shared reference set before independent rating.",
    "H3": "At least two independent raters rate every item; measure agreement with a chance-corrected statistic (kappa), not raw percent agreement alone.",
    "H4": "Route disagreements above a defined threshold to a real adjudication process, not a silent average.",
    "H5": "Re-check agreement on a fixed cadence going forward, to catch rater drift.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five RiderReply rating-process failures to the single
# Recipe step (H1-H5) that best explains each one.
# ---------------------------------------------------------------------------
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

# TODO 1: fill in the Recipe step ID (e.g. "H1") that best explains each
# failure above.
exercise_1_answers = {
    "vague_instruction": "",   # TODO
    "no_dry_run": "",          # TODO
    "single_number_only": "",  # TODO
    "silent_averaging": "",    # TODO
    "no_recheck": "",          # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Recipe dependency. For each pair below, decide whether the
# FIRST condition would make the SECOND outcome more likely (True) or the
# two are independent (False).
# ---------------------------------------------------------------------------
EXERCISE_2_PAIRS = [
    ("No written rubric exists (H1 skipped)", "A calibration session (H2) has nothing concrete to calibrate raters against"),
    ("The transit agency's bus fleet was repainted a new color (unrelated)", "Two raters' kappa on complaint-response ratings drops this quarter"),
    ("Disagreements are silently averaged instead of adjudicated (H4 skipped)", "A systematic bias shared by neither rater alone stays invisible in the final ground truth"),
]

# TODO 2: fill in True/False for each pair above, in order.
exercise_2_answers = [
    None,  # TODO -- no rubric (H1) and calibration (H2) having nothing to calibrate against
    None,  # TODO -- an unrelated fleet repaint and a kappa drop
    None,  # TODO -- silent averaging (H4 skipped) and a systematic bias staying hidden
]

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: kappa arithmetic) -- Two supervisors,
# Priya and Wes, independently rate the same 12 RiderReply drafts on a
# 1-3 scale (1=inadequate, 2=needs revision, 3=ready to send). Implement
# the general multiclass Cohen's kappa formula from the lesson
# (cohens_kappa_multiclass in the lesson's Step H3) and compute kappa for
# this confusion matrix:
#
#           Wes=1   Wes=2   Wes=3
# Priya=1     3       1       0
# Priya=2     1       4       1
# Priya=3     0       1       1
#
# (12 items total, e.g. 3 items where both said 1, 1 item where Priya
# said 1 and Wes said 2, etc.)
# ---------------------------------------------------------------------------
EXERCISE_3_CONFUSION = {
    1: {1: 3, 2: 1, 3: 0},
    2: {1: 1, 2: 4, 3: 1},
    3: {1: 0, 2: 1, 3: 1},
}
EXERCISE_3_CATEGORIES = [1, 2, 3]


def cohens_kappa_from_confusion(confusion: dict, categories: list) -> float:
    """TODO 3: implement this using the SAME formula as the lesson's
    cohens_kappa_multiclass -- observed agreement is the diagonal sum
    over n, expected agreement is the sum of each category's row-marginal
    times column-marginal (as probabilities), and kappa is
    (p_observed - p_expected) / (1 - p_expected)."""
    return 0.0  # TODO: replace with a real computed value


exercise_3_kappa = cohens_kappa_from_confusion(EXERCISE_3_CONFUSION, EXERCISE_3_CATEGORIES)

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: weighted vs. unweighted reasoning) -- Two
# candidate disagreement patterns on a 1-5 scale, each with the SAME raw
# exact-agreement rate. Pattern A's disagreements are all 1 point apart
# (e.g. 3 vs 4). Pattern B's disagreements are all 4 points apart (e.g. 1
# vs 5). Which pattern would show the LARGER gap between its unweighted
# kappa and its linear-weighted kappa (weighted higher than unweighted)?
# Answer "A" or "B".
# ---------------------------------------------------------------------------
exercise_4_answer = ""  # TODO: "A" or "B"

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: adjudication threshold) -- Cresthaven
# uses the SAME threshold rule as the lesson: route to adjudication if
# |rater_a - rater_b| >= 2. For each item below, decide True (needs
# adjudication) or False (does not).
# ---------------------------------------------------------------------------
EXERCISE_5_PAIRS = {
    "FC-1": {"priya": 5, "wes": 4},
    "FC-2": {"priya": 5, "wes": 2},
    "FC-3": {"priya": 3, "wes": 1},
    "FC-4": {"priya": 2, "wes": 2},
    "FC-5": {"priya": 1, "wes": 4},
}

# TODO 5: fill in True/False for each item above.
exercise_5_answers = {
    "FC-1": None,  # TODO
    "FC-2": None,  # TODO
    "FC-3": None,  # TODO
    "FC-4": None,  # TODO
    "FC-5": None,  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: recipe step assignment) -- For each of the
# three fresh gaps below, name the recipe step (H1-H5) most directly
# missing.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "one_rater_gap": "RiderReply's ground truth still comes from a single supervisor -- no second rater has ever rated the same items independently.",
    "no_chance_correction_gap": "The team reports 85% raw agreement between two raters as proof the process works, with no chance-corrected statistic computed.",
    "drift_gap": "Kappa was 0.62 when first measured a year ago; nobody has recomputed it since, despite two staffing changes on the rating team.",
}

# TODO 6: fill in the recipe step ID for each gap above.
exercise_6_answers = {
    "one_rater_gap": "",          # TODO
    "no_chance_correction_gap": "",  # TODO
    "drift_gap": "",              # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete re-calibration action) -- Name ONE
# concrete step Cresthaven's team could take to keep its rating process
# from silently drifting out of agreement over time. Must name both a
# concrete ACTION and a concrete CADENCE/TRIGGER to pass (e.g. "recompute
# X every N weeks" or "recompute X whenever Y changes").
# ---------------------------------------------------------------------------
exercise_7_recheck_step = ""  # TODO: one concrete sentence

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting a set
# of human ratings as ground truth, confirm every one of the 5 Recipe
# steps was at least considered. Fill in exercise_8_considered with all 5
# "H1".."H5" IDs you considered while working through Exercises 1-7 above.
# ---------------------------------------------------------------------------
exercise_8_considered = set()  # TODO: add all 5 "H1".."H5" IDs


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 4 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every gap correctly mapped to the recipe.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
