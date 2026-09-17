"""
Chapter 12 Project (Module 6 Applied Lab): Ashenmoor Telehealth Network's
VisitNoteDraft -- SOLUTION

Build a versioned eval-suite / drift-monitoring platform -- per
`docs/curriculum/CURRICULUM_MAP.md`'s own Module 6 lab description for this
chapter. This is a single-chapter applied deliverable, distinct from the
course's numbered L1-L4 ladder projects (L1 after Ch. 2, L2 after Ch. 4/6,
L3 after Ch. 8, L4 the Ch. 13 capstone -- none of which land in Module 6).

## The scenario

Ashenmoor Telehealth Network is a fictional telehealth provider.
VisitNoteDraft drafts clinical visit-note summaries from clinician
dictation. You are handed real, fixed platform data -- a golden-set
dataset-version snapshot pair (before/after hashes), a 10-run eval history
(2026-07-01 through 2026-07-10, 25 items per run), and a product-registry
entry with no owner on file -- and asked to implement this chapter's own
toolkit yourself: dataset-version diffing, a self-implemented Population
Stability Index drift check, a regression gate (reusing a provided paired
permutation test, not re-deriving it), a combined evaluation-platform gate,
and an open-ended platform-hardening memo.

## How to run this

    python3 starter.py

Fill in every `# TODO`, then run this file to see your score. Compare
against `solution.py`, which scores a perfect total, and self-grade your
own memo's judgment quality against `RUBRIC.md`.

## Files

- `starter.py` -- the fixed platform data, a given helper
  (`paired_permutation_test`), TODOs, and scoring harness.
- `solution.py` -- one complete, valid reference solution.
- `RUBRIC.md` -- a 5-criterion rubric for self-grading the open-ended
  platform-hardening memo (TODO 5) beyond what the automated score checks.
- `index.html` -- the styled project page (same content, for browser
  reading).
"""

import math
import random
import statistics

# ---------------------------------------------------------------------------
# Fixed platform data -- given, not to be edited.
# ---------------------------------------------------------------------------

DATASET_HASHES_BEFORE = {"vn-01": "a1", "vn-02": "b2", "vn-03": "c3", "vn-04": "d4", "vn-05": "e5"}
DATASET_HASHES_AFTER = {"vn-01": "a1", "vn-02": "b9", "vn-03": "c3", "vn-04": "d9", "vn-05": "e5"}

PRODUCT_REGISTRY_ENTRY = {}  # VisitNoteDraft: no owner, no alert threshold, no re-baseline cadence on file

RUN_HISTORY = {
    "2026-07-01": [0.894, 0.903, 0.932, 0.865, 0.825, 0.833, 0.893, 0.885, 0.782, 0.84, 0.829, 0.801, 0.923, 0.845, 0.886, 0.863, 0.958, 0.911, 0.774, 0.849, 0.966, 0.853, 0.872, 0.808, 0.869],
    "2026-07-02": [0.857, 0.805, 0.834, 0.839, 0.845, 0.927, 0.954, 0.826, 0.818, 0.865, 0.93, 0.824, 0.977, 0.899, 0.825, 0.92, 0.974, 0.897, 0.925, 0.85, 0.864, 0.782, 0.943, 0.892, 0.834],
    "2026-07-03": [0.915, 0.87, 0.923, 0.892, 0.91, 0.841, 0.96, 0.87, 0.968, 0.923, 0.814, 0.939, 0.861, 0.885, 0.827, 0.835, 0.824, 0.96, 0.928, 0.83, 0.857, 0.927, 0.803, 0.829, 0.79],
    "2026-07-04": [0.792, 0.92, 0.808, 0.83, 0.868, 0.897, 0.895, 0.823, 0.889, 0.924, 0.836, 0.899, 0.951, 0.962, 0.912, 0.856, 0.818, 0.938, 0.77, 0.803, 0.837, 0.922, 0.865, 0.923, 0.876],
    "2026-07-05": [1.0, 0.946, 0.849, 0.891, 0.886, 0.893, 0.813, 0.833, 0.876, 0.834, 0.866, 0.96, 0.883, 0.828, 0.786, 0.945, 0.945, 0.781, 0.991, 0.869, 0.905, 0.884, 0.878, 0.937, 0.823],
    "2026-07-06": [0.893, 0.896, 0.813, 0.801, 0.949, 0.915, 0.846, 0.808, 0.872, 0.842, 0.805, 0.882, 0.845, 0.885, 0.898, 0.899, 0.881, 0.823, 0.962, 0.821, 0.934, 0.863, 0.798, 0.857, 0.888],
    "2026-07-07": [0.914, 0.91, 1.0, 0.85, 0.979, 0.692, 0.858, 0.777, 0.87, 0.741, 0.789, 0.893, 0.811, 0.834, 0.905, 0.864, 0.785, 0.888, 0.792, 0.732, 0.877, 0.847, 0.824, 0.787, 0.883],
    "2026-07-08": [0.731, 0.793, 0.838, 0.753, 0.748, 0.913, 0.796, 0.81, 0.878, 0.721, 0.727, 0.686, 0.86, 0.771, 0.78, 0.809, 0.804, 0.868, 0.772, 0.687, 0.904, 0.812, 0.801, 0.811, 0.772],
    "2026-07-09": [0.749, 0.809, 0.808, 0.749, 0.812, 0.764, 0.719, 0.847, 0.782, 0.822, 0.671, 0.738, 0.792, 0.657, 0.805, 0.785, 0.768, 0.682, 0.74, 0.643, 0.711, 0.868, 0.684, 0.929, 0.79],
    "2026-07-10": [0.725, 0.863, 0.879, 0.811, 0.797, 0.633, 0.761, 0.806, 0.767, 0.783, 0.837, 0.655, 0.674, 0.812, 0.688, 0.745, 0.806, 0.827, 0.693, 0.63, 0.77, 0.623, 0.639, 0.727, 0.73],
}

BASELINE_DATE = "2026-07-01"
LATEST_DATE = "2026-07-10"


def paired_permutation_test(baseline: list, candidate: list, n_perms: int = 2000, seed: int = 13):
    """GIVEN -- this chapter's own self-implemented significance test,
    reused here exactly as it appears in the lesson (Chapter 8's own
    machinery). Do not modify. Returns (observed_diff, p_value)."""
    assert len(baseline) == len(candidate)
    rng = random.Random(seed)
    diffs = [c - b for b, c in zip(baseline, candidate)]
    observed = statistics.fmean(diffs)
    count_extreme = 0
    for _ in range(n_perms):
        signs = [rng.choice([1, -1]) for _ in diffs]
        permuted = [d * s for d, s in zip(diffs, signs)]
        if abs(statistics.fmean(permuted)) >= abs(observed):
            count_extreme += 1
    return round(observed, 4), round(count_extreme / n_perms, 4)


# ---------------------------------------------------------------------------
# TODO 1 -- dataset-version diffing (10 points)
# ---------------------------------------------------------------------------

def dataset_version_audit(hashes_before: dict, hashes_after: dict) -> dict:
    """Content-hash diff, same discipline as the lesson's own dataset
    versioning section."""
    changed_ids = sorted(k for k, v in hashes_before.items() if k in hashes_after and hashes_after[k] != v)
    return {"changed": bool(changed_ids), "changed_ids": changed_ids}


dataset_audit_result = dataset_version_audit(DATASET_HASHES_BEFORE, DATASET_HASHES_AFTER)

# ---------------------------------------------------------------------------
# TODO 2 -- self-implemented Population Stability Index (10 points)
# ---------------------------------------------------------------------------

def population_stability_index(baseline_scores: list, current_scores: list, n_bins: int = 5) -> float:
    """Self-implemented Population Stability Index, matching the lesson's
    own formula and epsilon convention exactly."""
    eps = 1e-4

    def bin_props(scores):
        counts = [0] * n_bins
        for s in scores:
            idx = min(int(s * n_bins), n_bins - 1)
            counts[idx] += 1
        total = len(scores)
        return [c / total for c in counts]

    expected, actual = bin_props(baseline_scores), bin_props(current_scores)
    psi = 0.0
    for e, a in zip(expected, actual):
        e, a = e + eps, a + eps
        psi += (a - e) * math.log(a / e)
    return round(psi, 5)


def psi_verdict(psi: float) -> str:
    """GIVEN -- do not modify."""
    if psi < 0.1:
        return "stable"
    if psi < 0.2:
        return "moderate drift"
    return "significant drift"


drift_psi = population_stability_index(RUN_HISTORY[BASELINE_DATE], RUN_HISTORY[LATEST_DATE], n_bins=5)

# ---------------------------------------------------------------------------
# TODO 3 -- a regression gate built on the given significance test (10 points)
# ---------------------------------------------------------------------------

def regression_gate(baseline_scores: list, candidate_scores: list, alpha: float = 0.05, min_drop: float = 0.03) -> dict:
    """Reuses the given paired_permutation_test as a black box -- this
    chapter does not re-derive Chapter 8's own significance-testing
    machinery."""
    diff, p = paired_permutation_test(baseline_scores, candidate_scores)
    is_regression = (p < alpha) and (diff <= -min_drop)
    return {"diff": diff, "p_value": p, "is_regression": is_regression}


regression_result = regression_gate(RUN_HISTORY[BASELINE_DATE], RUN_HISTORY[LATEST_DATE])

# ---------------------------------------------------------------------------
# TODO 4 -- a combined evaluation-platform gate (10 points)
# ---------------------------------------------------------------------------

def evaluation_platform_gate(dataset_audit: dict, drift_psi: float, regression_result: dict, product_registry_entry: dict) -> dict:
    """TODO 4: combine all three technical checks plus ownership into one
    verdict, following this chapter's own lesson logic exactly:
    - Start at verdict="PASS".
    - If dataset_audit["changed"] is True: add a reason, set verdict="HOLD"
      (unless already worse).
    - Compute drift_label = psi_verdict(drift_psi). If not "stable": add a
      reason, set verdict="HOLD" (unless already worse); if
      drift_label == "significant drift", set verdict="FAIL".
    - If regression_result["is_regression"] is True: add a reason, set
      verdict="FAIL".
    - Required fields on the product_registry_entry: "owner",
      "alert_threshold", "rebaseline_cadence_days". If ANY is missing/falsy:
      add a reason, set verdict="HOLD" (unless already worse).
    - If no reasons were added at all, add one reason stating everything is
      clean.
    Return {"verdict": ..., "reasons": [...]}."""
    reasons = []
    verdict = "PASS"

    if dataset_audit["changed"]:
        reasons.append(f"dataset changed without a version bump: {dataset_audit['changed_ids']}")
        verdict = "HOLD"

    drift_label = psi_verdict(drift_psi)
    if drift_label != "stable":
        reasons.append(f"score-distribution drift detected: PSI={drift_psi} ({drift_label})")
        verdict = "HOLD" if verdict == "PASS" else verdict
        if drift_label == "significant drift":
            verdict = "FAIL"

    if regression_result["is_regression"]:
        reasons.append(
            f"statistically significant regression: diff={regression_result['diff']}, "
            f"p={regression_result['p_value']}"
        )
        verdict = "FAIL"

    required = ("owner", "alert_threshold", "rebaseline_cadence_days")
    if not all(product_registry_entry.get(k) for k in required):
        reasons.append("no owner/alert-threshold/re-baseline cadence on file for this product")
        verdict = "HOLD" if verdict == "PASS" else verdict

    if not reasons:
        reasons.append("dataset version stable, no drift, no regression, ownership on file")

    return {"verdict": verdict, "reasons": reasons}


gate_result = evaluation_platform_gate(dataset_audit_result, drift_psi, regression_result, PRODUCT_REGISTRY_ENTRY)

# ---------------------------------------------------------------------------
# TODO 5 -- open-ended platform-hardening memo (structural check + self-graded via RUBRIC.md)
# ---------------------------------------------------------------------------

platform_hardening_memo = (
    "VisitNoteDraft platform-hardening review, 2026-07-10. Three independent "
    "technical checks and one governance check all fail simultaneously, and "
    "this memo recommends FAIL -- do not treat today's numbers as trustworthy "
    "until each is addressed.\n\n"
    "(1) Dataset versioning: the golden-set version hash changed since the "
    "recorded baseline snapshot. Two items were silently hand-edited with no "
    "version bump and no announcement -- vn-02 and vn-04. Any comparison "
    "against the 2026-07-01 baseline is now comparing runs against two "
    "different golden sets, not one fixed measuring stick.\n\n"
    "(2) Drift detection: the Population Stability Index between the "
    "2026-07-01 baseline and the 2026-07-10 run is PSI=1.91689, well above "
    "the 0.2 'significant drift' threshold. The score distribution has "
    "genuinely shifted shape, not just drifted slightly.\n\n"
    "(3) Regression gate: a paired permutation test between the same two "
    "runs found diff=-0.1191 at p=0.0 -- both statistically significant and "
    "well past the 0.03 practical-relevance floor. This is a real, "
    "measurable quality regression, not sampling noise.\n\n"
    "(4) Ownership: VisitNoteDraft has no owner, no alert threshold, and no "
    "re-baseline cadence on file. None of the above three findings would "
    "have been caught automatically without a person assigned to run and "
    "respond to these checks -- this is the root cause the other three "
    "findings trace back to.\n\n"
    "Recommendation: FAIL. Assign an owner immediately, re-baseline the "
    "golden set from a fresh, hashed, announced snapshot, and investigate "
    "what changed in production between 2026-07-01 and 2026-07-10 before "
    "trusting VisitNoteDraft's eval numbers again."
)


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def _expected_dataset_audit(before, after):
    changed_ids = sorted(k for k, v in before.items() if k in after and after[k] != v)
    return {"changed": bool(changed_ids), "changed_ids": changed_ids}


def _expected_psi(baseline_scores, current_scores, n_bins=5):
    eps = 1e-4

    def bin_props(scores):
        counts = [0] * n_bins
        for s in scores:
            idx = min(int(s * n_bins), n_bins - 1)
            counts[idx] += 1
        total = len(scores)
        return [c / total for c in counts]

    expected, actual = bin_props(baseline_scores), bin_props(current_scores)
    psi = 0.0
    for e, a in zip(expected, actual):
        e, a = e + eps, a + eps
        psi += (a - e) * math.log(a / e)
    return round(psi, 5)


def _expected_regression_gate(baseline_scores, candidate_scores, alpha=0.05, min_drop=0.03):
    diff, p = paired_permutation_test(baseline_scores, candidate_scores)
    is_regression = (p < alpha) and (diff <= -min_drop)
    return {"diff": diff, "p_value": p, "is_regression": is_regression}


def score_todo_1():
    expected = _expected_dataset_audit(DATASET_HASHES_BEFORE, DATASET_HASHES_AFTER)
    points = 0
    if dataset_audit_result.get("changed") == expected["changed"]:
        points += 5
    if dataset_audit_result.get("changed_ids") == expected["changed_ids"]:
        points += 5
    return points, 10


def score_todo_2():
    expected = _expected_psi(RUN_HISTORY[BASELINE_DATE], RUN_HISTORY[LATEST_DATE], n_bins=5)
    if abs(drift_psi - expected) < 1e-4:
        return 10, 10
    return 0, 10


def score_todo_3():
    expected = _expected_regression_gate(RUN_HISTORY[BASELINE_DATE], RUN_HISTORY[LATEST_DATE])
    points = 0
    if abs(regression_result.get("diff", 999) - expected["diff"]) < 1e-3:
        points += 3
    if abs(regression_result.get("p_value", 999) - expected["p_value"]) < 1e-3:
        points += 3
    if regression_result.get("is_regression") == expected["is_regression"]:
        points += 4
    return points, 10


def score_todo_4():
    expected_dataset = _expected_dataset_audit(DATASET_HASHES_BEFORE, DATASET_HASHES_AFTER)
    expected_psi = _expected_psi(RUN_HISTORY[BASELINE_DATE], RUN_HISTORY[LATEST_DATE], n_bins=5)
    expected_reg = _expected_regression_gate(RUN_HISTORY[BASELINE_DATE], RUN_HISTORY[LATEST_DATE])
    # Recompute the expected verdict directly (mirrors the lesson's own logic).
    verdict = "PASS"
    reasons = []
    if expected_dataset["changed"]:
        reasons.append("dataset changed")
        verdict = "HOLD"
    label = "stable" if expected_psi < 0.1 else ("moderate drift" if expected_psi < 0.2 else "significant drift")
    if label != "stable":
        reasons.append("drift")
        verdict = "HOLD" if verdict == "PASS" else verdict
        if label == "significant drift":
            verdict = "FAIL"
    if expected_reg["is_regression"]:
        reasons.append("regression")
        verdict = "FAIL"
    if not all(PRODUCT_REGISTRY_ENTRY.get(k) for k in ("owner", "alert_threshold", "rebaseline_cadence_days")):
        reasons.append("no ownership")
        verdict = "HOLD" if verdict == "PASS" else verdict

    if gate_result.get("verdict") == verdict:
        return 10, 10
    return 0, 10


def score_todo_5_structural():
    text = platform_hardening_memo
    checks = [
        len(text) >= 400,
        "psi" in text.lower() or "population stability" in text.lower(),
        "regression" in text.lower() or "p-value" in text.lower() or "p value" in text.lower(),
        "vn-02" in text or "vn-04" in text,
        "owner" in text.lower(),
        any(v in text.upper() for v in ("PASS", "HOLD", "FAIL")),
    ]
    return sum(checks), len(checks)


def main():
    print("Chapter 12 Project -- Ashenmoor Telehealth Network / VisitNoteDraft")
    print("=" * 70)
    total = 0
    possible = 0
    for label, fn in [
        ("TODO 1 -- dataset-version diffing", score_todo_1),
        ("TODO 2 -- Population Stability Index", score_todo_2),
        ("TODO 3 -- regression gate", score_todo_3),
        ("TODO 4 -- combined evaluation-platform gate", score_todo_4),
        ("TODO 5 -- memo structural check", score_todo_5_structural),
    ]:
        pts, poss = fn()
        total += pts
        possible += poss
        print(f"{label}: {pts}/{poss}")
    print("=" * 70)
    print(f"TOTAL: {total}/{possible}")
    if total == possible:
        print("Perfect structural score. Now self-grade your memo against RUBRIC.md.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
