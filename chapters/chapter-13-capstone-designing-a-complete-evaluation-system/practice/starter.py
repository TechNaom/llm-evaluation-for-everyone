"""
Chapter 13 Practice Bank: Capstone -- Designing a Complete LLM Evaluation System

Eight short, independent scenarios, each its own fictional multi-surface
product -- none of them Corvane Digital Bank/CorvaneAssist, Thistlewick
Regional Utilities/UtilityAssist, or Fenbright Telehealth Network/
SymptomAssist again. Speed and accuracy across many systems, the way a
real evaluation-system architecture review pass actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

RECIPE_STEP_TAXONOMY = {
    "decompose_task_types": "Classifying each surface's own task shape before choosing anything else.",
    "golden_set_design": "Stratifying a golden set against a surface's OWN real traffic distribution, with a dedicated edge-case stratum.",
    "metric_validity": "Confirming a metric is the right FAMILY for the task shape, validated against human judgment, and checked for gameability.",
    "human_baseline": "A calibrated rubric and a chance-corrected agreement statistic between human raters.",
    "judge_validation_bias": "Validating an LLM judge's correlation against human gold labels, then checking known bias patterns.",
    "statistical_rigor": "A sample-size-justified confidence interval, and a significance test before preferring one candidate over another.",
    "task_type_metric": "Each surface's own task-type-specific metric (groundedness for RAG, trajectory match for agents).",
    "infrastructure": "Dataset versioning, a run registry, drift detection, and a regression gate.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Wrenhollow Municipal Water Authority: a new billing-dispute
# surface is being scoped, but nobody has yet decided whether it retrieves
# context, calls tools, or picks from a closed label set -- the team is
# already drafting a metric. Which recipe step names this gap?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: one of RECIPE_STEP_TAXONOMY's keys

# ---------------------------------------------------------------------------
# Scenario 2 -- Duskharrow Freight Cooperative: DispatchReply (RAG) and
# RouteAgent (tool-use) share one golden set built entirely from
# DispatchReply's own traffic, so RouteAgent's own edge cases are barely
# represented. Which recipe step names this gap?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Palegrove Behavioral Health Network: a judge correlates at
# r = 0.88 with human ratings, but nobody has ever run a position-swap
# check or a length-penalty probe against it. Which recipe step names this
# gap?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Marrowvale Agricultural Extension: a revised prompt looks
# 10 points better on a 15-item sample, and the team ships it the same
# afternoon with no significance test run. Which recipe step names this
# gap?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Brindlefen Veterinary Alliance: Team A built a
# strong groundedness metric for its RAG surface and a strong trajectory
# metric for its agent surface, but never checked either metric's own
# validity against human judgment. Team B validated a single shared
# similarity metric against human judgment carefully, but applied it
# uniformly across both a RAG and an agent surface. Based on this chapter's
# own recipe (task-type-appropriate metric family AND validation both
# matter), is EITHER team's evaluation system complete? Answer "yes" or
# "no".
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Grayfen Regional Transit Cooperative: a team
# reports a single mean score with no confidence interval and no sample-
# size justification, but the score comes from a genuinely large batch of
# 500 items. Does batch size ALONE make the missing confidence interval a
# non-issue? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Ashveil Historical Archive Trust: a
# baseline groundedness mean is 0.90. A candidate run scores 0.72. Using
# this chapter's own groundedness-gate rule (flag if any item's score
# falls below 0.90), would a candidate BATCH MEAN of 0.72 alone be enough
# to say EVERY item failed the per-item 0.90 gate? Answer "yes" or "no".
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Vespera Regional Broadcasting Network: a
# team (1) decomposed its two surfaces into RAG and agent/tool-use, (2)
# built per-surface stratified golden sets, and (3) never built a human
# baseline, judge validation, statistical rigor check, task-type metric, or
# infrastructure. Name ALL recipe steps from RECIPE_STEP_TAXONOMY that were
# ACTUALLY applied (not skipped) as a list, e.g. ["decompose_task_types"].
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of applied recipe-step keys


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []
    results.append(("Scenario 1 (Wrenhollow Municipal Water Authority)", scenario_1_answer == "decompose_task_types", 1))
    results.append(("Scenario 2 (Duskharrow Freight Cooperative)", scenario_2_answer == "golden_set_design", 1))
    results.append(("Scenario 3 (Palegrove Behavioral Health Network)", scenario_3_answer == "judge_validation_bias", 1))
    results.append(("Scenario 4 (Marrowvale Agricultural Extension)", scenario_4_answer == "statistical_rigor", 1))
    results.append(("Scenario 5 (Brindlefen Veterinary Alliance, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Grayfen Regional Transit Cooperative, judgment)", scenario_6_answer.strip().lower() == "no", 1))
    results.append(("Scenario 7 (Ashveil Historical Archive Trust)", scenario_7_answer.strip().lower() == "no", 1))

    s8_key = {"decompose_task_types", "golden_set_design"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Vespera Regional Broadcasting Network)", s8_given == s8_key, 1))

    return results


def main():
    results = score()
    total_correct = sum(1 for _, ok, pts in results if ok)
    total_possible = sum(pts for _, _, pts in results)
    print("Chapter 13 Practice Bank -- Score Report")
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
