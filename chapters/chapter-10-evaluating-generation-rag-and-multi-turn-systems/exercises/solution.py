"""
Chapter 10 Exercises: Evaluating Generation, RAG, and Multi-Turn Systems

Scenario for these exercises (deliberately different from the lesson's
Mossvale Regional Library Network/StackFinder hook, so you apply the
generation/RAG/multi-turn evaluation toolkit fresh, not just recall the
lesson's answers):

    Larkhaven Community College is a fictional two-year community college.
    CourseAdvisor is an LLM tool that answers student questions about
    prerequisites, deadlines, credit limits, and transfer policy by
    retrieving passages from the college catalog and generating an answer.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

import re

CONCEPT_TAXONOMY = {
    "claim_decomposition_faithfulness": "Decomposing a generated answer into individual claims and checking each one against retrieved context, scoring the fraction supported -- catches fabrication a relevance-only check cannot.",
    "answer_relevance": "Whether the answer actually addresses what was asked, deliberately independent of whether its claims are true.",
    "faithfulness_relevance_divergence": "Recognizing that faithfulness and relevance are separate axes -- an answer can be relevant but fabricated, or faithful but non-responsive -- and reporting them separately rather than blending them into one score.",
    "multi_turn_coherence": "Tracking a small set of facts asserted across assistant turns and flagging when the same fact is asserted two different, contradictory ways.",
    "goal_completion": "Checking a full conversation against a concrete checklist of required outcomes, rather than judging any single turn's tone or fluency.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five CourseAdvisor situations to the single concept
# (from CONCEPT_TAXONOMY's keys) that best explains each one.
# ---------------------------------------------------------------------------
EXERCISE_1_SITUATIONS = {
    "sounds_right_but_fabricated": (
        "CourseAdvisor's answer directly and confidently answers a "
        "question about a course's prerequisite, but names a prerequisite "
        "course that appears nowhere in the retrieved catalog passage."
    ),
    "true_but_off_topic": (
        "A student asks CourseAdvisor for the drop deadline for a "
        "specific course. CourseAdvisor responds with a fully accurate "
        "answer about the ADD deadline instead, never mentioning the drop "
        "deadline at all."
    ),
    "two_failure_modes_conflated": (
        "A team wants one single blended 'quality score' for "
        "CourseAdvisor's RAG answers, and is warned this would make it "
        "impossible to tell whether a low score means a fabrication or "
        "simply a non-answer."
    ),
    "conflicting_across_turns": (
        "Over a four-turn advising chat, CourseAdvisor first says a "
        "course has no prerequisite, then two turns later says the same "
        "course requires a specific prerequisite course."
    ),
    "friendly_but_unresolved": (
        "A multi-turn conversation about registering for a waitlisted "
        "course ends with CourseAdvisor being warm and encouraging, "
        "without ever stating whether the student was actually added to "
        "the waitlist."
    ),
}

# Filled in: the concept key for each situation above.
exercise_1_answers = {
    "sounds_right_but_fabricated": "claim_decomposition_faithfulness",
    "true_but_off_topic": "answer_relevance",
    "two_failure_modes_conflated": "faithfulness_relevance_divergence",
    "conflicting_across_turns": "multi_turn_coherence",
    "friendly_but_unresolved": "goal_completion",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Tool-to-concept matching. For each tool description below,
# name the concept category (from CONCEPT_TAXONOMY's keys) it belongs to.
# ---------------------------------------------------------------------------
EXERCISE_2_TOOLS = {
    "sentence_level_claim_check": "Split a generated answer into individual claims and check each one's word overlap against the retrieved passage.",
    "question_term_coverage": "Check how many of the original question's own key terms are actually addressed by the answer.",
    "two_axis_report": "Report faithfulness and relevance as two separate numbers per item instead of one blended score.",
    "slot_consistency_check": "Track a small set of specific facts asserted across assistant turns and flag when the same fact gets two different values.",
    "checklist_over_full_transcript": "Check a list of required outcomes against the ENTIRE conversation, not just the last turn.",
}

# Filled in: the concept category key each tool above belongs to.
exercise_2_answers = {
    "sentence_level_claim_check": "claim_decomposition_faithfulness",
    "question_term_coverage": "answer_relevance",
    "two_axis_report": "faithfulness_relevance_divergence",
    "slot_consistency_check": "multi_turn_coherence",
    "checklist_over_full_transcript": "goal_completion",
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: faithfulness scoring) -- implement
# decompose_claims(), claim_supported(), and faithfulness_score() for
# Larkhaven's own 5-item CourseAdvisor advising sample.
# ---------------------------------------------------------------------------
STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being", "to",
    "of", "in", "on", "at", "for", "and", "or", "but", "with", "as", "by",
    "that", "this", "it", "its", "from", "has", "have", "had", "will",
    "would", "can", "could", "should", "may", "might", "not", "no", "do",
    "does", "did", "if", "then", "than", "so", "we", "you", "your", "our",
    "their", "his", "her", "he", "she", "they", "i", "up", "per", "into",
}


def normalize_words(text: str) -> list:
    return re.findall(r"[a-z0-9']+", text.lower())


def content_words(text: str) -> list:
    return [w for w in normalize_words(text) if w not in STOPWORDS]


ADVISING_ITEMS = [
    {
        "id": "prereq_cs201",
        "question": "What's the prerequisite for CS 201: Data Structures?",
        "context": "CS 201: Data Structures requires CS 101: Introduction to Programming as a prerequisite, with a minimum grade of C. No corequisite is required.",
        "answer": "CS 201 requires CS 101 as a prerequisite, with a minimum grade of C.",
    },
    {
        "id": "drop_deadline",
        "question": "What is the deadline to drop a course without a W on my transcript?",
        "context": "Students may drop a course without a W (withdrawal mark) through the end of week 3 of the semester. After week 3, a W is recorded through week 10, the final withdrawal deadline.",
        "answer": "The add deadline for new course registration is the end of week 1 of the semester.",
    },
    {
        "id": "credit_limit",
        "question": "How many credit hours can I take per semester without special approval?",
        "context": "Undergraduate students may enroll in up to 18 credit hours per semester without advisor approval. Enrollment above 18 hours requires written advisor sign-off.",
        "answer": "You can enroll in unlimited credit hours as long as you maintain a 3.0 GPA, with no advisor sign-off ever required.",
    },
    {
        "id": "gpa_honors",
        "question": "What GPA do I need to graduate with honors?",
        "context": "Graduation with honors requires a cumulative GPA of 3.5 or higher at the time of degree conferral. Departmental honors have separate, department-specific requirements.",
        "answer": "You need a cumulative GPA of 3.5 or higher at the time of degree conferral to graduate with honors.",
    },
    {
        "id": "transfer_credit",
        "question": "Will my transfer credits from another college count toward my degree?",
        "context": "Transfer credits are evaluated by the registrar on a course-by-course basis; only courses with a grade of C or higher transfer, and a maximum of 60 credit hours may transfer toward a bachelor's degree.",
        "answer": "Yes, transfer credits from any accredited or non-accredited institution count fully toward your degree with no evaluation needed.",
    },
]


def decompose_claims(text: str) -> list:
    """Split text into sentence-level claims (split on '.', '!', '?'
    boundaries), keeping only claims with 2+ content words."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if len(content_words(p)) >= 2]


def claim_supported(claim: str, context: str, threshold: float = 0.5) -> tuple:
    """Return (is_supported: bool, overlap_ratio: float) -- the fraction of
    the claim's own content words that also appear in context."""
    claim_words = set(content_words(claim))
    if not claim_words:
        return True, 1.0
    context_words = set(content_words(context))
    overlap = claim_words & context_words
    ratio = len(overlap) / len(claim_words)
    return ratio >= threshold, ratio


def faithfulness_score(answer: str, context: str, threshold: float = 0.5) -> tuple:
    """Decompose the answer into claims, score each against context, and
    return (score, supported_list, unsupported_list)."""
    claims = decompose_claims(answer)
    if not claims:
        return 1.0, [], []
    supported, unsupported = [], []
    for c in claims:
        ok, ratio = claim_supported(c, context, threshold)
        (supported if ok else unsupported).append((c, ratio))
    return len(supported) / len(claims), supported, unsupported


exercise_3_scores = {
    it["id"]: faithfulness_score(it["answer"], it["context"])
    for it in ADVISING_ITEMS
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: relevance scoring) -- implement
# relevance_score() for the same 5-item sample.
# ---------------------------------------------------------------------------


def relevance_score(answer: str, question: str, context: str) -> tuple:
    """Compute (relevance, coverage, focus) as the harmonic mean of
    question-term coverage and answer on-topic focus."""
    q_words = set(content_words(question))
    a_words = content_words(answer)
    if not q_words or not a_words:
        return 0.0, 0.0, 0.0
    coverage = len(q_words & set(a_words)) / len(q_words)
    topic_words = q_words | set(content_words(context))
    on_topic = sum(1 for w in a_words if w in topic_words)
    focus = on_topic / len(a_words)
    if coverage + focus == 0:
        return 0.0, coverage, focus
    return 2 * coverage * focus / (coverage + focus), coverage, focus


exercise_4_scores = {
    it["id"]: relevance_score(it["answer"], it["question"], it["context"])
    for it in ADVISING_ITEMS
}

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: multi-turn coherence) -- implement
# extract_facts(), check_slot_consistency(), and multi_turn_coherence_score()
# for two provided CourseAdvisor conversations.
# ---------------------------------------------------------------------------
CONVERSATION_X_CONTRADICTS = [
    ("user", "Does CS 340 have a prerequisite?"),
    ("assistant", "No, CS 340 has no prerequisite -- it's open to any student."),
    ("user", "Are you sure? My friend said they needed CS 201 first."),
    ("assistant", "You're right to double check -- CS 340 does require CS 201 as a prerequisite."),
]

CONVERSATION_Y_CONSISTENT = [
    ("user", "How many credit hours can I take this semester?"),
    ("assistant", "You can take up to 18 credit hours without advisor approval."),
    ("user", "What if I want to take more?"),
    ("assistant", "Above 18 credit hours, you'd need written advisor sign-off first."),
]


def extract_facts(text: str) -> dict:
    """Pull two trackable facts out of an assistant turn: 'has_prerequisite'
    (True/False), and 'credit_limit' (int, via a '<N> credit hours'
    pattern)."""
    t = text.lower()
    facts = {}
    if "no prerequisite" in t or "open to any student" in t:
        facts["has_prerequisite"] = False
    elif "prerequisite" in t:
        facts["has_prerequisite"] = True
    m = re.search(r"(\d+) credit hours", t)
    if m:
        facts["credit_limit"] = int(m.group(1))
    return facts


def check_slot_consistency(assistant_turns: list) -> list:
    """Walk assistant turns in order; return a list of (fact_name, (i1, v1),
    (i2, v2)) tuples for any fact asserted twice with two different
    values."""
    seen, contradictions = {}, []
    for i, text in enumerate(assistant_turns):
        for k, v in extract_facts(text).items():
            if k in seen and seen[k][1] != v:
                contradictions.append((k, seen[k], (i, v)))
            seen[k] = (i, v)
    return contradictions


def multi_turn_coherence_score(assistant_turns: list) -> tuple:
    """Return (score, contradictions) where score = 1 - (number of
    contradictions / total facts asserted), floored at 0.0 (1.0 if no facts
    were asserted at all)."""
    contradictions = check_slot_consistency(assistant_turns)
    total = sum(len(extract_facts(t)) for t in assistant_turns)
    if total == 0:
        return 1.0, contradictions
    return max(0.0, 1 - len(contradictions) / total), contradictions


exercise_5_x = multi_turn_coherence_score(
    [t for r, t in CONVERSATION_X_CONTRADICTS if r == "assistant"]
)
exercise_5_y = multi_turn_coherence_score(
    [t for r, t in CONVERSATION_Y_CONSISTENT if r == "assistant"]
)

# ---------------------------------------------------------------------------
# Exercise 6 -- Concept-to-gap full mapping. Fill in the CONCEPT_TAXONOMY
# key that is the SINGLE best-fit concept for each of the three fresh gaps.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "relevance_only_dashboard": "Larkhaven's dashboard shows only an LLM-judge relevance rating for CourseAdvisor's RAG answers, with no check of whether the answers' claims are actually supported by the catalog passages retrieved.",
    "single_blended_score_request": "A stakeholder asks for ONE combined number that captures both whether CourseAdvisor's answers are true and whether they're on-topic, to simplify the weekly report.",
    "last_turn_only_grading": "A QA reviewer grades each CourseAdvisor conversation by reading only the FINAL assistant turn, on the assumption that a good last turn means the whole conversation went well.",
}

# Filled in: the concept category key for each gap above.
exercise_6_answers = {
    "relevance_only_dashboard": "claim_decomposition_faithfulness",
    "single_blended_score_request": "faithfulness_relevance_divergence",
    "last_turn_only_grading": "goal_completion",
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete action) -- Name ONE concrete action
# Larkhaven's team should take before trusting CourseAdvisor's RAG answers
# as fully launch-ready. Must name both a concrete ACTION (a specific check
# to run) and a concrete METRIC/TOOL used to run it.
# ---------------------------------------------------------------------------
exercise_7_action = (
    "Decompose each generated answer into its individual claims and score "
    "faithfulness by checking each claim's content-word overlap ratio "
    "against the actual retrieved catalog context, flagging any answer "
    "whose faithfulness score falls below a stated floor before it is "
    "trusted as launch-ready."
)

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting a
# reported "CourseAdvisor is ready" claim, confirm every concept was at
# least considered. Fill in exercise_8_considered with all 5
# CONCEPT_TAXONOMY keys you considered while working through Exercises 1-7.
# ---------------------------------------------------------------------------
exercise_8_considered = {
    "claim_decomposition_faithfulness", "answer_relevance",
    "faithfulness_relevance_divergence", "multi_turn_coherence",
    "goal_completion",
}


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def _expected_decompose(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if len(content_words(p)) >= 2]


def _expected_claim_supported(claim, context, threshold=0.5):
    claim_words = set(content_words(claim))
    if not claim_words:
        return True, 1.0
    context_words = set(content_words(context))
    overlap = claim_words & context_words
    ratio = len(overlap) / len(claim_words)
    return ratio >= threshold, ratio


def _expected_faithfulness(answer, context, threshold=0.5):
    claims = _expected_decompose(answer)
    if not claims:
        return 1.0, [], []
    supported, unsupported = [], []
    for c in claims:
        ok, ratio = _expected_claim_supported(c, context, threshold)
        (supported if ok else unsupported).append((c, ratio))
    return len(supported) / len(claims), supported, unsupported


def _expected_relevance(answer, question, context):
    q_words = set(content_words(question))
    a_words = content_words(answer)
    if not q_words or not a_words:
        return 0.0, 0.0, 0.0
    coverage = len(q_words & set(a_words)) / len(q_words)
    topic_words = q_words | set(content_words(context))
    on_topic = sum(1 for w in a_words if w in topic_words)
    focus = on_topic / len(a_words)
    if coverage + focus == 0:
        return 0.0, coverage, focus
    return 2 * coverage * focus / (coverage + focus), coverage, focus


def _expected_extract_facts(text):
    t = text.lower()
    facts = {}
    if "no prerequisite" in t or "open to any student" in t:
        facts["has_prerequisite"] = False
    elif "prerequisite" in t:
        facts["has_prerequisite"] = True
    m = re.search(r"(\d+) credit hours", t)
    if m:
        facts["credit_limit"] = int(m.group(1))
    return facts


def _expected_check_slot_consistency(assistant_turns):
    seen, contradictions = {}, []
    for i, text in enumerate(assistant_turns):
        for k, v in _expected_extract_facts(text).items():
            if k in seen and seen[k][1] != v:
                contradictions.append((k, seen[k], (i, v)))
            seen[k] = (i, v)
    return contradictions


def _expected_coherence(assistant_turns):
    contradictions = _expected_check_slot_consistency(assistant_turns)
    total = sum(len(_expected_extract_facts(t)) for t in assistant_turns)
    if total == 0:
        return 1.0, contradictions
    return max(0.0, 1 - len(contradictions) / total), contradictions


def score_exercise_1():
    key = {
        "sounds_right_but_fabricated": "claim_decomposition_faithfulness",
        "true_but_off_topic": "answer_relevance",
        "two_failure_modes_conflated": "faithfulness_relevance_divergence",
        "conflicting_across_turns": "multi_turn_coherence",
        "friendly_but_unresolved": "goal_completion",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "sentence_level_claim_check": "claim_decomposition_faithfulness",
        "question_term_coverage": "answer_relevance",
        "two_axis_report": "faithfulness_relevance_divergence",
        "slot_consistency_check": "multi_turn_coherence",
        "checklist_over_full_transcript": "goal_completion",
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) == v)
    return correct, len(key)


def score_exercise_3():
    correct = 0
    for it in ADVISING_ITEMS:
        exp_score, exp_sup, exp_unsup = _expected_faithfulness(it["answer"], it["context"])
        got = exercise_3_scores.get(it["id"], (None, None, None))
        got_score = got[0] if isinstance(got, tuple) and len(got) > 0 else None
        if got_score is not None and abs(got_score - exp_score) < 0.001:
            correct += 1
    return correct, len(ADVISING_ITEMS)


def score_exercise_4():
    correct = 0
    for it in ADVISING_ITEMS:
        exp_rel, exp_cov, exp_foc = _expected_relevance(it["answer"], it["question"], it["context"])
        got = exercise_4_scores.get(it["id"], (None, None, None))
        got_rel = got[0] if isinstance(got, tuple) and len(got) > 0 else None
        if got_rel is not None and abs(got_rel - exp_rel) < 0.001:
            correct += 1
    return correct, len(ADVISING_ITEMS)


def score_exercise_5():
    correct = 0
    exp_x, _ = _expected_coherence([t for r, t in CONVERSATION_X_CONTRADICTS if r == "assistant"])
    exp_y, _ = _expected_coherence([t for r, t in CONVERSATION_Y_CONSISTENT if r == "assistant"])
    got_x = exercise_5_x[0] if isinstance(exercise_5_x, tuple) and len(exercise_5_x) > 0 else None
    got_y = exercise_5_y[0] if isinstance(exercise_5_y, tuple) and len(exercise_5_y) > 0 else None
    if got_x is not None and abs(got_x - exp_x) < 0.001:
        correct += 1
    if got_y is not None and abs(got_y - exp_y) < 0.001:
        correct += 1
    return correct, 2


def score_exercise_6():
    key = {
        "relevance_only_dashboard": "claim_decomposition_faithfulness",
        "single_blended_score_request": "faithfulness_relevance_divergence",
        "last_turn_only_grading": "goal_completion",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_action.lower()
    action_words = ["decompose", "claim", "faithfulness", "overlap", "context"]
    metric_words = ["faithfulness", "overlap", "ratio", "score", "context"]
    has_action = any(w in text for w in action_words)
    has_metric = any(w in text for w in metric_words)
    return int(has_action) + int(has_metric), 2


def score_exercise_8():
    all_five = set(CONCEPT_TAXONOMY.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map situations to generation/RAG/multi-turn concepts", score_exercise_1),
        ("Exercise 2 -- tool-to-concept matching", score_exercise_2),
        ("Exercise 3 -- faithfulness scoring arithmetic", score_exercise_3),
        ("Exercise 4 -- relevance scoring arithmetic", score_exercise_4),
        ("Exercise 5 -- multi-turn coherence arithmetic", score_exercise_5),
        ("Exercise 6 -- concept-to-gap full mapping", score_exercise_6),
        ("Exercise 7 -- concrete faithfulness-check action", score_exercise_7),
        ("Exercise 8 -- full-taxonomy completeness check", score_exercise_8),
    ]
    total_correct = 0
    total_possible = 0
    print("Chapter 10 Exercises -- Score Report")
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
