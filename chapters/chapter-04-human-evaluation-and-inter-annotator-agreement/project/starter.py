"""
Chapter 4 Project (L2 Assisted, partial scaffold): Golden Set + Human
Ratings for Yewbridge Regional Health Network's CarePlanDraft

This is the course's second project -- the L2 Assisted project from the
curriculum map's project ladder ("build a golden set and a calibrated
LLM judge for a provided pipeline, partial scaffold"). It ships in two
parts across two chapters: this chapter supplies the golden-set-and-
human-ratings half (Chapter 3's composition discipline + this chapter's
own agreement discipline); Chapter 6 adds the LLM-judge-calibration half
on top of what you build here. See README.md for the full scoping
explanation and RUBRIC.md for grading criteria.

THE SYSTEM
----------
Yewbridge Regional Health Network is a fictional multi-clinic health
system. CarePlanDraft is an LLM tool that drafts a post-visit care-plan
summary from a clinician's raw visit notes, for a charge nurse to review
before it's added to the patient's record. A junior data analyst has
already done SOME of the work -- this is a PARTIAL scaffold, not a
from-scratch build:

  - A visit-type taxonomy with real production target shares (below).
  - An 18-item golden set already assembled and counted by category.
  - Two charge nurses (Priya and Wes) have ALREADY independently rated
    all 18 items on CarePlanDraft's 1-5 rubric (real, fixed data below
    -- do not edit RATER_A / RATER_B).

None of that work has been AUDITED yet. Your job is to apply both
disciplines this course has taught so far -- Chapter 3's composition
audit and this chapter's agreement/adjudication process -- to find out
whether this golden set and its ground truth are actually trustworthy,
and to produce an honest readiness memo. Building or calibrating an LLM
judge against this ground truth is explicitly OUT of scope here -- that
is Chapter 6's job, once this chapter's half is solid.

Fill in every TODO, then run:

    python3 starter.py

to see a score report (deterministic checks for TODOs 1-3, a length/
content check for TODO 4).
"""

# ---------------------------------------------------------------------------
# GIVEN (partial scaffold) -- do not edit anything in this section.
# ---------------------------------------------------------------------------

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

# ---------------------------------------------------------------------------
# TODO 1 (Chapter 3 discipline) -- Composition audit. For each taxonomy
# category, compute the actual share (count / TOTAL_ITEMS) and decide
# whether it's adequately covered using the same rule Chapter 3 used:
# actual_share >= target_share * 0.5. Fill in True/False per category.
# ---------------------------------------------------------------------------
composition_audit = {
    "routine_followup": None,             # TODO
    "chronic_multi_condition": None,      # TODO
    "new_diagnosis": None,                # TODO
    "end_of_life_or_palliative": None,    # TODO
}

# ---------------------------------------------------------------------------
# TODO 2 (Chapter 4 discipline) -- Implement general multiclass Cohen's
# kappa (same formula as the lesson's cohens_kappa_multiclass) and compute
# it on RATER_A vs. RATER_B over all 18 items.
# ---------------------------------------------------------------------------
def cohens_kappa_multiclass(ratings_a: dict, ratings_b: dict, ids: list, categories: list) -> float:
    """TODO: implement -- observed agreement is the diagonal sum of the
    confusion matrix over n, expected agreement is the sum of each
    category's row-marginal times column-marginal (as probabilities),
    and kappa is (p_observed - p_expected) / (1 - p_expected)."""
    return 0.0  # TODO: replace with a real computed value


computed_kappa = cohens_kappa_multiclass(RATER_A, RATER_B, IDS, CATEGORIES)

# ---------------------------------------------------------------------------
# TODO 3 (Chapter 4 discipline) -- Adjudication. Using the SAME threshold
# rule as the lesson (route to adjudication if |a - b| >= 2), fill in the
# list of item IDs that need adjudication.
# ---------------------------------------------------------------------------
adjudication_needed = []  # TODO: list of item IDs from IDS

# ---------------------------------------------------------------------------
# TODO 4 -- Readiness memo. In 3-6 sentences, using SPECIFIC numbers from
# your own TODOs 1-3 above (not vague language), state whether this
# golden set and its ground truth are ready to be handed to Chapter 6 as
# an LLM judge's calibration target, and name every concrete gap still
# blocking that (composition gaps AND agreement-process gaps both count).
# ---------------------------------------------------------------------------
readiness_memo = ""  # TODO


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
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
    # Must name the zero-coverage category specifically.
    if "end_of_life" in text or "end-of-life" in text or "palliative" in text:
        points += 1
    # Must name the under-covered category.
    if "new_diagnosis" in text or "new diagnosis" in text:
        points += 1
    # Must reference the actual computed kappa value (rounded) or its band.
    kappa_str = f"{_expected_kappa():.2f}"[:3]  # e.g. "0.5"
    if kappa_str in text or "moderate" in text:
        points += 1
    # Must explicitly say "not ready" / "not yet" / similar, not a false all-clear.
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

    print("Chapter 4 Project -- Score Report")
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
    if total_possible and total_correct == total_possible:
        print("Perfect score -- now self-grade the QUALITY of your readiness")
        print("memo against RUBRIC.md, not just whether it passed this check.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
