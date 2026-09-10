"""
Chapter 8 Project (L3 Independent): Stonecombe Department of Public Works --
ServiceDeskDraft, Prompt A vs. Prompt B Across Three Task Types

This is the course's third project -- the L3 INDEPENDENT project (per the
curriculum map's project ladder: "run a statistically rigorous comparison
of two prompt/model candidates across multiple task types, no scaffold").
Unlike the L1 project (a fully open diagnosis exercise) and the L2 project
(a partial scaffold you audit), this project hands you no pre-built
statistical functions at all -- you write every test from scratch, exactly
as Chapters 7-8 taught, and you decide which tool applies where. See
README.md for the full scoping explanation and RUBRIC.md for grading
criteria.

THE SYSTEM
----------
Stonecombe is a fictional county's Department of Public Works. Its resident
service portal runs ServiceDeskDraft, an LLM assistant that processes
incoming resident requests (potholes, water-main issues, park maintenance,
missed sanitation pickups, and so on) across three distinct jobs in the
same pipeline:

  1. classification_routing -- does ServiceDeskDraft route the request to
     the correct department (Water, Roads, Parks, Sanitation)? Scored
     correct/incorrect per item -- a BINARY paired outcome.
  2. extraction_fields -- a human rater's 0-5 rubric score for how
     completely and correctly ServiceDeskDraft pulled structured fields
     (address, issue type, urgency) out of the resident's raw request
     text -- a CONTINUOUS paired score.
  3. generation_reply -- does the drafted reply to the resident clear a
     quality rubric bar (score >= 4 of 5)? Scored pass/fail per item --
     another BINARY paired outcome.

The department is deciding between Prompt A (the current default) and
Prompt B (a candidate revision tuned for stricter structured extraction).
A two-week pilot ran the SAME set of resident requests through both
prompts for each task (a paired design, not two independent samples), and
TASKS below holds those already-collected pilot results.

WHY THIS DATA IS SIMULATED, DISCLOSED HONESTLY
------------------------------------------------
This project's subject -- whether a measured gap between two candidates is
real -- is exactly as teachable on realistic, disclosed, fixed-seed
simulated paired data as on a live model capture, the same judgment call
Chapters 7 and 8 each made and disclosed for their own lesson data. Ollama
was checked fresh for this project's own build session; the numbers below
are simulated, not a live capture, and are never presented as anything
else. Every random draw uses a fixed, disclosed seed (101, 202, 303 for
the three tasks' pilot data; 2026 for every permutation test) so this
project is fully reproducible.

YOUR TASK
---------
Fill in every TODO below. This project deliberately does NOT hand you a
pre-built paired_t_test, permutation_test_paired, or mcnemar_test the way
the L2 project handed you a pre-built golden set -- Chapters 7 and 8
already taught you the exact formulas; writing them again here, unaided,
IS the point of an L3 Independent project. What IS given (because it was
taught in earlier chapters and isn't this chapter's new material):
mean_(), variance_and_se(), proportion_min_n(), mean_min_n(), the T-table,
and the chi-square critical values.

Fill in every TODO, then run:

    python3 starter.py

to see a score report (deterministic checks for TODOs 1-7, a structural
content check for TODO 8's ship-decision memo).
"""

import math
import random

# ===========================================================================
# GIVEN (do not edit) -- helpers already taught in Chapters 7-8, and the
# fixed-seed simulated pilot data itself.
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
    see the module docstring above for why."""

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
    "classification_routing": None,   # TODO: "binary" or "continuous"
    "extraction_fields": None,        # TODO
    "generation_reply": None,         # TODO
}


# ===========================================================================
# TODO 2 -- Paired t-test: treat the per-item differences (B - A) as the
# data and test whether their mean is significantly different from zero.
# Return (mean_d, se_d, std_d, t_stat, df).
# ===========================================================================
def paired_t_test(diffs):
    """TODO: implement. mean_d and std_d/se_d come from variance_and_se()
    on the diffs list; t_stat = mean_d / se_d; df = n - 1."""
    return 0.0, 0.0, 0.0, 0.0, 0  # TODO: replace with a real computation


# ===========================================================================
# TODO 3 -- Paired (sign-flip) permutation test: the distribution-free
# cross-check for paired continuous data. Under the null, each item's own
# difference is equally likely to have been positive or negative -- so
# randomly flipping signs many times (using random.Random(seed)) builds the
# null distribution directly from the data. Return (observed_mean_diff,
# p_value).
# ===========================================================================
def permutation_test_paired(diffs, n_perms=10000, seed=2026):
    """TODO: implement. observed = mean_(diffs); for n_perms iterations,
    flip each diff's sign with 50/50 probability (rng.choice((1, -1))),
    take the mean of the flipped list, and count how often
    abs(flipped_mean) >= abs(observed) - 1e-12; p_value = count / n_perms."""
    return 0.0, 1.0  # TODO: replace with a real computation


# ===========================================================================
# TODO 4 -- McNemar's test: the paired analog for BINARY pass/fail outcomes
# on the same items, built from the discordant pairs (where A and B
# disagreed) only. Return (a_only, b_only, both_pass, both_fail, stat,
# is_significant_at_alpha_05).
# ===========================================================================
def mcnemar_test(a_pass, b_pass):
    """TODO: implement. a_only = count where A passed and B failed;
    b_only = count where A failed and B passed; discordant = a_only +
    b_only; stat = (a_only - b_only)**2 / discordant (0.0 if discordant is
    0); significant = stat > CHI2_CRIT_95_DF1."""
    return 0, 0, 0, 0, 0.0, False  # TODO: replace with a real computation


# ===========================================================================
# TODO 5 -- Effect size for the continuous task: Cohen's d for PAIRED data
# (d_z), the mean difference divided by the standard deviation of the
# differences -- doesn't grow just because n grew, unlike a p-value.
# ===========================================================================
def cohens_dz(diffs):
    """TODO: implement. mean_d and std_d come from variance_and_se(diffs);
    return mean_d / std_d (0.0 if std_d is 0)."""
    return 0.0  # TODO: replace with a real computation


# ---------------------------------------------------------------------------
# Compute each task's diffs / pass lists once, reused below. (Given -- this
# just reshapes TASKS; no statistics happen here.)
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
# against mean_min_n(std_of_diffs, delta) (std_of_diffs comes from your own
# paired_t_test result above).
# ===========================================================================
SAMPLE_SIZE_ADEQUATE = {
    "classification_routing": None,   # TODO: True/False
    "extraction_fields": None,        # TODO
    "generation_reply": None,         # TODO
}


# ===========================================================================
# TODO 7 -- Multiple-comparisons correction. This project runs 3 task-type
# comparisons against the same two candidates -- exactly the "testing many
# things against the same fixed data" trap Chapter 8 named. Apply a
# Bonferroni correction (alpha = 0.05 / 3 = BONFERRONI_ALPHA) and decide,
# PER TASK, whether the result survives correction: for the binary tasks,
# compare the McNemar statistic to CHI2_CRIT_BONF3_DF1; for the continuous
# task, compare the permutation p-value to BONFERRONI_ALPHA.
# ===========================================================================
MULTIPLE_COMPARISONS = {
    "classification_routing": None,   # TODO: True/False (survives correction?)
    "extraction_fields": None,        # TODO
    "generation_reply": None,         # TODO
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
SHIP_DECISION = ""  # TODO


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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

    print("Chapter 8 L3 Project -- Score Report")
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
    if total_possible and total_correct == total_possible:
        print("Perfect score -- now self-grade the QUALITY of your ship decision")
        print("against RUBRIC.md, not just whether it passed this structural check.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
