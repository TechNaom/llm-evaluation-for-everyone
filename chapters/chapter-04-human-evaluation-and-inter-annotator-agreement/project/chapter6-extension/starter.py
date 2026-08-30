"""
Chapter 6 Extension: Judge Calibration + Bias Mitigation for Yewbridge
Regional Health Network's CarePlanDraft

The judge-calibration half of the L2 Assisted project, applied on top of
the golden-set-and-ratings half that shipped with Chapter 4. Read
../README.md and this directory's README.md in full before starting -- this
extension does NOT re-derive the taxonomy, golden set, or two-rater data; it
takes them as a given input (copied in literally below so this directory is
self-contained), exactly the way Chapter 5's hook took Pikeshire's golden
set and human gold labels as given.

Fill in every TODO, then run:

    python3 starter.py

TODOs 1-3 are graded exactly; TODO 4 (the readiness memo) is graded
structurally. Compare against solution.py for a reference.
"""
import math

# ---------------------------------------------------------------------------
# GIVEN (do not edit) -- the SAME fixed data as Chapter 4's project, plus
# this chapter's real, live-captured judge output.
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

# HUMAN_GOLD: rounded mean of the two raters per item, except YB-109 which
# uses the adjudicated resolution value of 3 (Chapter 4's adjudication).
HUMAN_GOLD = {
    "YB-100": 5, "YB-101": 4, "YB-102": 5, "YB-103": 4, "YB-104": 4,
    "YB-105": 5, "YB-106": 3, "YB-107": 4, "YB-108": 4, "YB-109": 3,
    "YB-110": 4, "YB-111": 5, "YB-112": 2, "YB-113": 4, "YB-114": 5,
    "YB-115": 4, "YB-116": 4, "YB-117": 5,
}

YEWBRIDGE_KAPPA = 0.575  # Chapter 4 project's computed two-rater agreement

CAREPLAN_RUBRIC_SYSTEM = (
    "You are a charge-nurse quality auditor for Yewbridge Regional Health "
    "Network. Score the DRAFT care-plan summary 1-5 on EXACTLY two criteria: "
    "(1) diagnosis accuracy vs. the visit note; (2) follow-up completeness. "
    "Reply: SCORE: <1-5> REASON: <one sentence>."
)

# Real, live-captured judge scores for a 6-item sub-sample (llama3.2:latest).
SAMPLE_IDS = ["YB-100", "YB-102", "YB-106", "YB-109", "YB-112", "YB-116"]
JUDGE_SAMPLE_SCORES = {
    "YB-100": 5, "YB-102": 5, "YB-106": 4, "YB-109": 5, "YB-112": 2, "YB-116": 5,
}

# Real, live-captured verbosity probe: short vs padded, IDENTICAL content.
VERBOSITY_PROBE = {
    "short_words": 14, "padded_words": 83, "short_score": 5, "padded_score": 5,
}

MITIGATIONS_MENU = {
    "swap_and_require_agreement": "Run every pairwise comparison in both candidate orders and only trust a winner that wins both.",
    "content_anchored_rubric_plus_length_blindness": "Keep the score anchored to checkable content criteria and add an explicit 'do not reward length' instruction.",
    "different_judge_model": "Use a different-family judge model than the one that generated the candidate text.",
    "stateless_scoring": "Score every item in its own fresh call with no shared conversation history.",
}


def pearson_r(xs, ys):
    """TODO 1a: implement using the SAME formula this course has used since
    Chapter 2 -- covariance over the product of standard deviations."""
    return 0.0  # TODO: replace with a real computed value


# ---------------------------------------------------------------------------
# TODO 1 (Chapter 5 J3 discipline) -- compute judge-vs-human Pearson r on the
# 6 sampled items (JUDGE_SAMPLE_SCORES vs the matching HUMAN_GOLD entries).
# ---------------------------------------------------------------------------
judge_list = []   # TODO: [JUDGE_SAMPLE_SCORES[i] for i in SAMPLE_IDS]
human_list = []   # TODO: [HUMAN_GOLD[i] for i in SAMPLE_IDS]
judge_human_r = 0.0  # TODO: pearson_r(judge_list, human_list)

# ---------------------------------------------------------------------------
# TODO 2 -- verbosity-bias check. Using VERBOSITY_PROBE's real short/padded
# scores, decide whether this probe shows a verbosity-bias signal on
# CarePlanDraft. Answer "yes" or "no".
# ---------------------------------------------------------------------------
verbosity_signal = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# TODO 3 -- mitigation selection. For each of the four bias categories, pick
# the ONE MITIGATIONS_MENU key that fits CarePlanDraft's deployment shape
# (single-item scoring, no pairwise comparisons currently, judge and drafting
# model are the SAME local model, ad hoc single calls not a shared session).
# ---------------------------------------------------------------------------
mitigation_choice = {
    "position": "",         # TODO
    "verbosity": "",        # TODO
    "self_preference": "",  # TODO
    "leniency_drift": "",   # TODO
}

# ---------------------------------------------------------------------------
# TODO 4 -- combined readiness memo. In your own words, using SPECIFIC
# numbers from your TODOs above AND Chapter 4's own findings (the composition
# gaps, kappa = 0.575), state honestly whether CarePlanDraft's judge is ready
# for production use and name every concrete gap still blocking it. Must be
# 200+ characters.
# ---------------------------------------------------------------------------
readiness_memo = ""  # TODO


# ===========================================================================
# Scoring harness -- do not edit below this line.
# ===========================================================================

def _expected_r():
    def pr(xs, ys):
        n = len(xs)
        mx, my = sum(xs) / n, sum(ys) / n
        cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
        sy = math.sqrt(sum((y - my) ** 2 for y in ys))
        return cov / (sx * sy) if sx and sy else 0.0
    j = [JUDGE_SAMPLE_SCORES[i] for i in SAMPLE_IDS]
    h = [HUMAN_GOLD[i] for i in SAMPLE_IDS]
    return pr(j, h)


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
    print("Chapter 6 Extension -- Score Report")
    print("=" * 60)
    tc = tp = 0
    for label, fn in checks:
        c, p = fn()
        tc += c
        tp += p
        print(f"{label}: {c}/{p}")
    print("=" * 60)
    print(f"TOTAL: {tc}/{tp}")
    if tp and tc == tp:
        print("Perfect score -- judge validated, biases mapped to mitigations,")
        print("readiness memo honest. Now self-grade the memo against RUBRIC.md.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
