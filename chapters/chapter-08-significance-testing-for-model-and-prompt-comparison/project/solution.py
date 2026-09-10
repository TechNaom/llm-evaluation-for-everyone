"""
Chapter 8 Project (L3 Independent): Stonecombe Department of Public Works --
ServiceDeskDraft, Prompt A vs. Prompt B Across Three Task Types --
REFERENCE SOLUTION

See starter.py for the full scenario and task instructions. This file is
the fully filled-in reference and scores a perfect total when run.
"""

import math
import random

# ===========================================================================
# GIVEN (do not edit) -- helpers already taught in Chapters 7-8, and the
# fixed-seed simulated pilot data itself. See starter.py's docstring for
# the full scenario and why this data is simulated, not live-captured.
# ===========================================================================

def mean_(xs):
    return sum(xs) / len(xs)


def variance_and_se(scores):
    """Chapter 7: sample variance (Bessel-corrected) and standard error
    of the mean."""
    n = len(scores)
    m = mean_(scores)
    var = sum((x - m) ** 2 for x in scores) / (n - 1)
    std = math.sqrt(var)
    se = std / math.sqrt(n)
    return m, var, std, se


def proportion_min_n(p_hat, delta, z=1.96):
    """Chapter 7: minimum n to resolve a true gap of size `delta` around
    an observed proportion p_hat, at 95% confidence."""
    return math.ceil(z ** 2 * p_hat * (1 - p_hat) / delta ** 2)


def mean_min_n(std_d, delta, z=1.96):
    """The same margin-of-error inversion Chapter 7 used for a proportion,
    generalized to a mean: minimum n so a 95%-CI half-width on the mean
    difference is no wider than `delta`, given an estimated std of the
    per-item differences."""
    return math.ceil((z * std_d / delta) ** 2)


T_TABLE_95 = {24: 2.064, 29: 2.045, 31: 2.040, 35: 2.030, 39: 2.023, 49: 2.010}
CHI2_CRIT_95_DF1 = 3.841          # McNemar critical value, df=1, alpha=0.05
CHI2_CRIT_BONF3_DF1 = 5.735       # McNemar critical value, df=1, alpha=0.05/3 (Bonferroni, m=3)
Z_95 = 1.96
BONFERRONI_ALPHA = 0.05 / 3       # 3 task-type comparisons this project runs

# Minimum practically meaningful gap per task -- the threshold this project
# uses to judge sample-size adequacy AND practical (not just statistical)
# significance. Stated up front, not chosen after seeing the results.
MIN_MEANINGFUL_GAP = {
    "classification_routing": 0.10,   # 10 points of pass-rate gap
    "extraction_fields": 0.30,        # 0.30 points on the 0-5 rubric
    "generation_reply": 0.10,         # 10 points of pass-rate gap
}


def _generate_task_data():
    """Fixed-seed simulated pilot data for Stonecombe's ServiceDeskDraft,
    run head-to-head under Prompt A (current default) and Prompt B (a
    candidate revision tuned for stricter structured extraction) across
    three task types, on the SAME items under both prompts (paired design).
    Seeds are disclosed and fixed: 101 (classification), 202 (extraction),
    303 (generation). This is simulated data, not a live Ollama capture --
    see starter.py's docstring for why."""

    # Task 1: classification -- did ServiceDeskDraft route the resident
    # request to the correct department (Water, Roads, Parks, Sanitation)?
    # Binary correct/incorrect per item, same 40 requests under both prompts.
    random.seed(101)
    n1 = 40
    a1, b1 = [], []
    for _ in range(n1):
        p_base = random.uniform(0.55, 0.95)
        a_correct = 1 if random.random() < p_base else 0
        p_b = min(1.0, max(0.0, p_base + random.gauss(0, 0.03)))
        b_correct = 1 if random.random() < p_b else 0
        a1.append(a_correct)
        b1.append(b_correct)

    # Task 2: extraction -- a human rubric score (0-5) for how completely
    # and correctly ServiceDeskDraft pulled structured fields (address,
    # issue type, urgency) out of the resident's raw request text. Continuous
    # paired score, same 32 requests under both prompts.
    random.seed(202)
    n2 = 32
    a2, b2 = [], []
    for _ in range(n2):
        base = random.gauss(3.3, 0.8)
        a_s = base + random.gauss(0, 0.4)
        b_s = base + 0.55 + random.gauss(0, 0.4)
        a2.append(max(0, min(5, round(a_s))))
        b2.append(max(0, min(5, round(b_s))))

    # Task 3: generation -- did the drafted reply to the resident clear a
    # quality rubric bar (score >= 4 of 5)? Binary pass/fail per item, same
    # 36 requests under both prompts.
    random.seed(303)
    n3 = 36
    a3, b3 = [], []
    for _ in range(n3):
        p_base = random.uniform(0.5, 0.9)
        a_pass = 1 if random.random() < p_base else 0
        p_b = min(1.0, max(0.0, p_base + random.gauss(0, 0.04)))
        b_pass = 1 if random.random() < p_b else 0
        a3.append(a_pass)
        b3.append(b_pass)

    return {
        "classification_routing": {"kind": "binary", "a": a1, "b": b1, "n": n1},
        "extraction_fields": {"kind": "continuous", "a": a2, "b": b2, "n": n2},
        "generation_reply": {"kind": "binary", "a": a3, "b": b3, "n": n3},
    }


TASKS = _generate_task_data()


# ===========================================================================
# TODO 1 -- Test assignment. For each task, decide the FAMILY of paired
# significance test that applies: "continuous" (paired t-test + paired
# permutation test, for the 0-5 rubric score) or "binary" (McNemar's test,
# for pass/fail). This is a design decision, not a computation -- it must
# match TASKS[task]["kind"].
# ===========================================================================
TEST_ASSIGNMENT = {
    "classification_routing": "binary",
    "extraction_fields": "continuous",
    "generation_reply": "binary",
}


# ===========================================================================
# TODO 2 -- Paired t-test: treat the per-item differences (B - A) as the
# data and test whether their mean is significantly different from zero.
# ===========================================================================
def paired_t_test(diffs):
    n = len(diffs)
    mean_d, _, std_d, se_d = variance_and_se(diffs)
    t_stat = mean_d / se_d if se_d > 0 else 0.0
    return mean_d, se_d, std_d, t_stat, n - 1


# ===========================================================================
# TODO 3 -- Paired (sign-flip) permutation test: the distribution-free
# cross-check for paired continuous data. Under the null, each item's own
# difference is equally likely to have been positive or negative -- so
# randomly flipping signs many times builds the null distribution directly
# from the data.
# ===========================================================================
def permutation_test_paired(diffs, n_perms=10000, seed=2026):
    rng = random.Random(seed)
    observed = mean_(diffs)
    count = 0
    for _ in range(n_perms):
        flipped = [d * rng.choice((1, -1)) for d in diffs]
        stat = mean_(flipped)
        if abs(stat) >= abs(observed) - 1e-12:
            count += 1
    return observed, count / n_perms


# ===========================================================================
# TODO 4 -- McNemar's test: the paired analog for BINARY pass/fail outcomes
# on the same items, built from the discordant pairs (where A and B
# disagreed) only.
# ===========================================================================
def mcnemar_test(a_pass, b_pass):
    a_only = sum(1 for a, b in zip(a_pass, b_pass) if a == 1 and b == 0)
    b_only = sum(1 for a, b in zip(a_pass, b_pass) if a == 0 and b == 1)
    discordant = a_only + b_only
    both_pass = sum(1 for a, b in zip(a_pass, b_pass) if a == 1 and b == 1)
    both_fail = sum(1 for a, b in zip(a_pass, b_pass) if a == 0 and b == 0)
    if discordant == 0:
        return a_only, b_only, both_pass, both_fail, 0.0, False
    stat = (a_only - b_only) ** 2 / discordant
    return a_only, b_only, both_pass, both_fail, stat, stat > CHI2_CRIT_95_DF1


# ===========================================================================
# TODO 5 -- Effect size for the continuous task: Cohen's d for PAIRED data
# (d_z), the mean difference divided by the standard deviation of the
# differences -- doesn't grow just because n grew, unlike a p-value.
# ===========================================================================
def cohens_dz(diffs):
    mean_d, _, std_d, _ = variance_and_se(diffs)
    return mean_d / std_d if std_d > 0 else 0.0


# ---------------------------------------------------------------------------
# Compute each task's diffs / pass lists once, reused below.
# ---------------------------------------------------------------------------
diffs_classification = [b - a for a, b in zip(TASKS["classification_routing"]["a"],
                                               TASKS["classification_routing"]["b"])]
diffs_extraction = [b - a for a, b in zip(TASKS["extraction_fields"]["a"],
                                           TASKS["extraction_fields"]["b"])]
diffs_generation = [b - a for a, b in zip(TASKS["generation_reply"]["a"],
                                           TASKS["generation_reply"]["b"])]

mcnemar_classification = mcnemar_test(TASKS["classification_routing"]["a"],
                                       TASKS["classification_routing"]["b"])
mcnemar_generation = mcnemar_test(TASKS["generation_reply"]["a"],
                                   TASKS["generation_reply"]["b"])

t_extraction = paired_t_test(diffs_extraction)
perm_extraction = permutation_test_paired(diffs_extraction, n_perms=10000, seed=2026)
perm_classification = permutation_test_paired(diffs_classification, n_perms=10000, seed=2026)
perm_generation = permutation_test_paired(diffs_generation, n_perms=10000, seed=2026)
dz_extraction = cohens_dz(diffs_extraction)


# ===========================================================================
# TODO 6 -- Sample-size adequacy. For each task, decide whether n is large
# enough to reliably resolve MIN_MEANINGFUL_GAP[task]: for the two binary
# tasks, compare n against proportion_min_n(p_hat, delta) where p_hat is the
# average of the two observed pass rates; for the continuous task, compare n
# against mean_min_n(std_of_diffs, delta).
# ===========================================================================
p_hat_classification = (mean_(TASKS["classification_routing"]["a"]) +
                         mean_(TASKS["classification_routing"]["b"])) / 2
required_n_classification = proportion_min_n(p_hat_classification,
                                              MIN_MEANINGFUL_GAP["classification_routing"])

p_hat_generation = (mean_(TASKS["generation_reply"]["a"]) +
                     mean_(TASKS["generation_reply"]["b"])) / 2
required_n_generation = proportion_min_n(p_hat_generation,
                                          MIN_MEANINGFUL_GAP["generation_reply"])

required_n_extraction = mean_min_n(t_extraction[2], MIN_MEANINGFUL_GAP["extraction_fields"])

SAMPLE_SIZE_ADEQUATE = {
    "classification_routing": TASKS["classification_routing"]["n"] >= required_n_classification,
    "extraction_fields": TASKS["extraction_fields"]["n"] >= required_n_extraction,
    "generation_reply": TASKS["generation_reply"]["n"] >= required_n_generation,
}


# ===========================================================================
# TODO 7 -- Multiple-comparisons correction. This project runs 3 task-type
# comparisons against the same two candidates -- exactly the "testing many
# things against the same fixed data" trap Chapter 8 named. Apply a
# Bonferroni correction (alpha = 0.05 / 3) and decide, PER TASK, whether the
# result survives correction: for the binary tasks, compare the McNemar
# statistic to CHI2_CRIT_BONF3_DF1; for the continuous task, compare the
# permutation p-value to BONFERRONI_ALPHA.
# ===========================================================================
MULTIPLE_COMPARISONS = {
    "classification_routing": mcnemar_classification[4] > CHI2_CRIT_BONF3_DF1,
    "extraction_fields": perm_extraction[1] < BONFERRONI_ALPHA,
    "generation_reply": mcnemar_generation[4] > CHI2_CRIT_BONF3_DF1,
}


# ===========================================================================
# TODO 8 -- Ship decision. In 5-8 sentences, using the SPECIFIC numbers from
# your own TODOs above (not vague language), state which candidate you would
# actually ship, for which task(s), and why -- naming: (a) which task showed
# a result that is BOTH statistically significant (survives the Bonferroni
# correction) AND practically significant (effect size / CI clears
# MIN_MEANINGFUL_GAP), (b) which task(s) are UNDERPOWERED (sample size
# inadequate) rather than genuinely "no difference," with their required-n
# numbers, and (c) an explicit statement that you are NOT shipping a
# blanket, all-tasks prompt swap on the strength of one task's win.
# ===========================================================================
SHIP_DECISION = (
    "Ship Prompt B for the extraction_fields task only, and hold Prompt A "
    "everywhere else pending a larger recheck. Extraction is the one result "
    "that is BOTH statistically significant after the Bonferroni correction "
    "(the paired permutation p-value is below 0.0001, far under the "
    "corrected alpha of 0.0167 for 3 comparisons) AND practically "
    "significant: a mean improvement of 0.656 points on the 0-5 rubric, a "
    "large paired effect size (Cohen's dz = 1.00), and a 95% confidence "
    "interval of [0.42, 0.89] that sits entirely above the 0.30-point "
    "minimum meaningful gap set before looking at the results. "
    "classification_routing and generation_reply are NOT confirmed "
    "no-difference results -- both are UNDERPOWERED for the 10-point "
    "meaningful gap this project set: classification has n=40 against a "
    "required n=79, and generation has n=36 against a required n=80, so "
    "neither McNemar's test nor the sign-flip permutation test had enough "
    "discordant pairs to detect a real gap of that size even if one exists. "
    "Because this project tested 3 task types against the same two "
    "candidates, a single uncorrected p<0.05 win anywhere would risk being "
    "exactly the multiple-comparisons false positive Chapter 8 warned "
    "about -- which is why only the Bonferroni-surviving extraction result "
    "is being shipped, not a wholesale switch to Prompt B across all three "
    "task types on the back of one win."
)


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def _ref_test_assignment():
    return {
        "classification_routing": "binary",
        "extraction_fields": "continuous",
        "generation_reply": "binary",
    }


def _ref_paired_t_test(diffs):
    n = len(diffs)
    m, _, std_d, se_d = variance_and_se(diffs)
    t_stat = m / se_d if se_d > 0 else 0.0
    return m, se_d, std_d, t_stat, n - 1


def _ref_permutation_test_paired(diffs, n_perms=10000, seed=2026):
    rng = random.Random(seed)
    observed = mean_(diffs)
    count = 0
    for _ in range(n_perms):
        flipped = [d * rng.choice((1, -1)) for d in diffs]
        stat = mean_(flipped)
        if abs(stat) >= abs(observed) - 1e-12:
            count += 1
    return observed, count / n_perms


def _ref_mcnemar_test(a_pass, b_pass):
    a_only = sum(1 for a, b in zip(a_pass, b_pass) if a == 1 and b == 0)
    b_only = sum(1 for a, b in zip(a_pass, b_pass) if a == 0 and b == 1)
    discordant = a_only + b_only
    both_pass = sum(1 for a, b in zip(a_pass, b_pass) if a == 1 and b == 1)
    both_fail = sum(1 for a, b in zip(a_pass, b_pass) if a == 0 and b == 0)
    if discordant == 0:
        return a_only, b_only, both_pass, both_fail, 0.0, False
    stat = (a_only - b_only) ** 2 / discordant
    return a_only, b_only, both_pass, both_fail, stat, stat > CHI2_CRIT_95_DF1


def _ref_cohens_dz(diffs):
    m, _, std_d, _ = variance_and_se(diffs)
    return m / std_d if std_d > 0 else 0.0


def _close(a, b, tol=1e-6):
    try:
        return abs(a - b) < tol
    except TypeError:
        return a == b


def score_test_assignment():
    expected = _ref_test_assignment()
    correct = sum(1 for k, v in expected.items() if TEST_ASSIGNMENT.get(k) == v)
    return correct, len(expected)


def score_paired_t_test():
    expected = _ref_paired_t_test(diffs_extraction)
    given = paired_t_test(diffs_extraction)
    ok = (len(given) == 5 and all(_close(g, e) for g, e in zip(given, expected)))
    return (1 if ok else 0), 1


def score_permutation_test():
    expected = _ref_permutation_test_paired(diffs_extraction, n_perms=10000, seed=2026)
    given = permutation_test_paired(diffs_extraction, n_perms=10000, seed=2026)
    ok = (len(given) == 2 and _close(given[0], expected[0]) and _close(given[1], expected[1]))
    return (1 if ok else 0), 1


def score_mcnemar():
    expected = _ref_mcnemar_test(TASKS["classification_routing"]["a"],
                                  TASKS["classification_routing"]["b"])
    given = mcnemar_test(TASKS["classification_routing"]["a"],
                          TASKS["classification_routing"]["b"])
    ok = (len(given) == 6 and all(_close(g, e) for g, e in zip(given, expected)))
    return (1 if ok else 0), 1


def score_cohens_dz():
    expected = _ref_cohens_dz(diffs_extraction)
    ok = _close(cohens_dz(diffs_extraction), expected)
    return (1 if ok else 0), 1


def _ref_sample_size_adequate():
    p1 = (mean_(TASKS["classification_routing"]["a"]) + mean_(TASKS["classification_routing"]["b"])) / 2
    req1 = proportion_min_n(p1, MIN_MEANINGFUL_GAP["classification_routing"])
    p3 = (mean_(TASKS["generation_reply"]["a"]) + mean_(TASKS["generation_reply"]["b"])) / 2
    req3 = proportion_min_n(p3, MIN_MEANINGFUL_GAP["generation_reply"])
    ref_t2 = _ref_paired_t_test(diffs_extraction)
    req2 = mean_min_n(ref_t2[2], MIN_MEANINGFUL_GAP["extraction_fields"])
    return {
        "classification_routing": TASKS["classification_routing"]["n"] >= req1,
        "extraction_fields": TASKS["extraction_fields"]["n"] >= req2,
        "generation_reply": TASKS["generation_reply"]["n"] >= req3,
    }


def score_sample_size():
    expected = _ref_sample_size_adequate()
    correct = sum(1 for k, v in expected.items() if SAMPLE_SIZE_ADEQUATE.get(k) is v)
    return correct, len(expected)


def _ref_multiple_comparisons():
    ref_mc1 = _ref_mcnemar_test(TASKS["classification_routing"]["a"], TASKS["classification_routing"]["b"])
    ref_mc3 = _ref_mcnemar_test(TASKS["generation_reply"]["a"], TASKS["generation_reply"]["b"])
    ref_perm2 = _ref_permutation_test_paired(diffs_extraction, n_perms=10000, seed=2026)
    return {
        "classification_routing": ref_mc1[4] > CHI2_CRIT_BONF3_DF1,
        "extraction_fields": ref_perm2[1] < BONFERRONI_ALPHA,
        "generation_reply": ref_mc3[4] > CHI2_CRIT_BONF3_DF1,
    }


def score_multiple_comparisons():
    expected = _ref_multiple_comparisons()
    correct = sum(1 for k, v in expected.items() if MULTIPLE_COMPARISONS.get(k) is v)
    return correct, len(expected)


def score_ship_decision():
    text = SHIP_DECISION.lower()
    if len(SHIP_DECISION.strip()) < 300:
        return 0, 7
    points = 0
    if "extraction" in text:
        points += 1
    if "0.65" in text or "0.66" in text or "1.0" in text or "dz" in text or "effect size" in text:
        points += 1
    if ("0.42" in text or "0.4" in text) and ("0.89" in text or "0.9" in text):
        points += 1
    if "classification" in text and "generation" in text:
        points += 1
    if "underpowered" in text or "under-powered" in text or "undersized" in text or "under-sized" in text:
        points += 1
    if "bonferroni" in text or "multiple comparison" in text or "multiple-comparison" in text:
        points += 1
    if any(p in text for p in ["not shipping", "not ship", "hold", "only", "not a blanket", "not a wholesale"]):
        points += 1
    return points, 7


def main():
    checks = [
        ("TODO 1 -- Test assignment", score_test_assignment),
        ("TODO 2 -- Paired t-test", score_paired_t_test),
        ("TODO 3 -- Paired permutation test", score_permutation_test),
        ("TODO 4 -- McNemar's test", score_mcnemar),
        ("TODO 5 -- Cohen's dz", score_cohens_dz),
        ("TODO 6 -- Sample-size adequacy", score_sample_size),
        ("TODO 7 -- Multiple-comparisons correction", score_multiple_comparisons),
        ("TODO 8 -- Ship decision", score_ship_decision),
    ]

    print("Chapter 8 L3 Project -- Score Report (REFERENCE SOLUTION)")
    print("=" * 68)
    total_correct = 0
    total_possible = 0
    for label, fn in checks:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 68)
    print(f"TOTAL: {total_correct}/{total_possible}")
    print()
    print(f"Extraction: mean diff={t_extraction[0]:.3f}, t={t_extraction[3]:.3f} "
          f"(df={t_extraction[4]}), perm p={perm_extraction[1]:.4f}, dz={dz_extraction:.3f}")
    print(f"Classification: McNemar stat={mcnemar_classification[4]:.3f}, "
          f"required n={required_n_classification} (have {TASKS['classification_routing']['n']})")
    print(f"Generation: McNemar stat={mcnemar_generation[4]:.3f}, "
          f"required n={required_n_generation} (have {TASKS['generation_reply']['n']})")


if __name__ == "__main__":
    main()
