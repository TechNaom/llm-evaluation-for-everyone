"""
Chapter 5 Exercises: Designing and Validating an LLM Judge -- SOLUTION

Scenario for these exercises (deliberately different from the lesson's
Pikeshire Regional Utilities Board/BillReply hook, so you apply the
recipe fresh, not just recall the lesson's answers):

    Halden University Financial Aid Office is a fictional public
    university's financial aid office. AppealDraft is an LLM tool that
    drafts responses to student financial-aid appeal letters, for an aid
    officer to review before sending. An LLM judge scores each draft
    against the office's appeal-response rubric before it reaches a
    reviewer's queue.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

RECIPE = {
    "J1": "Translate the human rubric into a judge prompt with concrete scoring anchors tied to the same criteria a human rubric uses.",
    "J2": "Choose and justify a judge model deliberately -- cost, latency, and capability tradeoffs, not just whatever's already integrated.",
    "J3": "Validate the judge's scores against real human gold labels with a computed agreement statistic (correlation or kappa), not on rubric quality alone.",
    "J4": "Check the judge's own self-consistency across repeated calls on the same input before trusting a single run's scores.",
    "J5": "Flag known judge failure patterns (verbosity, position, self-preference bias) early, even before the full mitigation playbook.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five AppealDraft judge-process failures to the single
# Recipe step (J1-J5) that best explains each one.
# ---------------------------------------------------------------------------
EXERCISE_1_FAILURES = {
    "vague_judge_prompt": (
        "The only judge instruction is 'Rate this appeal response 1-5 for "
        "how good it is' -- no mention of which specific eligibility or "
        "policy facts the response actually needs to get right."
    ),
    "no_model_justification": (
        "The judge model was picked because it was 'the one already "
        "integrated for chat,' with no comparison of cost, latency, or "
        "accuracy against any alternative."
    ),
    "never_validated": (
        "The judge has been scoring every AppealDraft response in "
        "production for two months. Nobody has ever compared its scores "
        "to the aid officers' own ratings on the golden set."
    ),
    "no_consistency_check": (
        "The same appeal response was never run through the judge twice "
        "to see whether it gives the same score both times."
    ),
    "no_bias_preview": (
        "The team has never checked whether the judge's scores correlate "
        "with response length or which candidate appears first in a "
        "comparison prompt."
    ),
}

# TODO 1: fill in the Recipe step ID (e.g. "J1") that best explains each
# failure above.
exercise_1_answers = {
    "vague_judge_prompt": "J1",
    "no_model_justification": "J2",
    "never_validated": "J3",
    "no_consistency_check": "J4",
    "no_bias_preview": "J5",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Recipe dependency. For each pair below, decide whether the
# FIRST condition would make the SECOND outcome more likely (True) or the
# two are independent (False).
# ---------------------------------------------------------------------------
EXERCISE_2_PAIRS = [
    ("No rubric-grounded judge prompt exists (J1 skipped)", "Validating the judge against human labels (J3) has nothing specific to explain when the correlation comes out low"),
    ("A new espresso machine was installed in the aid office break room (unrelated)", "The judge's Pearson r against human scores drops this month"),
    ("The judge's self-consistency was never checked (J4 skipped)", "A single validation run's correlation number could be measuring noise from an inconsistent judge, not real judge quality"),
]

# TODO 2: fill in True/False for each pair above, in order.
exercise_2_answers = [True, False, True]

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: Pearson r arithmetic) -- implement pearson_r
# (same formula this course has used since Chapter 2, extended here to a
# judge-vs-human comparison) and compute it for this fresh judge-vs-human
# pair on 10 AppealDraft items.
# ---------------------------------------------------------------------------
EXERCISE_3_JUDGE = [5, 4, 5, 3, 2, 4, 1, 3, 5, 2]
EXERCISE_3_HUMAN = [5, 5, 4, 3, 2, 3, 1, 4, 5, 1]


def pearson_r(xs: list, ys: list) -> float:
    """TODO 3: implement this using the SAME formula this course has used
    since Chapter 2 -- covariance over the product of standard
    deviations."""
    import math
    n = len(xs)
    mean_x, mean_y = sum(xs) / n, sum(ys) / n
    cov = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    std_x = math.sqrt(sum((x - mean_x) ** 2 for x in xs))
    std_y = math.sqrt(sum((y - mean_y) ** 2 for y in ys))
    return cov / (std_x * std_y) if std_x and std_y else 0.0


exercise_3_r = pearson_r(EXERCISE_3_JUDGE, EXERCISE_3_HUMAN)

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: weighted kappa arithmetic) -- implement the
# SAME linear-weighted Cohen's kappa formula from Chapter 4's Step H3b and
# compute it for this fresh judge-vs-human confusion matrix (1-5 scale).
#
#           Human=1  Human=2  Human=3  Human=4  Human=5
# Judge=1      2        0        0        0        0
# Judge=2      0        1        1        0        0
# Judge=3      0        0        2        1        0
# Judge=4      0        0        0        2        1
# Judge=5      0        0        0        0        2
# ---------------------------------------------------------------------------
EXERCISE_4_CONFUSION = {
    1: {1: 2, 2: 0, 3: 0, 4: 0, 5: 0},
    2: {1: 0, 2: 1, 3: 1, 4: 0, 5: 0},
    3: {1: 0, 2: 0, 3: 2, 4: 1, 5: 0},
    4: {1: 0, 2: 0, 3: 0, 4: 2, 5: 1},
    5: {1: 0, 2: 0, 3: 0, 4: 0, 5: 2},
}
EXERCISE_4_CATEGORIES = [1, 2, 3, 4, 5]


def cohens_kappa_weighted(confusion: dict, categories: list) -> float:
    """TODO 4: implement using the SAME formula as Chapter 4's Step H3b --
    weight(i, j) = 1 - |i-j| / (k-1)."""
    n = sum(sum(row.values()) for row in confusion.values())
    max_dist = max(categories) - min(categories)

    def w(i, j):
        return 1 - abs(i - j) / max_dist

    p_observed_w = sum(w(a, b) * confusion[a][b] for a in categories for b in categories) / n
    a_marg = {c: sum(confusion[c].values()) / n for c in categories}
    b_marg = {c: sum(confusion[r][c] for r in categories) / n for c in categories}
    p_expected_w = sum(w(a, b) * a_marg[a] * b_marg[b] for a in categories for b in categories)
    if p_expected_w == 1.0:
        return 1.0 if p_observed_w == 1.0 else 0.0
    return (p_observed_w - p_expected_w) / (1 - p_expected_w)


exercise_4_kappa_w = cohens_kappa_weighted(EXERCISE_4_CONFUSION, EXERCISE_4_CATEGORIES)

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: self-consistency threshold) -- AppealDraft's
# judge scored 5 items THREE times each. Flag any item as "inconsistent" if
# the range (max - min) across its 3 repeated scores is >= 2 points.
# ---------------------------------------------------------------------------
EXERCISE_5_REPEATS = {
    "AD-1": [4, 4, 4],
    "AD-2": [3, 5, 4],
    "AD-3": [2, 2, 3],
    "AD-4": [5, 2, 4],
    "AD-5": [1, 1, 1],
}

# TODO 5: fill in True/False for each item above.
exercise_5_answers = {
    "AD-1": False,
    "AD-2": True,
    "AD-3": False,
    "AD-4": True,
    "AD-5": False,
}

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: recipe step assignment) -- for each of the
# three fresh gaps below, name the recipe step (J1-J5) most directly
# missing.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "no_criteria_gap": "The judge prompt says 'evaluate the response quality' with no mention of what the appeal rubric actually requires.",
    "no_agreement_number_gap": "The judge has been live in production for a month; nobody has ever computed a correlation or kappa between its scores and the aid officers' own ratings.",
    "no_repeat_run_gap": "Every item has only ever been scored by the judge once -- there is no data on whether scoring the same item twice gives the same result.",
}

# TODO 6: fill in the recipe step ID for each gap above.
exercise_6_answers = {
    "no_criteria_gap": "J1",
    "no_agreement_number_gap": "J3",
    "no_repeat_run_gap": "J4",
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete re-validation action) -- Name ONE
# concrete step Halden's team could take to keep the judge from silently
# drifting out of agreement with human raters over time. Must name both a
# concrete ACTION and a concrete CADENCE/TRIGGER to pass.
# ---------------------------------------------------------------------------
exercise_7_recheck_step = (
    "Recompute the judge's Pearson r and weighted kappa against a fresh "
    "sample of aid officers' gold ratings every quarter, and immediately "
    "whenever the appeal-response rubric or the judge model itself changes."
)

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting a
# judge as a substitute for human ratings, confirm every one of the 5
# Recipe steps was at least considered. Fill in exercise_8_considered with
# all 5 "J1".."J5" IDs you considered while working through Exercises 1-7.
# ---------------------------------------------------------------------------
exercise_8_considered = {"J1", "J2", "J3", "J4", "J5"}


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def _expected_pearson_r(xs, ys):
    import math
    n = len(xs)
    mean_x, mean_y = sum(xs) / n, sum(ys) / n
    cov = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    std_x = math.sqrt(sum((x - mean_x) ** 2 for x in xs))
    std_y = math.sqrt(sum((y - mean_y) ** 2 for y in ys))
    return cov / (std_x * std_y) if std_x and std_y else 0.0


def _expected_weighted_kappa(confusion, categories):
    n = sum(sum(row.values()) for row in confusion.values())
    max_dist = max(categories) - min(categories)

    def w(i, j):
        return 1 - abs(i - j) / max_dist

    p_o = sum(w(a, b) * confusion[a][b] for a in categories for b in categories) / n
    a_marg = {c: sum(confusion[c].values()) / n for c in categories}
    b_marg = {c: sum(confusion[r][c] for r in categories) / n for c in categories}
    p_e = sum(w(a, b) * a_marg[a] * b_marg[b] for a in categories for b in categories)
    if p_e == 1.0:
        return 1.0 if p_o == 1.0 else 0.0
    return (p_o - p_e) / (1 - p_e)


def score_exercise_1():
    key = {
        "vague_judge_prompt": "J1", "no_model_justification": "J2",
        "never_validated": "J3", "no_consistency_check": "J4",
        "no_bias_preview": "J5",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = [True, False, True]
    correct = sum(1 for i, v in enumerate(key) if i < len(exercise_2_answers) and exercise_2_answers[i] is v)
    return correct, len(key)


def score_exercise_3():
    expected = _expected_pearson_r(EXERCISE_3_JUDGE, EXERCISE_3_HUMAN)
    correct = 1 if abs(exercise_3_r - expected) < 0.001 else 0
    return correct, 1


def score_exercise_4():
    expected = _expected_weighted_kappa(EXERCISE_4_CONFUSION, EXERCISE_4_CATEGORIES)
    correct = 1 if abs(exercise_4_kappa_w - expected) < 0.001 else 0
    return correct, 1


def score_exercise_5():
    key = {}
    for item_id, repeats in EXERCISE_5_REPEATS.items():
        key[item_id] = (max(repeats) - min(repeats)) >= 2
    correct = sum(1 for k, v in key.items() if exercise_5_answers.get(k) is v)
    return correct, len(key)


def score_exercise_6():
    key = {"no_criteria_gap": "J1", "no_agreement_number_gap": "J3", "no_repeat_run_gap": "J4"}
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_recheck_step.lower()
    action_words = ["recompute", "recalibrate", "re-calibrate", "recheck", "re-check", "review", "audit", "re-run", "rerun", "revalidate", "re-validate"]
    cadence_words = ["every", "quarter", "month", "week", "day", "cadence", "whenever", "each time", "changes"]
    has_action = any(w in text for w in action_words)
    has_cadence = any(w in text for w in cadence_words)
    return int(has_action) + int(has_cadence), 2


def score_exercise_8():
    all_five = set(RECIPE.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map failures to recipe steps", score_exercise_1),
        ("Exercise 2 -- recipe dependency reasoning", score_exercise_2),
        ("Exercise 3 -- Pearson r arithmetic", score_exercise_3),
        ("Exercise 4 -- weighted kappa arithmetic", score_exercise_4),
        ("Exercise 5 -- self-consistency threshold decision", score_exercise_5),
        ("Exercise 6 -- recipe step assignment", score_exercise_6),
        ("Exercise 7 -- concrete re-validation action", score_exercise_7),
        ("Exercise 8 -- full-recipe completeness check", score_exercise_8),
    ]
    total_correct, total_possible = 0, 0
    print("Chapter 5 Exercises -- Score Report")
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
