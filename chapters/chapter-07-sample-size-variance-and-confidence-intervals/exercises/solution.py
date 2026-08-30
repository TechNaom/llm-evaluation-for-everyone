"""
Chapter 7 Exercises: Sample Size, Variance, and Confidence Intervals -- REFERENCE SOLUTION

See starter.py for the full scenario and task instructions. This file is
the fully filled-in reference and scores a perfect total when run.
"""

import math

CONCEPT_TAXONOMY = {
    "standard_error": "How much a sample MEAN would wobble across repeated samples of the same size (std / sqrt(n)).",
    "ci_mean": "A range that plausibly contains the TRUE mean score, built from the standard error and a critical value.",
    "ci_proportion": "A range that plausibly contains the TRUE pass rate, using a formula (like Wilson) that can never leave [0, 1].",
    "sample_size": "How many items are needed to reliably detect a real gap of a given size (a minimum-detectable-effect calculation).",
    "bootstrap": "A confidence interval built by resampling the observed data itself, with replacement, rather than assuming a normal or binomial shape.",
}

EXERCISE_1_SITUATIONS = {
    "wobble_question": (
        "A team wants to know: if we pulled a different 20-item sample "
        "from the same underlying quality, how much would the average "
        "judge score move around?"
    ),
    "true_mean_range": (
        "A team has a mean score of 4.25 from 20 items and wants an "
        "honest range for where the TRUE mean score actually sits, not "
        "just the single point 4.25."
    ),
    "true_rate_range": (
        "A team has an 80% pass rate from 20 items and wants a range "
        "for the TRUE pass rate that can never claim more than 100% or "
        "less than 0%."
    ),
    "how_many_needed": (
        "Before collecting any data, a team wants to know how many "
        "items they need to reliably tell an 80% pass rate apart from "
        "a 70% one."
    ),
    "no_clean_formula": (
        "A team has a heavily skewed latency metric with no obvious "
        "textbook formula for its confidence interval, so they resample "
        "the observed data itself many times instead."
    ),
}

# TODO 1
exercise_1_answers = {
    "wobble_question": "standard_error",
    "true_mean_range": "ci_mean",
    "true_rate_range": "ci_proportion",
    "how_many_needed": "sample_size",
    "no_clean_formula": "bootstrap",
}

EXERCISE_2_TOOLS = {
    "std_over_sqrt_n": "Divide the sample's standard deviation by the square root of n.",
    "wilson_formula": "Use a formula derived from the binomial distribution that stays inside [0, 1] even for small n or extreme p.",
    "z_or_t_times_se": "Multiply a critical value (z or t) by the standard error and add/subtract it from the point estimate.",
    "resample_with_replacement": "Draw a new sample of the same size from the original data, WITH replacement, thousands of times.",
    "invert_margin_of_error": "Rearrange the margin-of-error formula to solve for n instead of for the margin.",
}

# TODO 2
exercise_2_answers = {
    "std_over_sqrt_n": "standard_error",
    "wilson_formula": "ci_proportion",
    "z_or_t_times_se": "ci_mean",
    "resample_with_replacement": "bootstrap",
    "invert_margin_of_error": "sample_size",
}

OUTAGE_SCORES = [5,5,4,3,5,4,5,4,2,5,4,5,3,5,4,5,4,5,3,5]


def standard_error(scores: list) -> float:
    n = len(scores)
    mean = sum(scores) / n
    var = sum((x - mean) ** 2 for x in scores) / (n - 1)
    std = math.sqrt(var)
    return std / math.sqrt(n)


exercise_3_se = standard_error(OUTAGE_SCORES)


def wilson_interval(p_hat: float, n: int, z: float = 1.96) -> tuple:
    denom = 1 + z**2 / n
    center = (p_hat + z**2 / (2 * n)) / denom
    halfwidth = (z / denom) * math.sqrt(p_hat * (1 - p_hat) / n + z**2 / (4 * n**2))
    return (center - halfwidth, center + halfwidth)


PASSES = sum(1 for s in OUTAGE_SCORES if s >= 4)
P_HAT = PASSES / len(OUTAGE_SCORES)
exercise_4_ci = wilson_interval(P_HAT, len(OUTAGE_SCORES))


def proportion_min_n(p_hat: float, delta: float, z: float = 1.96) -> int:
    return math.ceil(z**2 * p_hat * (1 - p_hat) / delta**2)


exercise_5_n_for_10pt_gap = proportion_min_n(0.75, 0.10)
exercise_5_n_for_5pt_gap = proportion_min_n(0.75, 0.05)

EXERCISE_6_GAPS = {
    "reported_point_only": "Briarcombe's dashboard shows '82% pass rate' with no range or margin of error anywhere on the page.",
    "shipped_without_sizing": "A prompt change was approved from a 12-item sample with no check for whether 12 items could even detect the gap the team cared about.",
    "skewed_latency_metric": "A response-time metric is heavily right-skewed (a few very slow outliers), and no standard formula for its confidence interval fits cleanly.",
}

# TODO 6
exercise_6_answers = {
    "reported_point_only": "ci_proportion",
    "shipped_without_sizing": "sample_size",
    "skewed_latency_metric": "bootstrap",
}

# TODO 7
exercise_7_sizing_action = (
    "Compute the Wilson confidence interval around the observed pass rate "
    "and check its LOWER bound against the launch bar rather than the point "
    "estimate, and separately compute the required sample size (n >= "
    "z^2*p(1-p)/delta^2) for the smallest gap that matters -- only ship if "
    "the current n already meets or exceeds that required minimum n; "
    "otherwise grow the sample before deciding."
)

# TODO 8
exercise_8_considered = {"standard_error", "ci_mean", "ci_proportion", "sample_size", "bootstrap"}


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def _expected_se(scores):
    n = len(scores)
    mean = sum(scores) / n
    var = sum((x - mean) ** 2 for x in scores) / (n - 1)
    std = math.sqrt(var)
    return std / math.sqrt(n)


def _expected_wilson(p_hat, n, z=1.96):
    denom = 1 + z**2 / n
    center = (p_hat + z**2 / (2 * n)) / denom
    halfwidth = (z / denom) * math.sqrt(p_hat * (1 - p_hat) / n + z**2 / (4 * n**2))
    return (center - halfwidth, center + halfwidth)


def _expected_prop_min_n(p_hat, delta, z=1.96):
    return math.ceil(z**2 * p_hat * (1 - p_hat) / delta**2)


def score_exercise_1():
    key = {
        "wobble_question": "standard_error",
        "true_mean_range": "ci_mean",
        "true_rate_range": "ci_proportion",
        "how_many_needed": "sample_size",
        "no_clean_formula": "bootstrap",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "std_over_sqrt_n": "standard_error",
        "wilson_formula": "ci_proportion",
        "z_or_t_times_se": "ci_mean",
        "resample_with_replacement": "bootstrap",
        "invert_margin_of_error": "sample_size",
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) == v)
    return correct, len(key)


def score_exercise_3():
    expected = _expected_se(OUTAGE_SCORES)
    correct = 1 if abs(exercise_3_se - expected) < 0.001 else 0
    return correct, 1


def score_exercise_4():
    expected = _expected_wilson(P_HAT, len(OUTAGE_SCORES))
    correct = 0
    if abs(exercise_4_ci[0] - expected[0]) < 0.001:
        correct += 1
    if abs(exercise_4_ci[1] - expected[1]) < 0.001:
        correct += 1
    return correct, 2


def score_exercise_5():
    exp10 = _expected_prop_min_n(0.75, 0.10)
    exp05 = _expected_prop_min_n(0.75, 0.05)
    correct = 0
    if exercise_5_n_for_10pt_gap == exp10:
        correct += 1
    if exercise_5_n_for_5pt_gap == exp05:
        correct += 1
    return correct, 2


def score_exercise_6():
    key = {
        "reported_point_only": "ci_proportion",
        "shipped_without_sizing": "sample_size",
        "skewed_latency_metric": "bootstrap",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_sizing_action.lower()
    action_words = ["confidence interval", "ci", "bootstrap", "wilson", "resample", "recompute", "collect more", "grow the sample"]
    decision_words = ["threshold", "n >=", "n>=", "required n", "minimum", "floor", "lower bound", "rule", "sample size"]
    has_action = any(w in text for w in action_words)
    has_decision = any(w in text for w in decision_words)
    return int(has_action) + int(has_decision), 2


def score_exercise_8():
    all_five = set(CONCEPT_TAXONOMY.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map situations to statistical concepts", score_exercise_1),
        ("Exercise 2 -- tool-to-concept matching", score_exercise_2),
        ("Exercise 3 -- standard error arithmetic", score_exercise_3),
        ("Exercise 4 -- Wilson interval arithmetic", score_exercise_4),
        ("Exercise 5 -- proportion sample-size arithmetic", score_exercise_5),
        ("Exercise 6 -- concept-to-gap full mapping", score_exercise_6),
        ("Exercise 7 -- concrete sizing action", score_exercise_7),
        ("Exercise 8 -- full-taxonomy completeness check", score_exercise_8),
    ]
    total_correct = 0
    total_possible = 0
    print("Chapter 7 Exercises -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")


if __name__ == "__main__":
    main()
