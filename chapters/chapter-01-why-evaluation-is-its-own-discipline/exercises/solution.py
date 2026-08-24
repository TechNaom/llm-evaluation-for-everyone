"""
Chapter 1 Exercises: Why Evaluation Is Its Own Discipline -- REFERENCE SOLUTION

See starter.py for the full scenario description (Palmetto Utility
Co-op's OutageBrief) and task instructions. This file is the fully
filled-in reference and scores a perfect total when run.
"""

CHECKLIST = {
    "Q1": "What does this metric actually compute?",
    "Q2": "What do I actually care about?",
    "Q3": "Are Q1 and Q2 the same thing?",
    "Q4": "Have I checked that on real examples, especially ones designed to break it?",
    "Q5": "Have I measured agreement with a human judgment numerically?",
}

EXERCISE_1_FAILURES = {
    "no_named_target": (
        "The team scored OutageBrief's reports with a metric someone found "
        "in an old tutorial, without ever writing down what quality property "
        "(completeness? tone? factual accuracy?) they actually wanted the "
        "score to reflect."
    ),
    "unclear_metric_definition": (
        "Nobody on the team could explain, precisely, what the metric they "
        "were using actually computed under the hood -- just that 'it gives "
        "a score between 0 and 1.'"
    ),
    "no_breaking_cases": (
        "The evaluation dataset only contained straightforward outage "
        "reports with no factual errors planted in any of the generated "
        "outputs -- nothing designed to test whether the metric could catch "
        "a mistake if one existed."
    ),
    "percent_only": (
        "The team reported '92% of our judge's calls matched a spot-check "
        "sample of human reviews' and treated that as proof the judge was "
        "trustworthy, without computing any chance-corrected agreement "
        "statistic."
    ),
    "mismatched_goal": (
        "The team's real goal was 'does this report contain every "
        "load-bearing fact from the field notes,' but the metric they chose "
        "actually measured stylistic similarity in sentence length and tone "
        "to a reference report -- a different property entirely."
    ),
}

# Exercise 1: map each failure to its checklist question.
# - no_named_target: never wrote down what they cared about -> Q2
# - unclear_metric_definition: couldn't explain what the metric computes -> Q1
# - no_breaking_cases: no adversarial/edge-case testing -> Q4
# - percent_only: no chance-corrected agreement statistic -> Q5
# - mismatched_goal: the metric measures something different from the goal -> Q3
exercise_1_answers = {
    "no_named_target": "Q2",
    "unclear_metric_definition": "Q1",
    "no_breaking_cases": "Q4",
    "percent_only": "Q5",
    "mismatched_goal": "Q3",
}

EXERCISE_2_PAIRS = [
    ("The team never wrote down what they actually care about (Q2)", "A metric gets chosen that measures something unrelated to the real goal (Q3 fails)"),
    ("The evaluation dataset has no adversarial/edge cases (Q4 skipped)", "A bug in the team's deployment pipeline config file (unrelated)"),
    ("Nobody computes a chance-corrected agreement statistic (Q5 skipped)", "A high raw-agreement number gets treated as proof of validity when it isn't"),
]

# Exercise 2: checklist dependency reasoning.
# Pair 1: True -- without a named target (Q2), there's no way to check
#   whether a chosen metric actually matches it (Q3), so a mismatch is
#   more likely to slip through unnoticed.
# Pair 2: False -- a missing Q4 check and an unrelated pipeline config bug
#   are independent failures.
# Pair 3: True -- skipping Q5 (chance-corrected agreement) is exactly what
#   lets a misleadingly high raw percentage get over-trusted, as this
#   chapter's own judge-vs-human kappa result showed directly.
exercise_2_answers = [True, False, True]

EXERCISE_3_METRICS = {
    "exact_string_match": "Score 1 only if the generated report is character-for-character identical to a reference report.",
    "validated_llm_judge": "An LLM judge with a rubric specifically asking about factual completeness and invented details, calibrated against human labels with a measured kappa above 0.6.",
    "reading_level_score": "A readability score (e.g. Flesch-Kincaid grade level) comparing the generated report's sentence complexity to the reference's.",
    "unvalidated_word_overlap": "A word-overlap F1 score against a reference report, never checked against any human judgment.",
}

# Exercise 3: only the validated LLM judge is actually valid for measuring
# factual faithfulness specifically -- it was built for that exact target
# and its alignment with human judgment was checked and measured (kappa >
# 0.6). Exact match measures string identity, not faithfulness. Reading
# level measures style, not facts. Unvalidated word-overlap might
# correlate somewhat with faithfulness but was never checked, so it
# cannot be called valid -- only "plausible, unverified."
exercise_3_answers = {
    "exact_string_match": False,
    "validated_llm_judge": True,
    "reading_level_score": False,
    "unvalidated_word_overlap": False,
}

EXERCISE_4_TOTAL = 20
EXERCISE_4_AGREE = 17
EXERCISE_4_METRIC_TRUE = 18
EXERCISE_4_HUMAN_TRUE = 16

# Exercise 4: kappa arithmetic.
#   p_observed = 17/20 = 0.85
#   metric_true_rate = 18/20 = 0.90 ; human_true_rate = 16/20 = 0.80
#   p_expected = (0.90 * 0.80) + (0.10 * 0.20) = 0.72 + 0.02 = 0.74
#   kappa = (0.85 - 0.74) / (1 - 0.74) = 0.11 / 0.26 = 0.42
exercise_4_p_observed = EXERCISE_4_AGREE / EXERCISE_4_TOTAL
_metric_true_rate = EXERCISE_4_METRIC_TRUE / EXERCISE_4_TOTAL
_human_true_rate = EXERCISE_4_HUMAN_TRUE / EXERCISE_4_TOTAL
exercise_4_p_expected = (_metric_true_rate * _human_true_rate) + (
    (1 - _metric_true_rate) * (1 - _human_true_rate)
)
exercise_4_kappa = round(
    (exercise_4_p_observed - exercise_4_p_expected) / (1 - exercise_4_p_expected), 2
)

# Exercise 5: name the real target and validate a metric against it before
# trusting it at scale -- the actual fix Corvasse's team needed, and the
# opposite of blindly trusting a "better-sounding" replacement metric.
exercise_5_answer = "b"

# Exercise 6: add adversarial/fabrication-style examples designed to test
# whether the metric can actually catch a real error -- exactly what
# TCG-1099 did in the lesson, and exactly what a dataset of only
# straightforward examples can never test.
exercise_6_answer = "b"

# Exercise 7: a concrete validation step needs both an action and a
# statistic -- "compare the metric's verdicts against a sample of human
# labels and compute Cohen's kappa" names both.
exercise_7_validation_step = (
    "Compare the candidate metric's verdicts against a sample of human "
    "reviewer labels on the same reports, and compute Cohen's kappa "
    "between them before trusting the metric for a rollout decision."
)

# Exercise 8: all five checklist questions were considered across
# Exercises 1-7 above.
exercise_8_considered = {"Q1", "Q2", "Q3", "Q4", "Q5"}


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def score_exercise_1():
    key = {
        "no_named_target": "Q2",
        "unclear_metric_definition": "Q1",
        "no_breaking_cases": "Q4",
        "percent_only": "Q5",
        "mismatched_goal": "Q3",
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
        "exact_string_match": False,
        "validated_llm_judge": True,
        "reading_level_score": False,
        "unvalidated_word_overlap": False,
    }
    correct = sum(1 for k, v in key.items() if exercise_3_answers.get(k) is v)
    return correct, len(key)


def score_exercise_4():
    correct = 0
    total = 3
    expected_p_observed = EXERCISE_4_AGREE / EXERCISE_4_TOTAL
    metric_true_rate = EXERCISE_4_METRIC_TRUE / EXERCISE_4_TOTAL
    human_true_rate = EXERCISE_4_HUMAN_TRUE / EXERCISE_4_TOTAL
    expected_p_expected = (metric_true_rate * human_true_rate) + (
        (1 - metric_true_rate) * (1 - human_true_rate)
    )
    expected_kappa = round(
        (expected_p_observed - expected_p_expected) / (1 - expected_p_expected), 2
    )
    if exercise_4_p_observed is not None and abs(exercise_4_p_observed - expected_p_observed) < 0.001:
        correct += 1
    if exercise_4_p_expected is not None and abs(exercise_4_p_expected - expected_p_expected) < 0.001:
        correct += 1
    if exercise_4_kappa is not None and abs(exercise_4_kappa - expected_kappa) < 0.01:
        correct += 1
    return correct, total


def score_exercise_5():
    correct = 1 if exercise_5_answer.strip().lower() == "b" else 0
    return correct, 1


def score_exercise_6():
    correct = 1 if exercise_6_answer.strip().lower() == "b" else 0
    return correct, 1


def score_exercise_7():
    text = exercise_7_validation_step.lower()
    action_words = ["compare", "check", "calibrate", "validate", "test", "sample", "review", "measure"]
    stat_words = ["kappa", "agreement", "correlation", "precision", "recall", "f1", "confidence", "significance"]
    has_action = any(w in text for w in action_words)
    has_stat = any(w in text for w in stat_words)
    correct = int(has_action) + int(has_stat)
    return correct, 2


def score_exercise_8():
    all_five = set(CHECKLIST.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map failures to checklist questions", score_exercise_1),
        ("Exercise 2 -- checklist dependency reasoning", score_exercise_2),
        ("Exercise 3 -- evaluate which metrics are actually valid", score_exercise_3),
        ("Exercise 4 -- kappa arithmetic", score_exercise_4),
        ("Exercise 5 -- choosing the right first fix", score_exercise_5),
        ("Exercise 6 -- dataset design gap", score_exercise_6),
        ("Exercise 7 -- concrete validation step", score_exercise_7),
        ("Exercise 8 -- full-checklist completeness check", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 1 Exercises -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    print(f"Kappa computed: {exercise_4_kappa}")


if __name__ == "__main__":
    main()
