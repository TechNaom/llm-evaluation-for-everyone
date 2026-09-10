"""
Chapter 9 Exercises: Evaluating Classification and Extraction

Scenario for these exercises (deliberately different from the lesson's
Vosswick Home Insurance/ClaimRoute hook, so you apply the classification
and extraction evaluation toolkit fresh, not just recall the lesson's
answers):

    Nettlebridge Credit Union is a fictional regional credit union.
    DisputeSort is an LLM tool that classifies incoming card-dispute
    tickets into one of five categories (fraud, billing_error,
    merchant_dispute, duplicate_charge, other) and extracts the
    transaction ID referenced in the ticket text.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

import math

CONCEPT_TAXONOMY = {
    "macro_averaging": "Averaging per-class metrics with equal weight per class, regardless of class size -- exposes a collapsed rare class that micro/weighted averaging can hide.",
    "micro_averaging": "Pooling TP/FP/FN across all classes first, then computing one precision/recall/F1 -- equals overall accuracy for single-label multiclass.",
    "token_level_partial_match": "Scoring extraction as bag-of-tokens overlap after normalization, crediting formatting-only near-misses rather than requiring byte-identical strings.",
    "threshold_selection": "Choosing a decision threshold on a confidence score to satisfy a stated business constraint (a precision floor or recall floor), not a default cutoff.",
    "calibration": "Checking whether a model's stated confidence (e.g. 70%) matches its actual empirical accuracy, via a reliability diagram or Expected Calibration Error.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five DisputeSort situations to the single concept
# (from CONCEPT_TAXONOMY's keys) that best explains each one.
# ---------------------------------------------------------------------------
EXERCISE_1_SITUATIONS = {
    "rare_class_hidden": (
        "DisputeSort's overall accuracy is 92%, but its rarest class "
        "(duplicate_charge, 3% of tickets) has a recall of 0.000 -- an "
        "averaging scheme that treats every class equally is needed to "
        "expose this."
    ),
    "equals_accuracy": (
        "A team reports an F1 score for their single-label 5-class "
        "classifier and it comes out numerically identical to their "
        "reported overall accuracy."
    ),
    "formatting_penalized": (
        "The extraction step correctly identifies transaction ID "
        "'TXN-88214' but outputs 'txn-88214.' with a trailing period, and "
        "a byte-exact scorer marks it completely wrong."
    ),
    "confidence_not_trustworthy": (
        "A team wants to auto-approve disputes DisputeSort scores above "
        "80% confidence, but hasn't checked whether items scored around "
        "80% are actually correct 80% of the time."
    ),
    "constraint_driven_cutoff": (
        "A team needs to pick the confidence cutoff for auto-flagging "
        "fraud disputes such that at least 85% of flagged items are "
        "confirmed fraud, while catching as many real fraud cases as "
        "possible."
    ),
}

# TODO 1: fill in the concept key (e.g. "macro_averaging") for each
# situation above that fits one of the five CONCEPT_TAXONOMY keys.
exercise_1_answers = {
    "rare_class_hidden": "macro_averaging",
    "equals_accuracy": "micro_averaging",
    "formatting_penalized": "token_level_partial_match",
    "confidence_not_trustworthy": "calibration",
    "constraint_driven_cutoff": "threshold_selection",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Tool-to-concept matching. For each tool description below,
# name the concept category (from CONCEPT_TAXONOMY's keys) it belongs to.
# ---------------------------------------------------------------------------
EXERCISE_2_TOOLS = {
    "unweighted_per_class_mean": "Compute each class's F1 independently, then take the plain unweighted mean across classes.",
    "pooled_tp_fp_fn": "Sum true positives, false positives, and false negatives across ALL classes first, then compute one precision/recall/F1.",
    "bag_of_tokens_overlap": "Normalize two strings, split into tokens, and score their overlap as precision/recall/F1 rather than requiring an identical string.",
    "reliability_diagram": "Bin predictions by confidence score, then compare each bin's mean confidence to its actual fraction-positive.",
    "precision_floor_scan": "Scan candidate thresholds from loosest to strictest and select the first one whose precision clears a stated minimum.",
}

# TODO 2: fill in the concept category key each tool above most directly
# belongs to.
exercise_2_answers = {
    "unweighted_per_class_mean": "macro_averaging",
    "pooled_tp_fp_fn": "micro_averaging",
    "bag_of_tokens_overlap": "token_level_partial_match",
    "reliability_diagram": "calibration",
    "precision_floor_scan": "threshold_selection",
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: confusion matrix + per-class P/R/F1) --
# implement build_confusion_matrix() and per_class_prf() for Nettlebridge's
# own 30-item DisputeSort pilot batch.
# ---------------------------------------------------------------------------
CLASSES = ["fraud", "billing_error", "merchant_dispute", "duplicate_charge", "other"]
TRUE_LABELS = (
    ["fraud"] * 8 + ["billing_error"] * 9 + ["merchant_dispute"] * 7 +
    ["duplicate_charge"] * 3 + ["other"] * 3
)
PRED_LABELS = (
    ["fraud"] * 7 + ["billing_error"] * 1 +                       # 8 fraud
    ["billing_error"] * 8 + ["merchant_dispute"] * 1 +             # 9 billing_error
    ["merchant_dispute"] * 6 + ["fraud"] * 1 +                     # 7 merchant_dispute
    ["billing_error"] * 3 +                                        # 3 duplicate_charge (ALL missed)
    ["other"] * 3                                                  # 3 other
)


def build_confusion_matrix(true_labels: list, pred_labels: list, classes: list) -> dict:
    """Build the confusion matrix as matrix[true_class][pred_class] = count."""
    matrix = {t: {p: 0 for p in classes} for t in classes}
    for t, p in zip(true_labels, pred_labels):
        matrix[t][p] += 1
    return matrix


def per_class_prf(matrix: dict, classes: list) -> dict:
    """For each class, compute precision, recall, f1, and support (tp, fp,
    fn as in the lesson) from the confusion matrix."""
    results = {}
    for c in classes:
        tp = matrix[c][c]
        fp = sum(matrix[t][c] for t in classes if t != c)
        fn = sum(matrix[c][p] for p in classes if p != c)
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
        results[c] = {"precision": precision, "recall": recall, "f1": f1,
                      "tp": tp, "fp": fp, "fn": fn, "support": tp + fn}
    return results


exercise_3_matrix = build_confusion_matrix(TRUE_LABELS, PRED_LABELS, CLASSES)
exercise_3_prf = per_class_prf(exercise_3_matrix, CLASSES)

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: macro vs. micro F1) -- implement macro_f1()
# and micro_f1() for the same confusion matrix.
# ---------------------------------------------------------------------------


def macro_f1(prf: dict) -> float:
    """Unweighted mean of per-class F1 scores."""
    return sum(prf[c]["f1"] for c in prf) / len(prf)


def micro_f1(matrix: dict, classes: list) -> float:
    """Pool TP and FP/FN across all classes, then compute one F1 (equals
    accuracy for single-label multiclass)."""
    tp_total = sum(matrix[c][c] for c in classes)
    fp_total = sum(matrix[t][p] for t in classes for p in classes if t != p)
    total = tp_total + fp_total
    return tp_total / total if total > 0 else 0.0


exercise_4_macro = macro_f1(exercise_3_prf)
exercise_4_micro = micro_f1(exercise_3_matrix, CLASSES)

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: token-level F1) -- implement token_level_prf()
# for Nettlebridge's own transaction-ID extraction sample.
# ---------------------------------------------------------------------------
EXTRACTION_ITEMS = [
    {"true": "TXN-88214", "pred": "TXN-88214"},
    {"true": "TXN-30071", "pred": "txn-30071."},
    {"true": "TXN-55902", "pred": "transaction TXN-55902"},
    {"true": "TXN-19943", "pred": ""},
    {"true": "TXN-67281", "pred": "TXN-67280"},
]


def normalize(text: str) -> str:
    return text.strip().lower().rstrip(".,;:")


def tokenize(text: str) -> list:
    return [t for t in normalize(text).replace(",", " ").replace("-", " ").split() if t]


def token_level_prf(true_text: str, pred_text: str) -> tuple:
    """Compute token-level precision, recall, F1 as bag-of-tokens overlap
    (see the lesson's own token_level_prf for the exact shape)."""
    true_tokens, pred_tokens = tokenize(true_text), tokenize(pred_text)
    if not true_tokens and not pred_tokens:
        return 1.0, 1.0, 1.0
    if not pred_tokens or not true_tokens:
        return 0.0, 0.0, 0.0
    num_same = sum(min(pred_tokens.count(t), true_tokens.count(t)) for t in set(pred_tokens))
    if num_same == 0:
        return 0.0, 0.0, 0.0
    precision = num_same / len(pred_tokens)
    recall = num_same / len(true_tokens)
    f1 = 2 * precision * recall / (precision + recall)
    return precision, recall, f1


exercise_5_scores = [token_level_prf(it["true"], it["pred"]) for it in EXTRACTION_ITEMS]

# ---------------------------------------------------------------------------
# Exercise 6 -- Concept-to-gap full mapping. Fill in the CONCEPT_TAXONOMY
# key that is the SINGLE best-fit concept for each of the three fresh gaps.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "accuracy_only_dashboard": "Nettlebridge's dashboard shows only overall accuracy for DisputeSort, with no per-class or macro-averaged breakdown.",
    "byte_exact_extraction_gate": "The launch gate for transaction-ID extraction requires a byte-exact string match with no normalization or partial-credit scoring.",
    "unverified_confidence_cutoff": "A team picked an 80% confidence cutoff for auto-approval without ever checking whether items near 80% confidence are actually right 80% of the time.",
}

# TODO 6: fill in the concept category key for each gap above.
exercise_6_answers = {
    "accuracy_only_dashboard": "macro_averaging",
    "byte_exact_extraction_gate": "token_level_partial_match",
    "unverified_confidence_cutoff": "calibration",
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete action) -- Name ONE concrete action
# Nettlebridge's team should take before trusting an 80%-confidence
# auto-approval cutoff for fraud disputes. Must name both a concrete
# ACTION (a specific check to run) and a concrete METRIC/TOOL used to run it.
# ---------------------------------------------------------------------------
exercise_7_action = (
    "Build a reliability diagram binning tickets by confidence around 80%"
    "and compute Expected Calibration Error to check whether the empirical"
    "accuracy (fraction actually correct) in that confidence bucket really"
    "matches 80%, before trusting the cutoff for auto-approval."
)

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting a
# reported "DisputeSort is ready" claim, confirm every concept was at
# least considered. Fill in exercise_8_considered with all 5
# CONCEPT_TAXONOMY keys you considered while working through Exercises 1-7.
# ---------------------------------------------------------------------------
exercise_8_considered = {
    "macro_averaging", "micro_averaging", "token_level_partial_match",
    "threshold_selection", "calibration",
}


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def _expected_matrix(true_labels, pred_labels, classes):
    matrix = {t: {p: 0 for p in classes} for t in classes}
    for t, p in zip(true_labels, pred_labels):
        matrix[t][p] += 1
    return matrix


def _expected_prf(matrix, classes):
    results = {}
    for c in classes:
        tp = matrix[c][c]
        fp = sum(matrix[t][c] for t in classes if t != c)
        fn = sum(matrix[c][p] for p in classes if p != c)
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
        results[c] = {"precision": precision, "recall": recall, "f1": f1, "tp": tp, "fp": fp, "fn": fn}
    return results


def _expected_macro_f1(prf):
    return sum(prf[c]["f1"] for c in prf) / len(prf)


def _expected_micro_f1(matrix, classes):
    tp_total = sum(matrix[c][c] for c in classes)
    fp_total = sum(matrix[t][p] for t in classes for p in classes if t != p)
    total = tp_total + fp_total
    return tp_total / total if total > 0 else 0.0


def _expected_token_prf(true_text, pred_text):
    true_tokens, pred_tokens = tokenize(true_text), tokenize(pred_text)
    if not true_tokens and not pred_tokens:
        return 1.0, 1.0, 1.0
    if not pred_tokens or not true_tokens:
        return 0.0, 0.0, 0.0
    num_same = sum(min(pred_tokens.count(t), true_tokens.count(t)) for t in set(pred_tokens))
    if num_same == 0:
        return 0.0, 0.0, 0.0
    precision = num_same / len(pred_tokens)
    recall = num_same / len(true_tokens)
    f1 = 2 * precision * recall / (precision + recall)
    return precision, recall, f1


def score_exercise_1():
    key = {
        "rare_class_hidden": "macro_averaging",
        "equals_accuracy": "micro_averaging",
        "formatting_penalized": "token_level_partial_match",
        "confidence_not_trustworthy": "calibration",
        "constraint_driven_cutoff": "threshold_selection",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "unweighted_per_class_mean": "macro_averaging",
        "pooled_tp_fp_fn": "micro_averaging",
        "bag_of_tokens_overlap": "token_level_partial_match",
        "reliability_diagram": "calibration",
        "precision_floor_scan": "threshold_selection",
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) == v)
    return correct, len(key)


def score_exercise_3():
    exp_matrix = _expected_matrix(TRUE_LABELS, PRED_LABELS, CLASSES)
    exp_prf = _expected_prf(exp_matrix, CLASSES)
    correct = 0
    if exercise_3_matrix == exp_matrix:
        correct += 1
    matches = 0
    for c in CLASSES:
        got = exercise_3_prf.get(c, {})
        exp = exp_prf[c]
        if all(abs(got.get(k, -999) - exp[k]) < 0.001 for k in ("precision", "recall", "f1")):
            matches += 1
    if matches == len(CLASSES):
        correct += 1
    return correct, 2


def score_exercise_4():
    exp_matrix = _expected_matrix(TRUE_LABELS, PRED_LABELS, CLASSES)
    exp_prf = _expected_prf(exp_matrix, CLASSES)
    exp_macro = _expected_macro_f1(exp_prf)
    exp_micro = _expected_micro_f1(exp_matrix, CLASSES)
    correct = 0
    if abs(exercise_4_macro - exp_macro) < 0.001:
        correct += 1
    if abs(exercise_4_micro - exp_micro) < 0.001:
        correct += 1
    return correct, 2


def score_exercise_5():
    correct = 0
    for it, got in zip(EXTRACTION_ITEMS, exercise_5_scores):
        exp = _expected_token_prf(it["true"], it["pred"])
        if all(abs(g - e) < 0.001 for g, e in zip(got, exp)):
            correct += 1
    return correct, len(EXTRACTION_ITEMS)


def score_exercise_6():
    key = {
        "accuracy_only_dashboard": "macro_averaging",
        "byte_exact_extraction_gate": "token_level_partial_match",
        "unverified_confidence_cutoff": "calibration",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_action.lower()
    action_words = ["reliability diagram", "calibration", "bin", "bucket", "ece", "expected calibration"]
    metric_words = ["confidence", "accuracy", "fraction", "empirical", "gap"]
    has_action = any(w in text for w in action_words)
    has_metric = any(w in text for w in metric_words)
    return int(has_action) + int(has_metric), 2


def score_exercise_8():
    all_five = set(CONCEPT_TAXONOMY.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map situations to classification/extraction concepts", score_exercise_1),
        ("Exercise 2 -- tool-to-concept matching", score_exercise_2),
        ("Exercise 3 -- confusion matrix + per-class P/R/F1", score_exercise_3),
        ("Exercise 4 -- macro vs. micro F1 arithmetic", score_exercise_4),
        ("Exercise 5 -- token-level extraction F1 arithmetic", score_exercise_5),
        ("Exercise 6 -- concept-to-gap full mapping", score_exercise_6),
        ("Exercise 7 -- concrete calibration-check action", score_exercise_7),
        ("Exercise 8 -- full-taxonomy completeness check", score_exercise_8),
    ]
    total_correct = 0
    total_possible = 0
    print("Chapter 9 Exercises -- Score Report")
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
