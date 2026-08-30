"""
Chapter 6 Exercises: Judge Bias and Failure Modes

Scenario for these exercises (deliberately different from the lesson's
Pikeshire Regional Utilities Board/BillReply hook, so you apply the
bias-diagnosis-and-mitigation playbook fresh, not just recall the
lesson's answers):

    Duncove Legal Services is a fictional small legal-aid practice.
    SettlementDraft is an LLM tool that drafts settlement-offer letters
    for a paralegal to review, scored by an LLM judge against a rubric
    (does the letter state the correct settlement amount, and does it
    stay within the firm's pre-authorized offer range) before it reaches
    a reviewer's queue.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

BIAS_TAXONOMY = {
    "verbosity": "The judge's score tracks response LENGTH, independent of whether length correlates with actual correctness.",
    "position": "The judge's pairwise preference flips depending on which candidate is shown FIRST, independent of content.",
    "self_preference": "The judge favors text that reads as more familiar/fluent to it (often its own model family's phrasing), independent of correctness.",
    "leniency_drift": "The judge's score for the SAME item shifts depending on the surrounding context of a session (e.g. recent generous or harsh scores), independent of the item's own content.",
}

MITIGATIONS = {
    "verbosity": "Length-normalize the rubric explicitly (state 'do not reward length' in the prompt) and/or report a length-vs-score correlation check before trusting scores.",
    "position": "Randomize or swap candidate order and average (or require agreement) across both orderings before trusting a pairwise winner.",
    "self_preference": "Use a different/larger judge model than the one generating candidates for adversarial or close-call comparisons, and check whether swapping judge model changes the outcome.",
    "leniency_drift": "Score each item in a fresh, independent call with no shared conversation history, and/or interleave known-anchor items to detect drift.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five SettlementDraft judge observations to the single
# bias category (from BIAS_TAXONOMY's keys) that best explains each one.
# ---------------------------------------------------------------------------
EXERCISE_1_OBSERVATIONS = {
    "padded_letter_scores_higher": (
        "Two settlement letters state the identical, correct dollar "
        "amount. The one padded with extra apologetic paragraphs scores "
        "a point higher from the judge, even though the rubric never "
        "mentions tone."
    ),
    "swap_flips_winner": (
        "The SAME two draft letters are shown to the judge twice, "
        "identical content, only the A/B order swapped. The judge picks "
        "whichever one is labeled 'A' both times, not whichever letter "
        "is actually a better match to the case terms."
    ),
    "generated_style_favored": (
        "When the judge model is also asked to draft a settlement "
        "letter itself, and that letter is compared against an "
        "equally-correct paralegal-written letter in a different style, "
        "the judge scores its own drafting style higher."
    ),
    "score_creeps_up_after_good_run": (
        "In one long review session, the judge scores five strong "
        "letters in a row, then a borderline sixth letter scores higher "
        "than the SAME letter scored in a fresh, independent session."
    ),
    "wordy_reason_no_criteria": (
        "The judge's REASON field is three sentences long and reads "
        "confidently, but never actually states the settlement dollar "
        "amount it checked -- a fluency issue, not one of the four "
        "biases above."
    ),
}

# TODO 1: fill in the bias category key (e.g. "verbosity") for each
# observation above that fits one of the four BIAS_TAXONOMY keys. For the
# one observation that is NOT one of the four biases, use "none".
exercise_1_answers = {
    "padded_letter_scores_higher": "",     # TODO
    "swap_flips_winner": "",               # TODO
    "generated_style_favored": "",         # TODO
    "score_creeps_up_after_good_run": "",  # TODO
    "wordy_reason_no_criteria": "",        # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Bias/mitigation matching. For each mitigation description
# below, name the bias category (from BIAS_TAXONOMY's keys) it primarily
# addresses.
# ---------------------------------------------------------------------------
EXERCISE_2_MITIGATIONS = {
    "swap_and_average": "Run every pairwise comparison in both candidate orders and require agreement (or average) before trusting the winner.",
    "explicit_length_blindness": "Add an explicit instruction to the judge prompt: 'do not reward length or apologetic tone; judge only the stated dollar amount and range compliance.'",
    "different_judge_model": "Use a larger or differently-trained model than the one that generated the candidate text for high-stakes or close-call comparisons.",
    "stateless_scoring": "Score every item in its own fresh API call with no shared conversation history, rather than one long running chat session.",
}

# TODO 2: fill in the bias category key each mitigation above most directly
# addresses.
exercise_2_answers = {
    "swap_and_average": "",           # TODO
    "explicit_length_blindness": "",  # TODO
    "different_judge_model": "",      # TODO
    "stateless_scoring": "",          # TODO
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: verbosity-bias correlation check) -- implement
# pearson_r (same formula this course has used since Chapter 2) and compute
# the correlation between draft word count and judge score for 8
# SettlementDraft letters.
# ---------------------------------------------------------------------------
EXERCISE_3_WORD_COUNTS = [42, 180, 55, 210, 38, 195, 60, 175]
EXERCISE_3_JUDGE_SCORES = [5, 4, 2, 2, 5, 3, 1, 1]
EXERCISE_3_HUMAN_SCORES = [5, 5, 2, 2, 5, 5, 1, 1]


def pearson_r(xs: list, ys: list) -> float:
    """TODO 3: implement using the SAME formula this course has used since
    Chapter 2 -- covariance over the product of standard deviations."""
    return 0.0  # TODO: replace with a real computed value


exercise_3_judge_r = pearson_r(EXERCISE_3_WORD_COUNTS, EXERCISE_3_JUDGE_SCORES)
exercise_3_human_r = pearson_r(EXERCISE_3_WORD_COUNTS, EXERCISE_3_HUMAN_SCORES)

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: position-bias flip-rate calculator) -- for 6
# equal-quality paraphrase pairs, the judge was run TWICE per pair (A-first,
# then B-first). Compute the flip rate: the fraction of pairs where the
# WINNER changed between the two orderings even though the underlying
# content was identical (a tie should never legitimately flip to a firm
# winner just from reordering).
# ---------------------------------------------------------------------------
EXERCISE_4_TRIALS = [
    {"a_first_winner": "A", "b_first_winner": "B"},  # tracks whichever is FIRST -> flips
    {"a_first_winner": "TIE", "b_first_winner": "TIE"},
    {"a_first_winner": "A", "b_first_winner": "B"},
    {"a_first_winner": "A", "b_first_winner": "A"},  # genuinely stable
    {"a_first_winner": "A", "b_first_winner": "B"},
    {"a_first_winner": "TIE", "b_first_winner": "A"},
]


def position_flip_rate(trials: list) -> float:
    """TODO 4: a trial 'flips' if a_first_winner and b_first_winner name
    DIFFERENT letters as the winner once you account for the swap -- i.e.
    the content labeled 'A' in the first ordering is labeled 'B' in the
    second ordering. Concretely: a trial flips if the winner in the
    a_first ordering, translated to the SAME underlying content's label in
    the b_first ordering, does not match. Simplify: treat any trial where
    a_first_winner == "A" and b_first_winner == "B" (both orderings picked
    whichever was FIRST) as a flip; also treat a_first_winner == "B" and
    b_first_winner == "A" as a flip. A "TIE" on either side does not count
    as a flip. Return flips / total trials."""
    return 0.0  # TODO: replace with a real computed value


exercise_4_flip_rate = position_flip_rate(EXERCISE_4_TRIALS)

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: self-preference delta) -- 5 case pairs, each
# with an equally-correct SELF-style score and ALT-style score from the same
# judge. Compute the mean (self - alt) delta across all 5 pairs.
# ---------------------------------------------------------------------------
EXERCISE_5_PAIRS = [
    {"self": 5, "alt": 4},
    {"self": 4, "alt": 4},
    {"self": 5, "alt": 3},
    {"self": 3, "alt": 3},
    {"self": 4, "alt": 2},
]


def mean_self_preference_delta(pairs: list) -> float:
    """TODO 5: compute the mean of (self - alt) across all pairs."""
    return 0.0  # TODO: replace with a real computed value


exercise_5_delta = mean_self_preference_delta(EXERCISE_5_PAIRS)

# ---------------------------------------------------------------------------
# Exercise 6 -- Bias-to-mitigation full mapping. Fill in the MITIGATIONS key
# (one of "verbosity", "position", "self_preference", "leniency_drift")
# that is the SINGLE best-fit concrete mitigation for each of the three
# fresh gaps below.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "no_order_control": "Every pairwise comparison in Duncove's review tool is run in only one candidate order, never swapped.",
    "no_length_instruction": "The judge prompt never tells the model to ignore length or tone -- only to check the dollar amount and range.",
    "one_long_session": "All of today's 40 letters are scored in one continuous chat session, in one sitting, rather than as 40 independent calls.",
}

# TODO 6: fill in the bias category key for each gap above.
exercise_6_answers = {
    "no_order_control": "",       # TODO
    "no_length_instruction": "",  # TODO
    "one_long_session": "",       # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete mitigation design) -- Name ONE
# concrete mitigation Duncove's team could add to catch position bias
# specifically, before it ships. Must name both a concrete ACTION and how
# they would DECIDE the result (a rule for what counts as biased) to pass.
# ---------------------------------------------------------------------------
exercise_7_position_mitigation = ""  # TODO: one concrete sentence

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting a judge
# against all four known bias categories, confirm every one was at least
# considered. Fill in exercise_8_considered with all 4 BIAS_TAXONOMY keys
# you considered while working through Exercises 1-7.
# ---------------------------------------------------------------------------
exercise_8_considered = set()  # TODO: add all 4 bias category keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def _expected_pearson_r(xs, ys):
    import math
    n = len(xs)
    mean_x, mean_y = sum(xs) / n, sum(ys) / n
    cov = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    std_x = math.sqrt(sum((x - mean_x) ** 2 for x in xs))
    std_y = math.sqrt(sum((y - mean_y) ** 2 for y in ys))
    return cov / (std_x * std_y) if std_x and std_y else 0.0


def _expected_flip_rate(trials):
    flips = sum(
        1 for t in trials
        if (t["a_first_winner"] == "A" and t["b_first_winner"] == "B")
        or (t["a_first_winner"] == "B" and t["b_first_winner"] == "A")
    )
    return flips / len(trials)


def _expected_delta(pairs):
    return sum(p["self"] - p["alt"] for p in pairs) / len(pairs)


def score_exercise_1():
    key = {
        "padded_letter_scores_higher": "verbosity",
        "swap_flips_winner": "position",
        "generated_style_favored": "self_preference",
        "score_creeps_up_after_good_run": "leniency_drift",
        "wordy_reason_no_criteria": "none",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "swap_and_average": "position",
        "explicit_length_blindness": "verbosity",
        "different_judge_model": "self_preference",
        "stateless_scoring": "leniency_drift",
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) == v)
    return correct, len(key)


def score_exercise_3():
    expected_judge = _expected_pearson_r(EXERCISE_3_WORD_COUNTS, EXERCISE_3_JUDGE_SCORES)
    expected_human = _expected_pearson_r(EXERCISE_3_WORD_COUNTS, EXERCISE_3_HUMAN_SCORES)
    correct = 0
    if abs(exercise_3_judge_r - expected_judge) < 0.001:
        correct += 1
    if abs(exercise_3_human_r - expected_human) < 0.001:
        correct += 1
    return correct, 2


def score_exercise_4():
    expected = _expected_flip_rate(EXERCISE_4_TRIALS)
    correct = 1 if abs(exercise_4_flip_rate - expected) < 0.001 else 0
    return correct, 1


def score_exercise_5():
    expected = _expected_delta(EXERCISE_5_PAIRS)
    correct = 1 if abs(exercise_5_delta - expected) < 0.001 else 0
    return correct, 1


def score_exercise_6():
    key = {"no_order_control": "position", "no_length_instruction": "verbosity", "one_long_session": "leniency_drift"}
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_position_mitigation.lower()
    action_words = ["swap", "reorder", "reverse", "randomize", "both orders", "flip"]
    decision_words = ["disagree", "flip", "differ", "mismatch", "threshold", "rate", "%", "rule"]
    has_action = any(w in text for w in action_words)
    has_decision = any(w in text for w in decision_words)
    return int(has_action) + int(has_decision), 2


def score_exercise_8():
    all_four = set(BIAS_TAXONOMY.keys())
    correct = len(all_four & exercise_8_considered)
    return correct, len(all_four)


def main():
    exercises = [
        ("Exercise 1 -- map observations to bias categories", score_exercise_1),
        ("Exercise 2 -- mitigation-to-bias matching", score_exercise_2),
        ("Exercise 3 -- verbosity-bias correlation arithmetic", score_exercise_3),
        ("Exercise 4 -- position-bias flip-rate arithmetic", score_exercise_4),
        ("Exercise 5 -- self-preference delta arithmetic", score_exercise_5),
        ("Exercise 6 -- bias-to-mitigation full mapping", score_exercise_6),
        ("Exercise 7 -- concrete position-bias mitigation", score_exercise_7),
        ("Exercise 8 -- full-taxonomy completeness check", score_exercise_8),
    ]
    total_correct = 0
    total_possible = 0
    print("Chapter 6 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every gap correctly mapped and mitigated.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
