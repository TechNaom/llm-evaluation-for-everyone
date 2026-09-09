"""
Chapter 8 Exercises: Significance Testing for Model and Prompt Comparison -- REFERENCE SOLUTION

See starter.py for the full scenario and task instructions. This file is
the fully filled-in reference and scores a perfect total when run.
"""

import math

CONCEPT_TAXONOMY = {
    "paired_test": "Comparing two candidates scored on the SAME items using their per-item differences (a paired t-test or a sign-flip permutation test).",
    "unpaired_pitfall": "Treating two paired samples as independent, which discards the pairing and loses real statistical power.",
    "mcnemar": "The paired test for BINARY pass/fail outcomes on the same items, built from the discordant pairs only.",
    "effect_size": "A measure (like Cohen's dz) of how BIG a difference is, separate from whether it is statistically significant.",
    "multiple_comparisons": "Correcting for false-positive inflation when testing many candidates, or repeating a comparison, against the same fixed golden set.",
}

EXERCISE_1_SITUATIONS = {
    "same_items_both_prompts": (
        "A team scored the SAME 20-item golden set under both Prompt A and "
        "Prompt B and wants to compare each item's own A-vs-B difference to "
        "zero, rather than treating the two sets of scores as unrelated."
    ),
    "wrong_tool_discards_pairing": (
        "A team pooled all 40 scores (20 from A, 20 from B) and shuffled "
        "them as if they came from two independent samples, even though "
        "the same 20 items were scored under both prompts."
    ),
    "pass_fail_paired_binary": (
        "A team wants to know if Prompt B's pass/fail outcome differs from "
        "Prompt A's on the SAME items, using only the items where the two "
        "prompts actually disagreed."
    ),
    "significant_but_tiny": (
        "A team's comparison came back statistically significant at "
        "n=500, but the actual gap between the two prompts' scores turned "
        "out to be too small to matter for the paging system's users."
    ),
    "twenty_variants_one_set": (
        "A team tested 20 different prompt variants against the same "
        "fixed golden set and wants to avoid falsely declaring a winner "
        "just because one variant happened to clear alpha=0.05 by chance."
    ),
}

# TODO 1
exercise_1_answers = {
    "same_items_both_prompts": "paired_test",
    "wrong_tool_discards_pairing": "unpaired_pitfall",
    "pass_fail_paired_binary": "mcnemar",
    "significant_but_tiny": "effect_size",
    "twenty_variants_one_set": "multiple_comparisons",
}

EXERCISE_2_TOOLS = {
    "sign_flip_diffs": "Randomly flip the sign of each item's paired difference many times to build a null distribution.",
    "pooled_shuffle": "Combine two samples into one pool and reshuffle the pooled values into two new groups, ignoring which item produced which value.",
    "discordant_pairs_table": "Build a 2x2 table of which items each of two candidates passed or failed, and use only the disagreements.",
    "mean_diff_over_std_diff": "Divide the mean of the paired differences by the standard deviation of those differences.",
    "alpha_over_k": "Divide the significance threshold by the number of comparisons being tested.",
}

# TODO 2
exercise_2_answers = {
    "sign_flip_diffs": "paired_test",
    "pooled_shuffle": "unpaired_pitfall",
    "discordant_pairs_table": "mcnemar",
    "mean_diff_over_std_diff": "effect_size",
    "alpha_over_k": "multiple_comparisons",
}

PROMPT_A_SCORES = [3, 2, 5, 3, 5, 5, 2, 4, 4, 3, 2, 3, 5, 2, 4, 3, 5, 4, 4, 4]
PROMPT_B_SCORES = [3, 3, 4, 3, 5, 3, 3, 4, 5, 4, 2, 4, 5, 3, 4, 3, 5, 4, 5, 4]
DIFFS = [b - a for a, b in zip(PROMPT_A_SCORES, PROMPT_B_SCORES)]


def paired_t_test(diffs: list) -> float:
    n = len(diffs)
    mean_d = sum(diffs) / n
    var_d = sum((x - mean_d) ** 2 for x in diffs) / (n - 1)
    std_d = math.sqrt(var_d)
    se_d = std_d / math.sqrt(n)
    return mean_d / se_d if se_d > 0 else 0.0


exercise_3_t = paired_t_test(DIFFS)

PASS_BAR = 4
A_PASS = [1 if s >= PASS_BAR else 0 for s in PROMPT_A_SCORES]
B_PASS = [1 if s >= PASS_BAR else 0 for s in PROMPT_B_SCORES]
CHI2_CRIT_95_DF1 = 3.841


def mcnemar_test(a_pass: list, b_pass: list) -> tuple:
    a_only = sum(1 for a, b in zip(a_pass, b_pass) if a == 1 and b == 0)
    b_only = sum(1 for a, b in zip(a_pass, b_pass) if a == 0 and b == 1)
    discordant = a_only + b_only
    if discordant == 0:
        return 0.0, False
    stat = (a_only - b_only) ** 2 / discordant
    return stat, stat > CHI2_CRIT_95_DF1


exercise_4_mcnemar = mcnemar_test(A_PASS, B_PASS)

DIFFS_SMALL_EFFECT = [0, 1, -1, 0, 0, -2, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0]
DIFFS_LARGE_EFFECT = [1, 1, 2, 1, 1, 1, 0, 1, 2, 1, 1, 1, 1, 0, 1, 1, 2, 1, 1, 1]


def cohens_dz(diffs: list) -> float:
    n = len(diffs)
    mean_d = sum(diffs) / n
    var_d = sum((x - mean_d) ** 2 for x in diffs) / (n - 1)
    std_d = math.sqrt(var_d)
    return mean_d / std_d if std_d > 0 else 0.0


exercise_5_dz_small = cohens_dz(DIFFS_SMALL_EFFECT)
exercise_5_dz_large = cohens_dz(DIFFS_LARGE_EFFECT)

EXERCISE_6_GAPS = {
    "shipped_on_mean_alone": "Brackfield shipped Prompt B because its mean score was higher, with no significance test of any kind run first.",
    "binary_outcome_treated_as_independent": "A team compared Prompt A's and Prompt B's PAIRED pass/fail rates on the same items using an independent-samples proportion test instead of the discordant-pairs approach.",
    "repeated_checks_same_set": "A team re-ran the same significance test against the same fixed golden set five separate times over a month, each time at the standard alpha=0.05, without adjusting the threshold.",
}

# TODO 6
exercise_6_answers = {
    "shipped_on_mean_alone": "paired_test",
    "binary_outcome_treated_as_independent": "mcnemar",
    "repeated_checks_same_set": "multiple_comparisons",
}

# TODO 7
exercise_7_action = (
    "Apply a Bonferroni correction by dividing alpha=0.05 by the number of "
    "prompt variants tested (10), so only a comparison clearing the much "
    "stricter alpha=0.005 threshold counts as a real win, and additionally "
    "require any variant that clears that threshold to also clear a "
    "separate held-out confirmation set before shipping."
)

# TODO 8
exercise_8_considered = {"paired_test", "unpaired_pitfall", "mcnemar", "effect_size", "multiple_comparisons"}


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def _mean(xs):
    return sum(xs) / len(xs)


def _variance_and_se(scores):
    n = len(scores)
    m = _mean(scores)
    var = sum((x - m) ** 2 for x in scores) / (n - 1)
    std = math.sqrt(var)
    se = std / math.sqrt(n)
    return m, var, std, se


def _expected_t(diffs):
    m, _, _, se = _variance_and_se(diffs)
    return m / se if se > 0 else 0.0


def _expected_mcnemar(a_pass, b_pass):
    a_only = sum(1 for a, b in zip(a_pass, b_pass) if a == 1 and b == 0)
    b_only = sum(1 for a, b in zip(a_pass, b_pass) if a == 0 and b == 1)
    discordant = a_only + b_only
    if discordant == 0:
        return 0.0, False
    stat = (a_only - b_only) ** 2 / discordant
    return stat, stat > CHI2_CRIT_95_DF1


def _expected_dz(diffs):
    m, _, std, _ = _variance_and_se(diffs)
    return m / std if std > 0 else 0.0


def score_exercise_1():
    key = {
        "same_items_both_prompts": "paired_test",
        "wrong_tool_discards_pairing": "unpaired_pitfall",
        "pass_fail_paired_binary": "mcnemar",
        "significant_but_tiny": "effect_size",
        "twenty_variants_one_set": "multiple_comparisons",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "sign_flip_diffs": "paired_test",
        "pooled_shuffle": "unpaired_pitfall",
        "discordant_pairs_table": "mcnemar",
        "mean_diff_over_std_diff": "effect_size",
        "alpha_over_k": "multiple_comparisons",
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) == v)
    return correct, len(key)


def score_exercise_3():
    expected = _expected_t(DIFFS)
    correct = 1 if abs(exercise_3_t - expected) < 0.001 else 0
    return correct, 1


def score_exercise_4():
    expected = _expected_mcnemar(A_PASS, B_PASS)
    correct = 0
    if abs(exercise_4_mcnemar[0] - expected[0]) < 0.001:
        correct += 1
    if exercise_4_mcnemar[1] == expected[1]:
        correct += 1
    return correct, 2


def score_exercise_5():
    exp_small = _expected_dz(DIFFS_SMALL_EFFECT)
    exp_large = _expected_dz(DIFFS_LARGE_EFFECT)
    correct = 0
    if abs(exercise_5_dz_small - exp_small) < 0.001:
        correct += 1
    if abs(exercise_5_dz_large - exp_large) < 0.001:
        correct += 1
    return correct, 2


def score_exercise_6():
    key = {
        "shipped_on_mean_alone": "paired_test",
        "binary_outcome_treated_as_independent": "mcnemar",
        "repeated_checks_same_set": "multiple_comparisons",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_action.lower()
    action_words = ["bonferroni", "correct", "held-out", "held out", "confirmation set", "adjust", "divide", "pre-register", "preregister"]
    decision_words = ["alpha", "threshold", "0.05", "significance level", "number of", "n comparisons", "rule"]
    has_action = any(w in text for w in action_words)
    has_decision = any(w in text for w in decision_words)
    return int(has_action) + int(has_decision), 2


def score_exercise_8():
    all_five = set(CONCEPT_TAXONOMY.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map situations to significance-testing concepts", score_exercise_1),
        ("Exercise 2 -- tool-to-concept matching", score_exercise_2),
        ("Exercise 3 -- paired t-test arithmetic", score_exercise_3),
        ("Exercise 4 -- McNemar's test arithmetic", score_exercise_4),
        ("Exercise 5 -- Cohen's dz effect-size arithmetic", score_exercise_5),
        ("Exercise 6 -- concept-to-gap full mapping", score_exercise_6),
        ("Exercise 7 -- concrete multiple-comparisons action", score_exercise_7),
        ("Exercise 8 -- full-taxonomy completeness check", score_exercise_8),
    ]
    total_correct = 0
    total_possible = 0
    print("Chapter 8 Exercises -- Score Report (REFERENCE SOLUTION)")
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
