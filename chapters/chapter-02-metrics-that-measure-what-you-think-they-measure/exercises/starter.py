"""
Chapter 2 Exercises: Metrics That Measure What You Think They Measure

Scenario for these exercises (deliberately different from the lesson's
Vellichor Publishing House/BlurbCraft hook, so you apply the recipe
fresh, not just recall the lesson's answers):

    Talus Peak Search and Rescue is a fictional volunteer mountain
    rescue organization. After every mission, a team lead files an
    after-action report drafted from raw radio-log transcripts.
    IncidentDraft is an LLM tool that drafts that report automatically,
    for a team lead to review and sign off on before it's filed with
    the county emergency management office.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

RECIPE = {
    "S1": "Match the metric family to the task's shape.",
    "S2": "Get a small set of real outputs with real human quality judgments.",
    "S3": "Compute a real correlation between the metric's scores and the human judgments.",
    "S4": "If more than one candidate metric is plausible, compare correlations side by side.",
    "S5": "Check whether the chosen metric could be gamed before trusting it in production.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five IncidentDraft evaluation failures to the single
# Recipe step (S1-S5) that best explains each one.
# ---------------------------------------------------------------------------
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

# TODO 1: fill in the Recipe step ID (e.g. "S1") that best explains each
# failure above.
exercise_1_answers = {
    "wrong_family": "",             # TODO
    "no_human_ratings": "",         # TODO
    "no_correlation_computed": "",  # TODO
    "single_candidate_only": "",    # TODO
    "no_gaming_check": "",          # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Recipe dependency. For each pair below, decide whether the
# FIRST condition would make the SECOND outcome more likely (True) or the
# two are independent (False).
# ---------------------------------------------------------------------------
EXERCISE_2_PAIRS = [
    ("The team never collected real human ratings on real outputs (S2 skipped)", "No correlation statistic can ever actually be computed (S3 is impossible)"),
    ("The team's report-formatting template uses the wrong font size (unrelated)", "A metric's score can be gamed by keyword stuffing (S5 fails)"),
    ("The team only ever tried one candidate metric (S4 skipped)", "A worse-correlating metric gets shipped, unnoticed, because there was nothing to compare it against"),
]

# TODO 2: fill in True/False for each pair above, in order.
exercise_2_answers = [
    None,  # TODO -- no human ratings (S2) and no possible correlation (S3)
    None,  # TODO -- unrelated formatting bug and a gaming vulnerability
    None,  # TODO -- no comparison (S4) and an unnoticed worse metric shipping
]

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: task-shape matching) -- For each IncidentDraft
# sub-task below, decide whether the metric CURRENTLY being used is the
# right FAMILY for that task's shape (True) or a mismatch (False).
# ---------------------------------------------------------------------------
EXERCISE_3_TASKS = {
    "hazard_tag": "Assign each mission one hazard-type tag from a fixed eight-category taxonomy; currently scored with exact match.",
    "narrative_summary": "Draft the open-ended mission-narrative paragraph; currently scored with exact match against a template report.",
    "coordinate_extraction": "Extract the last-known-position coordinates and time from the radio log; currently scored with F1 over the extracted field values.",
    "severity_rating": "Draft a one-paragraph severity assessment for county records; currently scored with F1 word-overlap against a reference paragraph.",
}

# TODO 3: fill in True/False for each task above -- is the CURRENT metric
# family actually a match for that task's shape?
exercise_3_answers = {
    "hazard_tag": None,             # TODO
    "narrative_summary": None,      # TODO
    "coordinate_extraction": None,  # TODO
    "severity_rating": None,        # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: correlation arithmetic) -- A candidate metric
# was run on 5 mission reports, producing these metric scores (x) and the
# team lead's real human quality ratings (y) on the same 5 reports. Compute
# the Pearson correlation coefficient r, rounded to 2 decimal places, using:
#   r = sum((x_i - mean_x) * (y_i - mean_y)) /
#       sqrt(sum((x_i - mean_x)^2) * sum((y_i - mean_y)^2))
# ---------------------------------------------------------------------------
EXERCISE_4_METRIC_SCORES = [0.9, 0.7, 0.8, 0.4, 0.6]
EXERCISE_4_HUMAN_SCORES = [5, 4, 5, 2, 3]

exercise_4_r = None  # TODO: float, rounded to 2 decimals

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: first fix) -- Talus Peak's team just
# discovered their exact-match metric on the narrative summary task scores
# 0% on every report, despite most reports reading as accurate accounts.
# Pick the ONE next step below that is the most appropriate first fix
# (write the option's key, e.g. "b").
#   a. Switch immediately to an unvalidated LLM judge and trust its scores
#      right away, since it's clearly better than exact match.
#   b. Reclassify the task's shape (open-ended, not closed-answer), choose
#      a metric family that fits it, then validate that metric against
#      real human ratings before trusting it at scale.
#   c. Keep exact match, but lower the bar for what counts as a "pass."
#   d. Abandon automated evaluation entirely and rely only on the team
#      lead's memory of how each mission went.
# ---------------------------------------------------------------------------
exercise_5_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: task-shape assignment) -- For each of the
# four fresh task descriptions below, name the recommended metric FAMILY
# ("exact match", "F1", or "semantic-similarity/LLM-judge").
# ---------------------------------------------------------------------------
EXERCISE_6_TASKS = {
    "route_classification": "Classify which of four rescue-team routes was used for a mission.",
    "gear_list_extraction": "Extract the list of gear items mentioned in the radio log.",
    "debrief_paragraph": "Draft a one-paragraph debrief summary of what happened on the mission.",
}

# TODO 6: fill in the recommended metric family for each task above.
exercise_6_answers = {
    "route_classification": "",  # TODO
    "gear_list_extraction": "",  # TODO
    "debrief_paragraph": "",     # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete validation step) -- Name ONE
# concrete step Talus Peak's team could take to validate a candidate metric
# for the narrative-summary task before trusting it in a rollout decision.
# Must name both a concrete ACTION and a concrete STATISTIC to pass.
# ---------------------------------------------------------------------------
exercise_7_validation_step = ""  # TODO: one concrete sentence

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting an
# evaluation metric with a real rollout decision, confirm every one of the
# 5 Recipe steps was at least considered. Fill in exercise_8_considered
# with all 5 "S1".."S5" IDs you considered while working through
# Exercises 1-7 above.
# ---------------------------------------------------------------------------
exercise_8_considered = set()  # TODO: add all 5 "S1".."S5" IDs


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 2 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every failure correctly mapped to the recipe.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
