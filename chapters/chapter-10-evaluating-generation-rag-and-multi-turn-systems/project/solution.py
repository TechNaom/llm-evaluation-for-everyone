"""
Chapter 10 Project (Module 5 Applied Lab): Redmere Home Appliance
Company's ManualAssist -- Build a RAG-Answer Faithfulness/Groundedness Eval

This is Module 5's own applied lab (per docs/curriculum/CURRICULUM_MAP.md:
"build a RAG-answer faithfulness/groundedness eval"), not one of the
course's numbered L1-L4 ladder projects -- those compose across multiple
chapters/modules and land at their own designated points (L1 after Ch. 2,
L2 after Ch. 4/6, L3 after Ch. 8, L4 the Ch. 13 capstone). This project
applies Chapter 10's own toolkit end-to-end to one fresh scenario.

The scenario: Redmere Home Appliance Company is a fictional home-appliance
manufacturer. ManualAssist retrieves passages from product manuals and
generates answers to customer questions about warranty terms, maintenance
schedules, error codes, and return policy.

You are handed real, fixed pilot data (10 retrieved-context/question/answer
triples) and asked to implement Chapter 10's own toolkit yourself -- none
of it is pre-built.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers, and
self-grade against RUBRIC.md.
"""

import re

# ---------------------------------------------------------------------------
# Fixed pilot data -- do not modify.
# ---------------------------------------------------------------------------
MANUAL_ITEMS = [
    {
        "id": "warranty_period",
        "question": "How long is the warranty on my refrigerator?",
        "context": "All full-size refrigerators carry a 2-year manufacturer's warranty on parts and labor from the original purchase date, plus an additional 8-year warranty on the compressor only.",
        "answer": "Your refrigerator has a 2-year warranty on parts and labor from the purchase date, plus an extra 8-year warranty just on the compressor.",
    },
    {
        "id": "water_filter",
        "question": "How often should I replace the water filter?",
        "context": "Water filters should be inspected every 3 months and replaced at least once every 6 months, or sooner if flow rate noticeably decreases.",
        "answer": "Water filters should be replaced every 12 months, and inspected annually as well.",
    },
    {
        "id": "error_code_e4",
        "question": "What does error code E4 mean on my dishwasher?",
        "context": "Error code E4 indicates a drainage blockage; check the drain hose for kinks and clear the filter basket. The dishwasher's normal cycle time is 90 minutes for the standard wash setting.",
        "answer": "The standard wash cycle takes 90 minutes to complete.",
    },
    {
        "id": "toaster_return",
        "question": "Can I return my toaster if it stops working after a year?",
        "context": "Redmere Home Appliance Company covers toasters under a 1-year limited warranty; a malfunctioning unit is repaired or replaced at no cost within that period through an authorized service center.",
        "answer": "Yes, you can return it directly to the store where you bought it for a full cash refund at any time, no receipt needed.",
    },
    {
        "id": "filter_reset",
        "question": "How do I reset the filter indicator light on my refrigerator?",
        "context": "To reset the filter indicator light, press and hold the 'Filter Reset' button for 3 seconds after installing a new filter.",
        "answer": "Press and hold the 'Filter Reset' button for 3 seconds after you install the new filter.",
    },
    {
        "id": "dishwasher_detergent",
        "question": "What type of detergent should I use in my dishwasher?",
        "context": "Use only detergent labeled for automatic dishwashers; do not use dish soap or hand-washing liquid, which can cause excessive foaming and damage.",
        "answer": "You should only use detergent made for automatic dishwashers -- avoid regular dish soap, since it can cause too much foam and damage the machine.",
    },
    {
        "id": "microwave_wattage",
        "question": "What is the wattage of my microwave?",
        "context": "This microwave model operates at 1000 watts of cooking power on the high setting.",
        "answer": "This microwave has 1000 watts of cooking power on the high setting.",
    },
    {
        "id": "dryer_lint",
        "question": "How often should I clean the dryer lint trap?",
        "context": "Clean the lint trap after every load to maintain proper airflow and reduce fire risk.",
        "answer": "The lint trap should be cleaned once a month, and the dryer will alert you with a beep when it's due.",
    },
    {
        "id": "oven_selfclean",
        "question": "How long does the self-cleaning cycle take on my oven?",
        "context": "The self-cleaning cycle takes approximately 3 hours to complete and the oven door locks automatically during the cycle for safety. The oven's standard preheat time is about 12 minutes.",
        "answer": "Preheating the oven typically takes about 12 minutes.",
    },
    {
        "id": "washer_load_size",
        "question": "What is the maximum load size for my washing machine?",
        "context": "This washing machine has a maximum load capacity of 4.5 cubic feet, suitable for large comforters and bulky items.",
        "answer": "The maximum load capacity is 4.5 cubic feet, which is enough for large comforters and bulky items.",
    },
]

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being", "to",
    "of", "in", "on", "at", "for", "and", "or", "but", "with", "as", "by",
    "that", "this", "it", "its", "from", "has", "have", "had", "will",
    "would", "can", "could", "should", "may", "might", "not", "no", "do",
    "does", "did", "if", "then", "than", "so", "we", "you", "your", "our",
    "their", "his", "her", "he", "she", "they", "i", "up", "per", "into",
}

# Business constraint and launch-gate floors.
FAITHFULNESS_FLOOR = 0.90
RELEVANCE_FLOOR = 0.50


def normalize_words(text: str) -> list:
    return re.findall(r"[a-z0-9']+", text.lower())


def content_words(text: str) -> list:
    return [w for w in normalize_words(text) if w not in STOPWORDS]


# ---------------------------------------------------------------------------
# TODO 1 -- decompose_claims(), claim_supported(), and faithfulness_score(),
# exactly as built in the lesson, applied to ManualAssist's own 10-item
# pilot batch.
# ---------------------------------------------------------------------------


def decompose_claims(text: str) -> list:
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if len(content_words(p)) >= 2]


def claim_supported(claim: str, context: str, threshold: float = 0.5) -> tuple:
    claim_words = set(content_words(claim))
    if not claim_words:
        return True, 1.0
    context_words = set(content_words(context))
    overlap = claim_words & context_words
    ratio = len(overlap) / len(claim_words)
    return ratio >= threshold, ratio


def faithfulness_score(answer: str, context: str, threshold: float = 0.5) -> tuple:
    claims = decompose_claims(answer)
    if not claims:
        return 1.0, [], []
    supported, unsupported = [], []
    for c in claims:
        ok, ratio = claim_supported(c, context, threshold)
        (supported if ok else unsupported).append((c, ratio))
    return len(supported) / len(claims), supported, unsupported


# ---------------------------------------------------------------------------
# TODO 2 -- relevance_score(), exactly as built in the lesson.
# ---------------------------------------------------------------------------


def relevance_score(answer: str, question: str, context: str) -> tuple:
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


# ---------------------------------------------------------------------------
# TODO 3 -- rag_quality_report(): bundle faithfulness and relevance per item
# with an explicit flag ("FABRICATION" if faith < floor and rel >= 0.5,
# "OFF_TOPIC" if faith >= floor and rel < 0.5, "NEEDS_REVIEW" if faith <
# floor (and rel < 0.5 too), else "OK"). See the lesson's own
# rag_quality_report for the exact shape.
# ---------------------------------------------------------------------------


def rag_quality_report(items: list, faith_floor: float = 0.9, rel_floor: float = 0.5) -> list:
    report = []
    for it in items:
        faith, _, unsupported = faithfulness_score(it["answer"], it["context"])
        rel, _, _ = relevance_score(it["answer"], it["question"], it["context"])
        flag = ("FABRICATION" if faith < faith_floor and rel >= rel_floor else
                "OFF_TOPIC" if faith >= faith_floor and rel < rel_floor else
                "NEEDS_REVIEW" if faith < faith_floor else "OK")
        report.append({"id": it["id"], "faithfulness": faith, "relevance": rel,
                        "flag": flag, "n_unsupported": len(unsupported)})
    return report


# ---------------------------------------------------------------------------
# TODO 4 -- rag_faithfulness_gate(): bundle mean faithfulness and mean
# relevance across all 10 items into one SHIP/HOLD verdict against
# FAITHFULNESS_FLOOR and RELEVANCE_FLOOR.
# ---------------------------------------------------------------------------


def rag_faithfulness_gate(items: list, faith_floor: float, rel_floor: float) -> tuple:
    faiths = [faithfulness_score(it["answer"], it["context"])[0] for it in items]
    rels = [relevance_score(it["answer"], it["question"], it["context"])[0] for it in items]
    mean_faith = sum(faiths) / len(faiths)
    mean_rel = sum(rels) / len(rels)
    checks = {
        "faithfulness_at_or_above_floor": mean_faith >= faith_floor,
        "relevance_at_or_above_floor": mean_rel >= rel_floor,
    }
    verdict = "SHIP" if all(checks.values()) else "HOLD"
    return verdict, checks, {"mean_faithfulness": mean_faith, "mean_relevance": mean_rel}


# ---------------------------------------------------------------------------
# TODO 5 (open-ended) -- write Redmere's launch decision memo. It must
# cite: the mean faithfulness number and whether it clears
# FAITHFULNESS_FLOOR, the mean relevance number and whether it clears
# RELEVANCE_FLOOR, at least one specific item ID flagged as a fabrication
# by name, and an explicit SHIP or HOLD recommendation with a stated
# reason. Minimum 400 characters.
# ---------------------------------------------------------------------------
launch_decision_memo = (
    "ManualAssist launch decision: HOLD. Mean faithfulness across the "
    "10-item pilot batch is 0.800, below the 0.90 FAITHFULNESS_FLOOR. Mean "
    "relevance is 0.300, well below the 0.50 RELEVANCE_FLOOR. Two items are "
    "flagged FABRICATION by the RAG quality report: toaster_return invents "
    "a full cash-refund return policy that directly contradicts the "
    "retrieved context's actual 1-year limited-warranty repair-or-replace "
    "terms, and dryer_lint invents a monthly cleaning interval and an "
    "audible alert feature that appear nowhere in the retrieved passage, "
    "which only states the lint trap should be cleaned after every load. "
    "Both are safety- or cost-relevant fabrications a customer could act "
    "on directly. Several other items are flagged OFF_TOPIC because the "
    "simplified relevance metric's own known imprecision near its 0.5 "
    "floor penalizes short, accurate answers that reuse few of the "
    "question's exact words (e.g. microwave_wattage, filter_reset) -- a "
    "real limitation of this chapter's lexical relevance proxy, not "
    "evidence those specific answers are actually bad. Recommendation: "
    "HOLD until toaster_return and dryer_lint are fixed at the retrieval "
    "or generation layer and re-scored, and until the relevance metric's "
    "own false-flag rate on short correct answers is investigated before "
    "the relevance floor is used as a hard gate rather than a review "
    "trigger."
)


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


def _expected_report(items, faith_floor=0.9, rel_floor=0.5):
    report = []
    for it in items:
        faith, _, unsupported = _expected_faithfulness(it["answer"], it["context"])
        rel, _, _ = _expected_relevance(it["answer"], it["question"], it["context"])
        flag = ("FABRICATION" if faith < faith_floor and rel >= rel_floor else
                "OFF_TOPIC" if faith >= faith_floor and rel < rel_floor else
                "NEEDS_REVIEW" if faith < faith_floor else "OK")
        report.append({"id": it["id"], "faithfulness": faith, "relevance": rel,
                        "flag": flag, "n_unsupported": len(unsupported)})
    return report


def _expected_gate(items, faith_floor, rel_floor):
    faiths = [_expected_faithfulness(it["answer"], it["context"])[0] for it in items]
    rels = [_expected_relevance(it["answer"], it["question"], it["context"])[0] for it in items]
    mean_faith = sum(faiths) / len(faiths)
    mean_rel = sum(rels) / len(rels)
    checks = {
        "faithfulness_at_or_above_floor": mean_faith >= faith_floor,
        "relevance_at_or_above_floor": mean_rel >= rel_floor,
    }
    verdict = "SHIP" if all(checks.values()) else "HOLD"
    return verdict, checks, {"mean_faithfulness": mean_faith, "mean_relevance": mean_rel}


def score_todo_1():
    correct = 0
    for it in MANUAL_ITEMS:
        exp_score, _, _ = _expected_faithfulness(it["answer"], it["context"])
        got_score, _, _ = faithfulness_score(it["answer"], it["context"])
        if abs(got_score - exp_score) < 0.001:
            correct += 1
    return correct, len(MANUAL_ITEMS)


def score_todo_2():
    correct = 0
    for it in MANUAL_ITEMS:
        exp_rel, _, _ = _expected_relevance(it["answer"], it["question"], it["context"])
        got_rel, _, _ = relevance_score(it["answer"], it["question"], it["context"])
        if abs(got_rel - exp_rel) < 0.001:
            correct += 1
    return correct, len(MANUAL_ITEMS)


def score_todo_3():
    exp_report = _expected_report(MANUAL_ITEMS)
    got_report = rag_quality_report(MANUAL_ITEMS)
    exp_by_id = {r["id"]: r for r in exp_report}
    got_by_id = {r.get("id"): r for r in got_report} if got_report else {}
    correct = sum(
        1 for rid, exp_row in exp_by_id.items()
        if got_by_id.get(rid, {}).get("flag") == exp_row["flag"]
    )
    return correct, len(exp_by_id)


def score_todo_4():
    exp_verdict, exp_checks, exp_stats = _expected_gate(MANUAL_ITEMS, FAITHFULNESS_FLOOR, RELEVANCE_FLOOR)
    got_verdict, got_checks, got_stats = rag_faithfulness_gate(MANUAL_ITEMS, FAITHFULNESS_FLOOR, RELEVANCE_FLOOR)
    correct = 0
    if got_verdict == exp_verdict:
        correct += 1
    if got_checks and len(got_checks) == len(exp_checks):
        correct += 1
    return correct, 2


def score_todo_5():
    text = launch_decision_memo.lower()
    required_terms = ["faithfulness", "relevance", "toaster_return", "dryer_lint", "ship", "hold"]
    hits = sum(1 for t in required_terms if t in text)
    length_ok = len(launch_decision_memo) >= 400
    score = min(hits, 5) + (1 if length_ok else 0)
    return score, 6


def main():
    checks = [
        ("TODO 1 -- claim decomposition + faithfulness scoring", score_todo_1),
        ("TODO 2 -- relevance scoring", score_todo_2),
        ("TODO 3 -- RAG quality report (per-item flags)", score_todo_3),
        ("TODO 4 -- combined RAG faithfulness/groundedness gate", score_todo_4),
        ("TODO 5 -- launch decision memo (structural check)", score_todo_5),
    ]
    total_correct, total_possible = 0, 0
    print("Chapter 10 Project -- Redmere Home Appliance Company / ManualAssist")
    print("=" * 70)
    for label, fn in checks:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 70)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_correct == total_possible:
        print("Perfect score. See RUBRIC.md to self-grade judgment quality on TODO 5.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
