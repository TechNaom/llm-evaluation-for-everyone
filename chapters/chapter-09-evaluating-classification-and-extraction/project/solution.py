"""
Chapter 9 Project (Module 5 Applied Lab): Ravensmoor Regional Water
Authority's MeterDisputeSort -- Build a Classification-and-Extraction
Evaluation With Threshold Selection

This is Module 5's own applied lab (per docs/curriculum/CURRICULUM_MAP.md:
"build a classification eval with threshold selection"), not one of the
course's numbered L1-L4 ladder projects -- those compose across multiple
chapters/modules and land at their own designated points (L1 after Ch. 2,
L2 after Ch. 4/6, L3 after Ch. 8, L4 the Ch. 13 capstone). This project
applies Chapter 9's own toolkit end-to-end to one fresh scenario.

The scenario: Ravensmoor Regional Water Authority is a fictional regional
water utility. MeterDisputeSort classifies incoming meter-reading dispute
tickets into one of five categories (leak_dispute, billing_error,
reading_error, service_request, other), extracts the referenced meter ID
from the ticket text, and uses a confidence score to auto-flag
"urgent-leak" tickets for same-day dispatch (a delayed real leak costs
real water damage; a false alarm costs a wasted truck roll).

You are handed real, fixed pilot data (40 classification items, 10
extraction items, 20+20 confidence-scored urgent-leak items) and asked to
implement Chapter 9's own toolkit yourself -- none of it is pre-built.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers, and
self-grade against RUBRIC.md.
"""

# ---------------------------------------------------------------------------
# Fixed pilot data -- do not modify.
# ---------------------------------------------------------------------------
CLASSES = ["leak_dispute", "billing_error", "reading_error", "service_request", "other"]
TRUE_LABELS = (
    ["leak_dispute"] * 6 + ["billing_error"] * 14 + ["reading_error"] * 10 +
    ["service_request"] * 7 + ["other"] * 3
)
PRED_LABELS = (
    ["leak_dispute"] * 4 + ["reading_error"] * 2 +          # 6 leak_dispute (2 missed)
    ["billing_error"] * 13 + ["other"] * 1 +                 # 14 billing_error
    ["reading_error"] * 9 + ["billing_error"] * 1 +          # 10 reading_error
    ["service_request"] * 7 +                                # 7 service_request
    ["other"] * 3                                            # 3 other
)

EXTRACTION_ITEMS = [
    {"true": "MTR-30281", "pred": "MTR-30281"},
    {"true": "MTR-77450", "pred": "MTR-77450."},
    {"true": "MTR-19023", "pred": "meter MTR-19023"},
    {"true": "MTR-58812", "pred": ""},
    {"true": "MTR-64207", "pred": "MTR-64209"},
    {"true": "MTR-91345", "pred": "MTR-91345"},
    {"true": "MTR-22910", "pred": "MTR 22910"},
    {"true": "MTR-40671", "pred": "MTR-40671, unit B"},
    {"true": "MTR-88034", "pred": "MTR-88034"},
    {"true": "MTR-15590", "pred": "the meter is MTR-15590"},
]

# (true_label, confidence) pairs for the urgent-leak flag.
CONF_ITEMS = [
    (1, 0.93), (1, 0.86), (1, 0.79), (1, 0.71), (0, 0.74),
    (0, 0.68), (0, 0.61), (1, 0.58), (0, 0.55), (1, 0.49),
    (0, 0.45), (0, 0.38), (1, 0.33), (0, 0.29), (0, 0.24),
    (0, 0.19), (0, 0.14), (0, 0.09), (0, 0.05), (0, 0.02),
]
CALIBRATION_ITEMS = CONF_ITEMS + [
    (1, 0.90), (0, 0.83), (1, 0.77), (0, 0.72), (1, 0.64),
    (0, 0.59), (1, 0.53), (0, 0.51), (0, 0.44), (1, 0.40),
    (0, 0.36), (0, 0.31), (1, 0.27), (0, 0.22), (0, 0.17),
    (0, 0.15), (0, 0.11), (0, 0.08), (0, 0.06), (0, 0.03),
]

# Business constraint and launch-gate floors/ceilings.
MIN_PRECISION_URGENT_LEAK = 0.75
MACRO_F1_FLOOR = 0.90
TOKEN_F1_FLOOR = 0.80
ECE_CEILING = 0.10

# ---------------------------------------------------------------------------
# TODO 1 -- build_confusion_matrix() and per_class_prf(), exactly as built
# in the lesson, applied to Ravensmoor's own 40-item pilot batch.
# ---------------------------------------------------------------------------


def build_confusion_matrix(true_labels: list, pred_labels: list, classes: list) -> dict:
    matrix = {t: {p: 0 for p in classes} for t in classes}
    for t, p in zip(true_labels, pred_labels):
        matrix[t][p] += 1
    return matrix


def per_class_prf(matrix: dict, classes: list) -> dict:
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


# ---------------------------------------------------------------------------
# TODO 2 -- macro_f1() and micro_f1().
# ---------------------------------------------------------------------------


def macro_f1(prf: dict) -> float:
    return sum(prf[c]["f1"] for c in prf) / len(prf)


def micro_f1(matrix: dict, classes: list) -> float:
    tp_total = sum(matrix[c][c] for c in classes)
    fp_total = sum(matrix[t][p] for t in classes for p in classes if t != p)
    total = tp_total + fp_total
    return tp_total / total if total > 0 else 0.0


# ---------------------------------------------------------------------------
# TODO 3 -- token_level_prf() for the meter-ID extraction sample.
# ---------------------------------------------------------------------------


def normalize(text: str) -> str:
    return text.strip().lower().rstrip(".,;:")


def tokenize(text: str) -> list:
    return [t for t in normalize(text).replace(",", " ").replace("-", " ").split() if t]


def token_level_prf(true_text: str, pred_text: str) -> tuple:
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


# ---------------------------------------------------------------------------
# TODO 4 -- precision_recall_at_threshold() and select_threshold(), used to
# pick the urgent-leak auto-flag threshold against MIN_PRECISION_URGENT_LEAK.
# ---------------------------------------------------------------------------


def precision_recall_at_threshold(items: list, threshold: float) -> tuple:
    tp = sum(1 for y, s in items if y == 1 and s >= threshold)
    fp = sum(1 for y, s in items if y == 0 and s >= threshold)
    fn = sum(1 for y, s in items if y == 1 and s < threshold)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 1.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    return precision, recall, tp, fp, fn


def select_threshold(items: list, thresholds: list, min_precision: float):
    candidates = [(t,) + precision_recall_at_threshold(items, t)[:2] for t in sorted(thresholds)]
    qualifying = [c for c in candidates if c[1] >= min_precision]
    if not qualifying:
        return None, candidates
    return min(qualifying, key=lambda c: c[0]), candidates


# ---------------------------------------------------------------------------
# TODO 5 -- reliability_diagram() and expected_calibration_error(), used to
# check whether the confidence score behind TODO 4's threshold is
# trustworthy.
# ---------------------------------------------------------------------------


def reliability_diagram(items: list, n_bins: int = 5) -> list:
    bins = [[] for _ in range(n_bins)]
    bin_width = 1.0 / n_bins
    for y, s in items:
        bins[min(int(s / bin_width), n_bins - 1)].append((y, s))
    rows = []
    for i, bucket in enumerate(bins):
        lo, hi = i * bin_width, (i + 1) * bin_width
        if not bucket:
            rows.append((lo, hi, 0, None, None))
            continue
        mean_conf = sum(s for _, s in bucket) / len(bucket)
        frac_pos = sum(y for y, _ in bucket) / len(bucket)
        rows.append((lo, hi, len(bucket), mean_conf, frac_pos))
    return rows


def expected_calibration_error(rows: list, n_total: int) -> float:
    return sum((count / n_total) * abs(mc - fp)
               for _, _, count, mc, fp in rows if count > 0)


# ---------------------------------------------------------------------------
# TODO 6 -- task_type_eval_gate(): bundle macro F1, mean extraction token
# F1, and calibration ECE into one SHIP/HOLD verdict against the floors/
# ceiling defined above.
# ---------------------------------------------------------------------------


def task_type_eval_gate(macro_f1_value: float, token_f1_value: float, ece_value: float,
                         macro_floor: float, token_floor: float, ece_ceiling: float) -> tuple:
    checks = {
        "macro_f1_at_or_above_floor": macro_f1_value >= macro_floor,
        "extraction_token_f1_at_or_above_floor": token_f1_value >= token_floor,
        "calibration_ece_at_or_below_ceiling": ece_value <= ece_ceiling,
    }
    verdict = "SHIP" if all(checks.values()) else "HOLD"
    return verdict, checks


# ---------------------------------------------------------------------------
# TODO 7 (open-ended) -- write Ravensmoor's launch decision memo. It must
# cite: the macro F1 number and whether it clears MACRO_F1_FLOOR, the mean
# extraction token F1 and whether it clears TOKEN_F1_FLOOR, the selected
# urgent-leak threshold and its resulting precision/recall, the calibration
# ECE and whether it clears ECE_CEILING, and an explicit SHIP or HOLD
# recommendation with a stated reason tied to the highest-stakes failure
# (leak_dispute's recall specifically, given the cost of a delayed real
# leak). Minimum 400 characters.
# ---------------------------------------------------------------------------
launch_decision_memo = (
    "Ravensmoor MeterDisputeSort launch decision: HOLD, not SHIP.\n\n"
    "Classification: macro F1 is 0.889, below the 0.90 launch floor. The gap "
    "is driven almost entirely by leak_dispute, whose recall is only 0.667 "
    "(2 of 6 real leak-dispute tickets were misrouted to reading_error) -- "
    "this is the highest-stakes failure in the whole system, since a delayed "
    "real leak costs real water damage, while billing_error, reading_error, "
    "service_request, and other all score 0.86-1.00 F1 individually.\n\n"
    "Extraction: mean token-level F1 on meter-ID extraction is 0.754, below "
    "the 0.80 floor (exact-match alone was only 0.300, showing most of the "
    "gap is formatting noise rather than genuinely wrong IDs, but the floor "
    "is still not cleared).\n\n"
    "Threshold selection: the urgent-leak auto-flag threshold of 0.70 was "
    "selected as the loosest threshold clearing the 0.75 minimum-precision "
    "constraint, yielding precision=0.800 and recall=0.571 -- meaning "
    "roughly 43% of real urgent leaks would still not be auto-flagged even "
    "at the chosen threshold.\n\n"
    "Calibration: Expected Calibration Error is 0.105, above the 0.10 "
    "ceiling -- the confidence score behind the 0.70 threshold is not yet "
    "reliably calibrated, so even the 0.800 precision figure above should "
    "be treated as provisional until recalibration is checked again on a "
    "larger sample.\n\n"
    "Recommendation: HOLD launch. Do not remove the human review step for "
    "leak_dispute routing specifically until its recall improves -- a "
    "targeted fix (more leak_dispute training examples, or a lower "
    "leak_dispute-specific confidence bar given the asymmetric cost of a "
    "missed real leak) should be prioritized over broad extraction-quality "
    "or calibration work, since it is the one failure mode with a direct "
    "safety and cost consequence."
)


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def _expected_matrix():
    matrix = {t: {p: 0 for p in CLASSES} for t in CLASSES}
    for t, p in zip(TRUE_LABELS, PRED_LABELS):
        matrix[t][p] += 1
    return matrix


def _expected_prf(matrix):
    results = {}
    for c in CLASSES:
        tp = matrix[c][c]
        fp = sum(matrix[t][c] for t in CLASSES if t != c)
        fn = sum(matrix[c][p] for p in CLASSES if p != c)
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
        results[c] = {"precision": precision, "recall": recall, "f1": f1, "tp": tp, "fp": fp, "fn": fn, "support": tp + fn}
    return results


def _expected_macro(prf):
    return sum(prf[c]["f1"] for c in prf) / len(prf)


def _expected_micro(matrix):
    tp_total = sum(matrix[c][c] for c in CLASSES)
    fp_total = sum(matrix[t][p] for t in CLASSES for p in CLASSES if t != p)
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


def _expected_pr_at_threshold(items, threshold):
    tp = sum(1 for y, s in items if y == 1 and s >= threshold)
    fp = sum(1 for y, s in items if y == 0 and s >= threshold)
    fn = sum(1 for y, s in items if y == 1 and s < threshold)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 1.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    return precision, recall, tp, fp, fn


def _expected_select_threshold(items, thresholds, min_precision):
    candidates = [(t,) + _expected_pr_at_threshold(items, t)[:2] for t in sorted(thresholds)]
    qualifying = [c for c in candidates if c[1] >= min_precision]
    if not qualifying:
        return None, candidates
    return min(qualifying, key=lambda c: c[0]), candidates


def _expected_reliability(items, n_bins=5):
    bins = [[] for _ in range(n_bins)]
    bw = 1.0 / n_bins
    for y, s in items:
        bins[min(int(s / bw), n_bins - 1)].append((y, s))
    rows = []
    for i, b in enumerate(bins):
        lo, hi = i * bw, (i + 1) * bw
        if not b:
            rows.append((lo, hi, 0, None, None))
            continue
        mc = sum(s for _, s in b) / len(b)
        fp = sum(y for y, _ in b) / len(b)
        rows.append((lo, hi, len(b), mc, fp))
    return rows


def _expected_ece(rows, n_total):
    return sum((c / n_total) * abs(mc - fp) for _, _, c, mc, fp in rows if c > 0)


def score_todo_1():
    exp_matrix = _expected_matrix()
    exp_prf = _expected_prf(exp_matrix)
    got_matrix = build_confusion_matrix(TRUE_LABELS, PRED_LABELS, CLASSES)
    got_prf = per_class_prf(got_matrix, CLASSES)
    correct = 0
    if got_matrix == exp_matrix:
        correct += 1
    if all(abs(got_prf.get(c, {}).get(k, -999) - exp_prf[c][k]) < 0.001
           for c in CLASSES for k in ("precision", "recall", "f1")):
        correct += 1
    return correct, 2


def score_todo_2():
    exp_matrix = _expected_matrix()
    exp_prf = _expected_prf(exp_matrix)
    got_matrix = build_confusion_matrix(TRUE_LABELS, PRED_LABELS, CLASSES)
    got_prf = per_class_prf(got_matrix, CLASSES)
    correct = 0
    if abs(macro_f1(got_prf) - _expected_macro(exp_prf)) < 0.001:
        correct += 1
    if abs(micro_f1(got_matrix, CLASSES) - _expected_micro(exp_matrix)) < 0.001:
        correct += 1
    return correct, 2


def score_todo_3():
    correct = 0
    for it in EXTRACTION_ITEMS:
        got = token_level_prf(it["true"], it["pred"])
        exp = _expected_token_prf(it["true"], it["pred"])
        if all(abs(g - e) < 0.001 for g, e in zip(got, exp)):
            correct += 1
    return correct, len(EXTRACTION_ITEMS)


def score_todo_4():
    fine = [round(0.05 * i, 2) for i in range(1, 20)]
    exp_best, exp_candidates = _expected_select_threshold(CONF_ITEMS, fine, MIN_PRECISION_URGENT_LEAK)
    correct = 0
    p, r, tp, fp, fn = precision_recall_at_threshold(CONF_ITEMS, 0.7)
    exp_p, exp_r, exp_tp, exp_fp, exp_fn = _expected_pr_at_threshold(CONF_ITEMS, 0.7)
    if abs(p - exp_p) < 0.001 and abs(r - exp_r) < 0.001:
        correct += 1
    got_best, _ = select_threshold(CONF_ITEMS, fine, MIN_PRECISION_URGENT_LEAK)
    if got_best and exp_best and abs(got_best[0] - exp_best[0]) < 0.001 and abs(got_best[1] - exp_best[1]) < 0.001:
        correct += 1
    return correct, 2


def score_todo_5():
    exp_rows = _expected_reliability(CALIBRATION_ITEMS)
    exp_ece = _expected_ece(exp_rows, len(CALIBRATION_ITEMS))
    correct = 0
    got_rows = reliability_diagram(CALIBRATION_ITEMS)
    if len(got_rows) == len(exp_rows):
        correct += 1
    got_ece = expected_calibration_error(got_rows if got_rows else exp_rows, len(CALIBRATION_ITEMS))
    if abs(got_ece - exp_ece) < 0.01:
        correct += 1
    return correct, 2


def score_todo_6():
    exp_matrix = _expected_matrix()
    exp_prf = _expected_prf(exp_matrix)
    exp_macro = _expected_macro(exp_prf)
    exp_token_scores = [_expected_token_prf(it["true"], it["pred"])[2] for it in EXTRACTION_ITEMS]
    exp_mean_token = sum(exp_token_scores) / len(exp_token_scores)
    exp_rows = _expected_reliability(CALIBRATION_ITEMS)
    exp_ece = _expected_ece(exp_rows, len(CALIBRATION_ITEMS))
    verdict, checks = task_type_eval_gate(exp_macro, exp_mean_token, exp_ece, MACRO_F1_FLOOR, TOKEN_F1_FLOOR, ECE_CEILING)
    correct = 0
    if verdict == "HOLD":
        correct += 1
    if checks and len(checks) == 3:
        correct += 1
    return correct, 2


def score_todo_7():
    text = launch_decision_memo.lower()
    required_terms = ["macro", "token", "threshold", "0.7", "calibrat", "leak_dispute", "ship", "hold"]
    hits = sum(1 for t in required_terms if t in text)
    length_ok = len(launch_decision_memo) >= 400
    score = min(hits, 6) + (1 if length_ok else 0)
    return score, 7


def main():
    checks = [
        ("TODO 1 -- confusion matrix + per-class P/R/F1", score_todo_1),
        ("TODO 2 -- macro vs. micro F1", score_todo_2),
        ("TODO 3 -- token-level extraction F1", score_todo_3),
        ("TODO 4 -- threshold selection", score_todo_4),
        ("TODO 5 -- calibration (reliability diagram + ECE)", score_todo_5),
        ("TODO 6 -- combined task-type eval gate", score_todo_6),
        ("TODO 7 -- launch decision memo (structural check)", score_todo_7),
    ]
    total_correct, total_possible = 0, 0
    print("Chapter 9 Project -- Ravensmoor Regional Water Authority / MeterDisputeSort")
    print("=" * 70)
    for label, fn in checks:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 70)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_correct == total_possible:
        print("Perfect score. See RUBRIC.md to self-grade judgment quality on TODO 7.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
