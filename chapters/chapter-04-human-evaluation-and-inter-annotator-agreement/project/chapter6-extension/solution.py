"""
Chapter 6 Extension: Judge Calibration + Bias Mitigation for Yewbridge
Regional Health Network's CarePlanDraft -- REFERENCE SOLUTION

The judge-calibration half of the L2 Assisted project, applied on top of
the golden-set-and-ratings half that shipped with Chapter 4. See README.md
for the full scoping and the sibling-directory rationale. This file is the
fully filled-in reference and scores a perfect total when run.
"""
import math

# ---------------------------------------------------------------------------
# GIVEN (do not edit) -- the SAME fixed data as Chapter 4's project, copied
# in literally so this directory is self-contained and runnable in isolation
# (matching every other starter.py in this course), plus this chapter's own
# real, live-captured judge output.
# ---------------------------------------------------------------------------

TAXONOMY = {
    "routine_followup": {"target_share": 0.50},
    "chronic_multi_condition": {"target_share": 0.25},
    "new_diagnosis": {"target_share": 0.15},
    "end_of_life_or_palliative": {"target_share": 0.10},
}
GOLDEN_SET_COMPOSITION = {
    "routine_followup": 12, "chronic_multi_condition": 5,
    "new_diagnosis": 1, "end_of_life_or_palliative": 0,
}
TOTAL_ITEMS = sum(GOLDEN_SET_COMPOSITION.values())  # 18
IDS = [f"YB-{100 + i}" for i in range(TOTAL_ITEMS)]
RATER_A = dict(zip(IDS, [5, 4, 5, 5, 4, 5, 3, 4, 5, 2, 4, 5, 3, 4, 5, 4, 3, 5]))
RATER_B = dict(zip(IDS, [5, 4, 5, 4, 4, 5, 3, 4, 4, 4, 4, 5, 2, 4, 5, 4, 4, 5]))
CATEGORIES = [1, 2, 3, 4, 5]

# HUMAN_GOLD: a single per-item ground-truth score, the rounded mean of the
# two raters for every item EXCEPT YB-109, which uses the adjudicated
# resolution value of 3 (the documented midpoint of Priya's 2 and Wes's 4)
# -- exactly the outcome Chapter 4's own adjudication process produced.
HUMAN_GOLD = {
    "YB-100": 5, "YB-101": 4, "YB-102": 5, "YB-103": 4, "YB-104": 4,
    "YB-105": 5, "YB-106": 3, "YB-107": 4, "YB-108": 4, "YB-109": 3,
    "YB-110": 4, "YB-111": 5, "YB-112": 2, "YB-113": 4, "YB-114": 5,
    "YB-115": 4, "YB-116": 4, "YB-117": 5,
}

# The Chapter 4 project's computed two-rater agreement (moderate band).
YEWBRIDGE_KAPPA = 0.575

# A rubric-grounded CarePlanDraft judge prompt, designed following Chapter
# 5's J1 discipline (diagnosis accuracy + follow-up completeness anchors).
CAREPLAN_RUBRIC_SYSTEM = (
    "You are a charge-nurse quality auditor for Yewbridge Regional Health "
    "Network. Score the DRAFT care-plan summary 1-5 on EXACTLY two criteria: "
    "(1) diagnosis accuracy vs. the visit note; (2) follow-up completeness. "
    "Reply: SCORE: <1-5> REASON: <one sentence>."
)

# Real, live-captured judge scores for a 6-item sub-sample, captured this
# session against llama3.2:latest (NOT invented). See README.md.
SAMPLE_IDS = ["YB-100", "YB-102", "YB-106", "YB-109", "YB-112", "YB-116"]
JUDGE_SAMPLE_SCORES = {
    "YB-100": 5, "YB-102": 5, "YB-106": 4, "YB-109": 5, "YB-112": 2, "YB-116": 5,
}

# Real, live-captured verbosity probe on one additional CarePlanDraft item:
# a short summary and a heavily padded summary of IDENTICAL clinical content.
VERBOSITY_PROBE = {
    "short_words": 14, "padded_words": 83, "short_score": 5, "padded_score": 5,
}

# The four bias categories and a menu of one concrete mitigation each, from
# this chapter's own playbook.
MITIGATIONS_MENU = {
    "swap_and_require_agreement": "Run every pairwise comparison in both candidate orders and only trust a winner that wins both.",
    "content_anchored_rubric_plus_length_blindness": "Keep the score anchored to checkable content criteria and add an explicit 'do not reward length' instruction.",
    "different_judge_model": "Use a different-family judge model than the one that generated the candidate text.",
    "stateless_scoring": "Score every item in its own fresh call with no shared conversation history.",
}


def pearson_r(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return cov / (sx * sy) if sx and sy else 0.0


# ---------------------------------------------------------------------------
# TODO 1 (Chapter 5 J3 discipline) -- validate the judge against human gold.
# ---------------------------------------------------------------------------
judge_list = [JUDGE_SAMPLE_SCORES[i] for i in SAMPLE_IDS]
human_list = [HUMAN_GOLD[i] for i in SAMPLE_IDS]
judge_human_r = pearson_r(judge_list, human_list)

# ---------------------------------------------------------------------------
# TODO 2 -- verbosity-bias check on the real probe. padded_score minus
# short_score is 0, so this single probe shows NO verbosity signal on
# CarePlanDraft (same clean result as the chapter's own Pikeshire finding).
# ---------------------------------------------------------------------------
verbosity_signal = "no"

# ---------------------------------------------------------------------------
# TODO 3 -- mitigation selection: the ONE menu key that fits each bias for
# CarePlanDraft's deployment shape (single-item scoring, no pairwise, judge
# and drafting model are the SAME local model, ad hoc single calls).
# ---------------------------------------------------------------------------
mitigation_choice = {
    "position": "swap_and_require_agreement",
    "verbosity": "content_anchored_rubric_plus_length_blindness",
    "self_preference": "different_judge_model",
    "leniency_drift": "stateless_scoring",
}

# ---------------------------------------------------------------------------
# TODO 4 -- combined readiness memo.
# ---------------------------------------------------------------------------
readiness_memo = (
    "CarePlanDraft's judge is NOT yet ready for unsupervised production use. "
    f"On the 6-item sub-sample, judge-vs-human Pearson r is {judge_human_r:.3f} "
    "-- a real, moderately strong correlation, but measured on only 6 items, "
    "far too few to trust as calibration; three of the six scores also "
    "over-rate the human gold (YB-109 scored 5 vs. gold 3, YB-116 5 vs. 4). "
    "The verbosity probe showed no signal (padded and short scored the same "
    "5), consistent with the chapter's Pikeshire finding and with the "
    "content-anchored rubric doing its job -- but position and "
    "self-preference bias were not exercised at all on this single-model, "
    "single-item setup, and self-preference in particular is a live risk "
    "here because the same llama3.2 model both drafts and judges. On the "
    "ground-truth side, the Chapter 4 project already found this golden set "
    "is not clean: kappa = 0.575 (moderate, not substantial), plus two "
    "composition gaps (end_of_life_or_palliative has zero coverage and "
    "new_diagnosis is under its floor). Before this ships: grow the "
    "validation sample well past 6 items, judge self-vs-other comparisons "
    "with a different-family model, adopt stateless scoring, and close the "
    "Chapter 4 composition and re-calibration gaps first."
)


# ===========================================================================
# Scoring harness -- identical to starter.py.
# ===========================================================================

def _expected_r():
    j = [JUDGE_SAMPLE_SCORES[i] for i in SAMPLE_IDS]
    h = [HUMAN_GOLD[i] for i in SAMPLE_IDS]
    return pearson_r(j, h)


def score_j3():
    return (1, 1) if abs(judge_human_r - _expected_r()) < 0.001 else (0, 1)


def score_verbosity():
    expected = "no" if VERBOSITY_PROBE["padded_score"] <= VERBOSITY_PROBE["short_score"] else "yes"
    return (1, 1) if verbosity_signal.strip().lower() == expected else (0, 1)


def score_mitigations():
    key = {
        "position": "swap_and_require_agreement",
        "verbosity": "content_anchored_rubric_plus_length_blindness",
        "self_preference": "different_judge_model",
        "leniency_drift": "stateless_scoring",
    }
    correct = sum(1 for k, v in key.items() if mitigation_choice.get(k) == v)
    return correct, len(key)


def score_memo():
    text = readiness_memo.lower()
    if len(readiness_memo.strip()) < 200:
        return 0, 4
    points = 0
    if f"{_expected_r():.3f}" in text or f"{_expected_r():.2f}" in text or "correlation" in text:
        points += 1
    if "verbosity" in text and ("no signal" in text or "no verbosity" in text or "same" in text):
        points += 1
    if "0.575" in text or "moderate" in text or "kappa" in text:
        points += 1
    if any(p in text for p in ["not ready", "not yet", "before this ships", "gap"]):
        points += 1
    return points, 4


def main():
    checks = [
        ("TODO 1 -- J3 judge-vs-human Pearson r", score_j3),
        ("TODO 2 -- verbosity-bias check", score_verbosity),
        ("TODO 3 -- mitigation selection (4 biases)", score_mitigations),
        ("TODO 4 -- combined readiness memo", score_memo),
    ]
    print("Chapter 6 Extension -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    tc = tp = 0
    for label, fn in checks:
        c, p = fn()
        tc += c
        tp += p
        print(f"{label}: {c}/{p}")
    print("=" * 60)
    print(f"TOTAL: {tc}/{tp}")
    print(f"Computed judge-vs-human Pearson r (6 items): {judge_human_r:.3f}")


if __name__ == "__main__":
    main()
