"""
Chapter 1 Exercises: Why Evaluation Is Its Own Discipline

Scenario for these exercises (deliberately different from the lesson's
Corvasse Claims Group/ClaimBrief hook, so you apply the framework
fresh, not just recall the lesson's answers):

    Palmetto Utility Co-op is a fictional regional electric utility.
    Its outage-response team writes a short incident report for every
    power outage. OutageBrief is an LLM tool that drafts that report
    automatically from raw field-crew notes, for a human dispatcher to
    review and approve before it's filed.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
There's no hidden grading server -- the answer key lives in this file,
the same way the lesson's own Metric Validity Checklist walkthrough is
fully worked out for you to check your reasoning against.
"""

CHECKLIST = {
    "Q1": "What does this metric actually compute?",
    "Q2": "What do I actually care about?",
    "Q3": "Are Q1 and Q2 the same thing?",
    "Q4": "Have I checked that on real examples, especially ones designed to break it?",
    "Q5": "Have I measured agreement with a human judgment numerically?",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five OutageBrief evaluation failures to the single
# Metric Validity Checklist question (Q1-Q5) that best explains each one.
# ---------------------------------------------------------------------------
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

# TODO 1: fill in the checklist question ID (e.g. "Q1") that best explains
# each failure above.
exercise_1_answers = {
    "no_named_target": "",         # TODO
    "unclear_metric_definition": "",  # TODO
    "no_breaking_cases": "",       # TODO
    "percent_only": "",            # TODO
    "mismatched_goal": "",         # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Checklist dependency. For each pair below, decide whether
# the FIRST condition would make the SECOND outcome more likely (True) or
# the two are independent (False).
# ---------------------------------------------------------------------------
EXERCISE_2_PAIRS = [
    ("The team never wrote down what they actually care about (Q2)", "A metric gets chosen that measures something unrelated to the real goal (Q3 fails)"),
    ("The evaluation dataset has no adversarial/edge cases (Q4 skipped)", "A bug in the team's deployment pipeline config file (unrelated)"),
    ("Nobody computes a chance-corrected agreement statistic (Q5 skipped)", "A high raw-agreement number gets treated as proof of validity when it isn't"),
]

# TODO 2: fill in True/False for each pair above, in order.
exercise_2_answers = [
    None,  # TODO -- no named goal (Q2) and a mismatched metric (Q3)
    None,  # TODO -- missing adversarial cases (Q4) and an unrelated config bug
    None,  # TODO -- no kappa (Q5) and an over-trusted raw percentage
]

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: metric selection) -- Given four candidate
# metrics for scoring OutageBrief's reports against a faithfulness goal
# ("did the report state every material fact correctly, with nothing
# invented"), mark which ones are actually VALID for that specific goal
# (True) versus which measure something else entirely (False).
# ---------------------------------------------------------------------------
EXERCISE_3_METRICS = {
    "exact_string_match": "Score 1 only if the generated report is character-for-character identical to a reference report.",
    "validated_llm_judge": "An LLM judge with a rubric specifically asking about factual completeness and invented details, calibrated against human labels with a measured kappa above 0.6.",
    "reading_level_score": "A readability score (e.g. Flesch-Kincaid grade level) comparing the generated report's sentence complexity to the reference's.",
    "unvalidated_word_overlap": "A word-overlap F1 score against a reference report, never checked against any human judgment.",
}

# TODO 3: fill in True/False for each metric above -- is it actually VALID
# for measuring factual faithfulness specifically?
exercise_3_answers = {
    "exact_string_match": None,        # TODO
    "validated_llm_judge": None,       # TODO
    "reading_level_score": None,       # TODO
    "unvalidated_word_overlap": None,  # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: kappa arithmetic) -- A second OutageBrief
# evaluation round scores 20 reports. A metric's binary "faithful" verdict
# agrees with the human reviewer's verdict on 17 of 20 reports. Across the
# 20 reports, the metric says "faithful" for 18 of them, and the human says
# "faithful" for 16 of them. Compute:
#   (a) p_observed (raw agreement rate, a float, e.g. 0.85)
#   (b) p_expected (chance agreement rate under these two marginals, a
#       float) -- use: p_expected = (metric_true_rate * human_true_rate) +
#       ((1 - metric_true_rate) * (1 - human_true_rate))
#   (c) kappa = (p_observed - p_expected) / (1 - p_expected), rounded to
#       2 decimal places
# ---------------------------------------------------------------------------
EXERCISE_4_TOTAL = 20
EXERCISE_4_AGREE = 17
EXERCISE_4_METRIC_TRUE = 18
EXERCISE_4_HUMAN_TRUE = 16

exercise_4_p_observed = None  # TODO: float
exercise_4_p_expected = None  # TODO: float
exercise_4_kappa = None       # TODO: float, rounded to 2 decimals

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: first fix) -- OutageBrief's team just
# discovered their exact-match metric is nearly useless (like Corvasse's).
# Pick the ONE next step below that is the most appropriate first fix
# (write the option's key, e.g. "b").
#   a. Switch straight to an unvalidated LLM judge and trust its scores
#      immediately, since it's clearly better than exact match.
#   b. Write down the real quality target first (e.g. factual
#      completeness), then choose or build a metric checked against it,
#      before trusting any score at scale.
#   c. Keep exact match, but lower the bar for what counts as a "pass."
#   d. Abandon automated evaluation entirely and rely only on vibes.
# ---------------------------------------------------------------------------
exercise_5_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: dataset design) -- OutageBrief's eval
# dataset currently contains only straightforward, error-free examples.
# Per this chapter's checklist question 4, which ONE change below most
# directly closes that specific gap? (write the option's key)
#   a. Add more straightforward examples, to increase the total count.
#   b. Add examples specifically designed to contain a plausible-but-wrong
#      fabricated detail, so the metric's ability to catch it can be tested.
#   c. Remove the hardest examples so the metric's scores look more
#      consistent.
#   d. Switch to a bigger context window for the model being evaluated.
# ---------------------------------------------------------------------------
exercise_6_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete validation step) -- Name ONE
# concrete step OutageBrief's team could take to validate a candidate
# metric's alignment with real human judgment BEFORE trusting it in a
# rollout decision. Must name both a concrete ACTION and a concrete
# STATISTIC/measurement to pass.
# ---------------------------------------------------------------------------
exercise_7_validation_step = ""  # TODO: one concrete sentence

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting an
# evaluation metric with a real rollout decision, a real team checks that
# every one of the 5 checklist questions was at least considered (even if
# the answer for one is "not applicable here, because..."). Fill in
# exercise_8_considered with all 5 "Q1".."Q5" IDs you considered while
# working through Exercises 1-7 above.
# ---------------------------------------------------------------------------
exercise_8_considered = set()  # TODO: add all 5 "Q1".."Q5" IDs


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 1 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every failure correctly mapped to the checklist.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
