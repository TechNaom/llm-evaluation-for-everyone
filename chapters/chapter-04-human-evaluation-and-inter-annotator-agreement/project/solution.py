"""
Chapter 4 Project (L2 Assisted, partial scaffold): Golden Set + Human
Ratings for Yewbridge Regional Health Network's CarePlanDraft -- REFERENCE SOLUTION

See starter.py for the full scenario and task instructions. This file is
the fully filled-in reference and scores a perfect total when run.
"""

TAXONOMY = {
    "routine_followup": {"target_share": 0.50},
    "chronic_multi_condition": {"target_share": 0.25},
    "new_diagnosis": {"target_share": 0.15},
    "end_of_life_or_palliative": {"target_share": 0.10},
}

GOLDEN_SET_COMPOSITION = {
    "routine_followup": 12,
    "chronic_multi_condition": 5,
    "new_diagnosis": 1,
    "end_of_life_or_palliative": 0,
}
TOTAL_ITEMS = sum(GOLDEN_SET_COMPOSITION.values())  # 18

IDS = [f"YB-{100 + i}" for i in range(TOTAL_ITEMS)]
RATER_A = dict(zip(IDS, [5, 4, 5, 5, 4, 5, 3, 4, 5, 2, 4, 5, 3, 4, 5, 4, 3, 5]))
RATER_B = dict(zip(IDS, [5, 4, 5, 4, 4, 5, 3, 4, 4, 4, 4, 5, 2, 4, 5, 4, 4, 5]))
CATEGORIES = [1, 2, 3, 4, 5]

# TODO 1: composition audit, actual_share >= target_share * 0.5.
#   routine_followup: 12/18 = 0.667 >= 0.25            -> True
#   chronic_multi_condition: 5/18 = 0.278 >= 0.125      -> True
#   new_diagnosis: 1/18 = 0.056 >= 0.075                -> False (under floor)
#   end_of_life_or_palliative: 0/18 = 0.0 >= 0.05       -> False (missing entirely)
composition_audit = {
    "routine_followup": True,
    "chronic_multi_condition": True,
    "new_diagnosis": False,
    "end_of_life_or_palliative": False,
}


def cohens_kappa_multiclass(ratings_a: dict, ratings_b: dict, ids: list, categories: list) -> float:
    """General Cohen's kappa for any number of categories, via a full
    confusion matrix -- the same formula as the lesson's own
    cohens_kappa_multiclass."""
    n = len(ids)
    confusion = {a: {b: 0 for b in categories} for a in categories}
    for i in ids:
        confusion[ratings_a[i]][ratings_b[i]] += 1

    p_observed = sum(confusion[c][c] for c in categories) / n
    a_marginal = {c: sum(confusion[c].values()) / n for c in categories}
    b_marginal = {c: sum(confusion[r][c] for r in categories) / n for c in categories}
    p_expected = sum(a_marginal[c] * b_marginal[c] for c in categories)

    if p_expected == 1.0:
        return 1.0 if p_observed == 1.0 else 0.0
    return (p_observed - p_expected) / (1 - p_expected)


computed_kappa = cohens_kappa_multiclass(RATER_A, RATER_B, IDS, CATEGORIES)

# TODO 3: adjudication (|a - b| >= 2). Only YB-109 (Priya=2, Wes=4) meets
# the threshold; every other item is exact or a 1-point gap.
adjudication_needed = [i for i in IDS if abs(RATER_A[i] - RATER_B[i]) >= 2]

# TODO 4: readiness memo -- specific, honest, names every concrete gap.
readiness_memo = (
    "This golden set and its ground truth are NOT yet ready to hand to "
    "Chapter 6 as an LLM judge's calibration target. Two composition gaps "
    "remain from the Chapter 3 audit: new_diagnosis sits at 1/18 (5.6%), "
    "under its adequacy floor of 7.5% (half its 15% target share), and "
    "end_of_life_or_palliative has zero examples at all against a 10% "
    "target -- a required stratum with no real coverage. On the agreement "
    "side, Priya and Wes's computed kappa is 0.575, which lands in the "
    "'moderate' band (0.41-0.60), one full tier below 'substantial' -- real "
    "progress over no measurement at all, but not yet strong enough to "
    "treat unconditionally as ground truth. One item (YB-109, a 2-point "
    "gap) was correctly routed to adjudication rather than silently "
    "averaged, which is a genuine strength of this scaffold, but no "
    "re-calibration cadence has been scheduled yet (H5), so even a passing "
    "kappa today would carry no guarantee for future ratings. Before this "
    "moves to Chapter 6: source real end_of_life_or_palliative examples, "
    "grow new_diagnosis past its floor, adjudicate YB-109 with an "
    "independent third rater, and schedule a fixed kappa re-check cadence."
)


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def _expected_composition():
    result = {}
    for cat, info in TAXONOMY.items():
        actual_share = GOLDEN_SET_COMPOSITION[cat] / TOTAL_ITEMS
        result[cat] = actual_share >= info["target_share"] * 0.5
    return result


def _expected_kappa():
    n = len(IDS)
    confusion = {a: {b: 0 for b in CATEGORIES} for a in CATEGORIES}
    for i in IDS:
        confusion[RATER_A[i]][RATER_B[i]] += 1
    p_observed = sum(confusion[c][c] for c in CATEGORIES) / n
    a_marginal = {c: sum(confusion[c].values()) / n for c in CATEGORIES}
    b_marginal = {c: sum(confusion[r][c] for r in CATEGORIES) / n for c in CATEGORIES}
    p_expected = sum(a_marginal[c] * b_marginal[c] for c in CATEGORIES)
    if p_expected == 1.0:
        return 1.0 if p_observed == 1.0 else 0.0
    return (p_observed - p_expected) / (1 - p_expected)


def _expected_adjudication():
    return sorted(i for i in IDS if abs(RATER_A[i] - RATER_B[i]) >= 2)


def score_composition():
    expected = _expected_composition()
    correct = sum(1 for k, v in expected.items() if composition_audit.get(k) is v)
    return correct, len(expected)


def score_kappa():
    expected = _expected_kappa()
    correct = 1 if abs(computed_kappa - expected) < 0.001 else 0
    return correct, 1


def score_adjudication():
    expected = _expected_adjudication()
    given = sorted(adjudication_needed)
    correct = 1 if given == expected else 0
    return correct, 1


def score_readiness_memo():
    text = readiness_memo.lower()
    if len(readiness_memo.strip()) < 120:
        return 0, 4
    points = 0
    if "end_of_life" in text or "end-of-life" in text or "palliative" in text:
        points += 1
    if "new_diagnosis" in text or "new diagnosis" in text:
        points += 1
    kappa_str = f"{_expected_kappa():.2f}"[:3]
    if kappa_str in text or "moderate" in text:
        points += 1
    if any(p in text for p in ["not ready", "not yet", "gap", "blocking", "before"]):
        points += 1
    return points, 4


def main():
    checks = [
        ("TODO 1 -- Composition audit", score_composition),
        ("TODO 2 -- Kappa computation", score_kappa),
        ("TODO 3 -- Adjudication list", score_adjudication),
        ("TODO 4 -- Readiness memo", score_readiness_memo),
    ]

    print("Chapter 4 Project -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    total_correct = 0
    total_possible = 0
    for label, fn in checks:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    print(f"Computed kappa: {computed_kappa:.3f}")
    print(f"Adjudication needed: {adjudication_needed}")


if __name__ == "__main__":
    main()
