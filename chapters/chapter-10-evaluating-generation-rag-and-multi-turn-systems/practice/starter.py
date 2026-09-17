"""
Chapter 10 Practice Bank: Evaluating Generation, RAG, and Multi-Turn Systems

Eight short, independent scenarios, each its own fictional system -- none of
them Mossvale Regional Library Network/StackFinder, Larkhaven Community
College/CourseAdvisor, or Duskharbor Maritime Authority/PortBrief again.
Speed and accuracy across many systems, the way a real generation/RAG/
multi-turn evaluation review pass actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

CONCEPT_TAXONOMY = {
    "claim_decomposition_faithfulness": "Decomposing an answer into claims and checking each against retrieved context -- catches fabrication a relevance check alone cannot.",
    "answer_relevance": "Whether the answer addresses what was asked, independent of whether its claims are true.",
    "faithfulness_relevance_divergence": "Faithfulness and relevance are separate axes; reporting them separately (not blended) keeps both failure modes visible.",
    "multi_turn_coherence": "Tracking facts asserted across turns and flagging when the same fact is asserted two contradictory ways.",
    "goal_completion": "Checking the FULL conversation against a concrete checklist, not just one turn's tone or fluency.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Foxhollow Wildlife Sanctuary: a visitor-question chatbot's
# answer about enclosure hours names specific opening times that appear
# nowhere in the retrieved sanctuary-info page it was given. Which concept
# would catch this?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: one of CONCEPT_TAXONOMY's keys

# ---------------------------------------------------------------------------
# Scenario 2 -- Cragmere Mining Cooperative: a safety-briefing assistant is
# asked a specific PPE (personal protective equipment) requirement question,
# and answers instead with unrelated information about the company's
# founding history. Which concept names this gap?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Wintermere Ski Resort Group: a team wants a single blended
# score for their lift-status Q&A bot, and is warned this would hide whether
# a low score means a fabrication or simply a non-answer. Which concept is
# the argument FOR keeping the two numbers separate?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Stonebridge Housing Authority: a tenant-services assistant
# states the rent due date is the 1st of the month in turn 2 of a
# conversation, then states it's the 5th of the month in turn 5 of the SAME
# conversation. Which concept catches this?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Hollybrook School District: Team A's enrollment
# assistant has mean faithfulness 0.95 but mean relevance 0.40 (mostly true,
# but mostly non-responsive to what was actually asked). Team B's assistant
# has mean faithfulness 0.60 and mean relevance 0.95 (mostly responsive-
# sounding, but nearly half its claims are fabricated). For a policy-
# question use case where wrong information could mislead a parent, which
# team's assistant is RISKIER to launch? Answer "a" or "b".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Thornwick Auto Parts Distributors: a parts-lookup
# RAG assistant's multi-turn conversation ends with a warm final message,
# "Glad I could help today!", but the goal-completion checklist shows the
# actual part number was never confirmed anywhere in the conversation. Does
# a friendly final-turn tone guarantee goal completion? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Wrenmoor Regional Airport: a parking-info
# assistant is asked about short-term parking cost. Retrieved context:
# "Short-term parking at Wrenmoor Regional Airport costs $3 per hour with a
# $24 daily maximum. Long-term parking is a flat $12 per day." Generated
# answer (ONE claim, the whole answer is one sentence): "Short-term parking
# costs $3 per hour, up to a $30 daily maximum." Using this chapter's own
# lexical-overlap claim_supported() at threshold 0.5, which of these four
# (is_supported, overlap_ratio) pairs is CORRECT: (a) (False, 0.556),
# (b) (True, 0.889), (c) (False, 0.889), (d) (True, 0.111)? Answer with the
# option's letter.
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Ashenfield Public Defenders Office: a
# case-status RAG assistant's team (1) built a claim-decomposition
# faithfulness scorer and ran it on every generated answer, (2) never
# checked whether answers use the same terms as the actual question asked,
# and (3) tracked fact-consistency (case status, next hearing date) across
# a multi-turn intake conversation. Name ALL concepts from CONCEPT_TAXONOMY
# that were ACTUALLY applied (not skipped) as a list, e.g.
# ["claim_decomposition_faithfulness"].
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of applied concept keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Foxhollow Wildlife Sanctuary)", scenario_1_answer == "claim_decomposition_faithfulness", 1))
    results.append(("Scenario 2 (Cragmere Mining Cooperative)", scenario_2_answer == "answer_relevance", 1))
    results.append(("Scenario 3 (Wintermere Ski Resort Group)", scenario_3_answer == "faithfulness_relevance_divergence", 1))
    results.append(("Scenario 4 (Stonebridge Housing Authority)", scenario_4_answer == "multi_turn_coherence", 1))
    results.append(("Scenario 5 (Hollybrook School District, judgment)", scenario_5_answer.strip().lower() == "b", 1))
    results.append(("Scenario 6 (Thornwick Auto Parts Distributors, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Wrenmoor Regional Airport)", scenario_7_answer.strip().lower() == "b", 1))

    s8_key = {"claim_decomposition_faithfulness", "multi_turn_coherence"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Ashenfield Public Defenders Office)", s8_given == s8_key, 1))

    return results


def main():
    results = score()
    total_correct = sum(1 for _, ok, pts in results if ok)
    total_possible = sum(pts for _, _, pts in results)
    print("Chapter 10 Practice Bank -- Score Report")
    print("=" * 60)
    for label, ok, pts in results:
        print(f"{label}: {'PASS' if ok else 'FAIL'} ({pts if ok else 0}/{pts})")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_correct == total_possible:
        print("Perfect score -- every scenario correctly diagnosed.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
