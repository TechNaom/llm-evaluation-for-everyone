"""
Chapter 7 Exercises: Sample Size, Variance, and Confidence Intervals

Scenario for these exercises (deliberately different from the lesson's
Emberdale Logistics Group/DelayReplyDraft hook, so you apply the
variance/CI/sample-size toolkit fresh, not just recall the lesson's
answers):

    Briarcombe Telecom is a fictional regional internet and phone
    provider. OutageReplyDraft is an LLM tool that drafts customer
    replies during service outages (stating the real outage cause and
    the correct service-credit policy), scored 0-5 by an LLM judge
    against a rubric before it reaches a support agent's queue.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

import math

CONCEPT_TAXONOMY = {
    "standard_error": "How much a sample MEAN would wobble across repeated samples of the same size (std / sqrt(n)).",
    "ci_mean": "A range that plausibly contains the TRUE mean score, built from the standard error and a critical value.",
    "ci_proportion": "A range that plausibly contains the TRUE pass rate, using a formula (like Wilson) that can never leave [0, 1].",
    "sample_size": "How many items are needed to reliably detect a real gap of a given size (a minimum-detectable-effect calculation).",
    "bootstrap": "A confidence interval built by resampling the observed data itself, with replacement, rather than assuming a normal or binomial shape.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five OutageReplyDraft situations to the single concept
# (from CONCEPT_TAXONOMY's keys) that best explains each one.
# ---------------------------------------------------------------------------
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

# TODO 1: fill in the concept key (e.g. "standard_error") for each
# situation above that fits one of the five CONCEPT_TAXONOMY keys.
exercise_1_answers = {
    "wobble_question": "",     # TODO
    "true_mean_range": "",     # TODO
    "true_rate_range": "",     # TODO
    "how_many_needed": "",     # TODO
    "no_clean_formula": "",    # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Tool-to-concept matching. For each tool description below,
# name the concept category (from CONCEPT_TAXONOMY's keys) it belongs to.
# ---------------------------------------------------------------------------
EXERCISE_2_TOOLS = {
    "std_over_sqrt_n": "Divide the sample's standard deviation by the square root of n.",
    "wilson_formula": "Use a formula derived from the binomial distribution that stays inside [0, 1] even for small n or extreme p.",
    "z_or_t_times_se": "Multiply a critical value (z or t) by the standard error and add/subtract it from the point estimate.",
    "resample_with_replacement": "Draw a new sample of the same size from the original data, WITH replacement, thousands of times.",
    "invert_margin_of_error": "Rearrange the margin-of-error formula to solve for n instead of for the margin.",
}

# TODO 2: fill in the concept category key each tool above most directly
# belongs to. Note: "z_or_t_times_se" and "wilson_formula" both build
# confidence intervals but for DIFFERENT quantities -- pick the specific one.
exercise_2_answers = {
    "std_over_sqrt_n": "",             # TODO
    "wilson_formula": "",              # TODO
    "z_or_t_times_se": "",             # TODO
    "resample_with_replacement": "",   # TODO
    "invert_margin_of_error": "",      # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: standard error) -- implement standard_error()
# for Briarcombe's own 20-item OutageReplyDraft pilot batch.
# ---------------------------------------------------------------------------
OUTAGE_SCORES = [5,5,4,3,5,4,5,4,2,5,4,5,3,5,4,5,4,5,3,5]


def standard_error(scores: list) -> float:
    """TODO 3: compute the standard error of the MEAN: sample standard
    deviation (Bessel-corrected, divide by n-1) divided by sqrt(n)."""
    return 0.0  # TODO: replace with a real computed value


exercise_3_se = standard_error(OUTAGE_SCORES)

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: Wilson interval) -- implement wilson_interval()
# for a pass rate, matching this chapter's own formula.
# ---------------------------------------------------------------------------


def wilson_interval(p_hat: float, n: int, z: float = 1.96) -> tuple:
    """TODO 4: implement the Wilson score interval:
    denom = 1 + z**2/n
    center = (p_hat + z**2/(2*n)) / denom
    halfwidth = (z/denom) * sqrt(p_hat*(1-p_hat)/n + z**2/(4*n**2))
    return (center - halfwidth, center + halfwidth)"""
    return (0.0, 0.0)  # TODO: replace with a real computed tuple


PASSES = sum(1 for s in OUTAGE_SCORES if s >= 4)
P_HAT = PASSES / len(OUTAGE_SCORES)
exercise_4_ci = wilson_interval(P_HAT, len(OUTAGE_SCORES))

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: sample size for a proportion) -- implement
# proportion_min_n(), the same formula this chapter verified against NIST.
# ---------------------------------------------------------------------------


def proportion_min_n(p_hat: float, delta: float, z: float = 1.96) -> int:
    """TODO 5: implement n >= z**2 * p_hat*(1-p_hat) / delta**2, rounded UP
    (math.ceil) -- a sizing FLOOR, not a target to shrink toward."""
    return 0  # TODO: replace with a real computed value


exercise_5_n_for_10pt_gap = proportion_min_n(0.75, 0.10)
exercise_5_n_for_5pt_gap = proportion_min_n(0.75, 0.05)

# ---------------------------------------------------------------------------
# Exercise 6 -- Concept-to-gap full mapping. Fill in the CONCEPT_TAXONOMY key
# that is the SINGLE best-fit concept for each of the three fresh gaps below.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "reported_point_only": "Briarcombe's dashboard shows '82% pass rate' with no range or margin of error anywhere on the page.",
    "shipped_without_sizing": "A prompt change was approved from a 12-item sample with no check for whether 12 items could even detect the gap the team cared about.",
    "skewed_latency_metric": "A response-time metric is heavily right-skewed (a few very slow outliers), and no standard formula for its confidence interval fits cleanly.",
}

# TODO 6: fill in the concept category key for each gap above.
exercise_6_answers = {
    "reported_point_only": "",     # TODO
    "shipped_without_sizing": "",  # TODO
    "skewed_latency_metric": "",   # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete action) -- Name ONE concrete action
# Briarcombe's team should take when a point estimate clears a launch bar
# but the sample might be too small to trust that. Must name both a concrete
# ACTION and a concrete DECISION RULE for what counts as "big enough."
# ---------------------------------------------------------------------------
exercise_7_sizing_action = ""  # TODO: one concrete sentence

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting a
# reported eval score, confirm every concept was at least considered. Fill in
# exercise_8_considered with all 5 CONCEPT_TAXONOMY keys you considered while
# working through Exercises 1-7.
# ---------------------------------------------------------------------------
exercise_8_considered = set()  # TODO: add all 5 concept keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    print("Chapter 7 Exercises -- Score Report")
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
