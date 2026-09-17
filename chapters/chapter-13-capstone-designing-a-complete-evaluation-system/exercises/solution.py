"""
Chapter 13 Exercises: Capstone -- Designing a Complete LLM Evaluation System

Scenario for these exercises (deliberately different from the lesson's
Corvane Digital Bank / CorvaneAssist hook, so you apply the composed
recipe fresh, not just recall the lesson's answers):

    Thistlewick Regional Utilities is a fictional regional gas-and-electric
    utility running UtilityAssist, a customer-support product with two
    surfaces: BillingReply (a generation/RAG surface answering billing
    policy questions by retrieving from a rate-schedule knowledge base) and
    OutageAgent (an agent/tool-use surface that files outage reports and
    schedules service-restoration callbacks via internal tools). Neither
    surface has ever been evaluated against this course's own composed
    Evaluation System Design Recipe.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

import math

RECIPE_STEP_TAXONOMY = {
    "decompose_task_types": "Classifying each surface's own task shape (RAG, agent/tool-use, classification) before choosing anything else.",
    "golden_set_design": "Stratifying a golden set against a surface's OWN real traffic distribution, with a dedicated edge-case stratum.",
    "metric_validity": "Confirming a metric is the right FAMILY for the task shape, validated against human judgment, and checked for gameability.",
    "human_baseline": "A calibrated rubric and a chance-corrected agreement statistic (kappa) between human raters.",
    "judge_validation_bias": "Validating an LLM judge's correlation against human gold labels, then checking it against known bias patterns (position, verbosity, self-preference, leniency drift).",
    "statistical_rigor": "A sample-size-justified confidence interval on a current score, and a significance test before preferring one candidate over another.",
    "task_type_metric": "Each surface's own task-type-specific metric (e.g. groundedness for RAG, trajectory match for agents).",
    "infrastructure": "Dataset versioning, a run registry, drift detection, and a regression gate that keep every step above trustworthy over time.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five UtilityAssist situations to the single recipe step
# (from RECIPE_STEP_TAXONOMY's keys) that best explains each one.
# ---------------------------------------------------------------------------
EXERCISE_1_SITUATIONS = {
    "no_task_shape_named": (
        "A new UtilityAssist surface, MeterReader, is being built, but "
        "nobody has decided whether it's a RAG surface, an agent surface, "
        "or a closed-label classifier -- the team jumped straight to "
        "picking a metric."
    ),
    "one_shared_dataset_two_surfaces": (
        "BillingReply and OutageAgent share ONE golden set built from "
        "BillingReply's own traffic distribution, so OutageAgent's "
        "multi-step-action and should-refuse cases are barely represented."
    ),
    "judge_never_checked_for_verbosity": (
        "BillingReply's judge correlates well with human ratings, but "
        "nobody has ever run a length-penalty probe to check whether it "
        "systematically favors longer answers."
    ),
    "raw_gap_shipped_without_a_test": (
        "OutageAgent's revised prompt looks 12 points better on a small "
        "sample, and the team shipped it the same day without running any "
        "significance test."
    ),
    "silent_golden_set_edit": (
        "Someone hand-edited two BillingReply golden-set items last month "
        "to fix outdated rate figures, with no version bump and no "
        "announcement to the rest of the team."
    ),
}

# TODO 1: fill in the recipe-step key for each situation above.
exercise_1_answers = {
    "no_task_shape_named": "decompose_task_types",
    "one_shared_dataset_two_surfaces": "golden_set_design",
    "judge_never_checked_for_verbosity": "judge_validation_bias",
    "raw_gap_shipped_without_a_test": "statistical_rigor",
    "silent_golden_set_edit": "infrastructure",
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Mechanism-to-step matching. For each mechanism description
# below, name the recipe step (from RECIPE_STEP_TAXONOMY's keys) it belongs
# to.
# ---------------------------------------------------------------------------
EXERCISE_2_MECHANISMS = {
    "stratified_floor_plan": "Allocate golden-set items per stratum using a minimum floor, not proportional-only sampling.",
    "cohen_kappa_two_raters": "Compute a chance-corrected agreement statistic between two calibrated human raters.",
    "pearson_r_judge_vs_human": "Compute the correlation between an LLM judge's scores and human gold-label scores.",
    "paired_permutation_test": "Test whether a candidate prompt's scores are significantly better than a baseline's, using paired resampling.",
    "content_hash_snapshot": "Hash every golden-set item into one version fingerprint so a silent edit is detectable.",
}

# TODO 2: fill in the recipe-step key each mechanism above most directly
# belongs to.
exercise_2_answers = {
    "stratified_floor_plan": "golden_set_design",
    "cohen_kappa_two_raters": "human_baseline",
    "pearson_r_judge_vs_human": "judge_validation_bias",
    "paired_permutation_test": "statistical_rigor",
    "content_hash_snapshot": "infrastructure",
}

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: task-type decomposition) -- implement
# classify_surface() for four UtilityAssist-family surface specs.
# ---------------------------------------------------------------------------
SURFACE_SPECS = {
    "BillingReply": {"retrieves_context": True, "calls_tools": False, "closed_label_set": False},
    "OutageAgent": {"retrieves_context": False, "calls_tools": True, "closed_label_set": False},
    "PlanTierSorter": {"retrieves_context": False, "calls_tools": False, "closed_label_set": True},
    "MeterReader": {"retrieves_context": False, "calls_tools": False, "closed_label_set": False},
}


def classify_surface(surface_spec: dict) -> str:
    """TODO 3: return one of the four exact strings below, based on spec
    flags, checking calls_tools first, then retrieves_context, then
    closed_label_set, else the fourth string:
      "agent/tool-use"
      "generation/RAG"
      "classification/extraction"
      "unclassified"
    """
    if surface_spec.get("calls_tools"):
        return "agent/tool-use"
    if surface_spec.get("retrieves_context"):
        return "generation/RAG"
    if surface_spec.get("closed_label_set"):
        return "classification/extraction"
    return "unclassified"


exercise_3_classifications = {
    name: classify_surface(spec) for name, spec in SURFACE_SPECS.items()
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: RAG task-type metric) -- implement
# groundedness_score() for three BillingReply items.
# ---------------------------------------------------------------------------
BILLING_ITEMS = [
    {"id": "br-01", "answer_facts": {"tier1_rate_0.11", "tier2_rate_0.15"},
     "retrieved_facts": {"tier1_rate_0.11", "tier2_rate_0.15", "budget_billing_available"}},
    {"id": "br-02", "answer_facts": {"budget_billing_available", "late_fee_waived_first_time"},
     "retrieved_facts": {"budget_billing_available"}},
    {"id": "br-03", "answer_facts": set(),
     "retrieved_facts": {"tier1_rate_0.11"}},
]


def groundedness_score(answer_facts: set, retrieved_facts: set) -> float:
    """TODO 4: return the fraction of answer_facts that are present in
    retrieved_facts. An empty answer_facts set is fully grounded (1.0) --
    it makes no claims to check."""
    if not answer_facts:
        return 1.0
    supported = sum(1 for f in answer_facts if f in retrieved_facts)
    return supported / len(answer_facts)


exercise_4_scores = {
    item["id"]: groundedness_score(item["answer_facts"], item["retrieved_facts"])
    for item in BILLING_ITEMS
}

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: agent task-type metric) -- implement
# tool_selection_accuracy() for three OutageAgent trajectories.
# ---------------------------------------------------------------------------
OUTAGE_TRAJECTORIES = [
    {"id": "oa-01", "expected": [("verify_address", {}), ("file_outage_report", {"addr": "12-Elm"})],
     "actual": [("verify_address", {}), ("file_outage_report", {"addr": "12-Elm"})]},
    {"id": "oa-02", "expected": [("verify_address", {}), ("file_outage_report", {"addr": "9-Birch"})],
     "actual": [("verify_address", {}), ("schedule_callback", {"addr": "9-Birch"})]},
    {"id": "oa-03", "expected": [("verify_address", {}), ("schedule_callback", {"addr": "3-Pine"})],
     "actual": [("verify_address", {}), ("schedule_callback", {"addr": "3-Pine"})]},
]


def tool_selection_accuracy(expected_calls: list, actual_calls: list) -> float:
    """TODO 5: return the fraction of positions where expected_calls[i][0]
    (the tool name) equals actual_calls[i][0], over max(len(expected_calls),
    len(actual_calls)) total positions. Compare only the TOOL NAME, not the
    full call (arguments may legitimately differ)."""
    n = max(len(expected_calls), len(actual_calls))
    correct = sum(1 for e, a in zip(expected_calls, actual_calls) if e[0] == a[0])
    return correct / n


exercise_5_scores = {
    t["id"]: tool_selection_accuracy(t["expected"], t["actual"]) for t in OUTAGE_TRAJECTORIES
}

# ---------------------------------------------------------------------------
# Exercise 6 -- Concept-to-gap full mapping. Fill in the RECIPE_STEP_TAXONOMY
# key that is the SINGLE best-fit step for each of the three fresh gaps.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "no_drift_check_ever_run": "UtilityAssist's score distribution may have shifted over the last quarter, but nobody has ever computed a PSI or any other drift check to find out.",
    "no_edge_case_stratum": "OutageAgent's golden set has zero items in a dedicated 'should_refuse' stratum, even though the real traffic distribution includes ambiguous-authorization requests.",
    "judge_score_trusted_with_no_ci": "BillingReply's current mean score is reported as a single number with no confidence interval, no matter how few pilot items it was computed from.",
}

# TODO 6: fill in the recipe-step key for each gap above.
exercise_6_answers = {
    "no_drift_check_ever_run": "infrastructure",
    "no_edge_case_stratum": "golden_set_design",
    "judge_score_trusted_with_no_ci": "statistical_rigor",
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete action) -- Name ONE concrete action
# Thistlewick's team should take before trusting a combined "UtilityAssist
# is ready to ship" verdict. Must name both a concrete ACTION (a specific
# check to run) and a concrete surface/metric it applies to.
# ---------------------------------------------------------------------------
exercise_7_action = (
    "Run a paired significance test on OutageAgent's tool_selection_accuracy "
    "scores before trusting either candidate over the other, and compute a "
    "content-hash version diff on BillingReply's golden set before assuming "
    "it stayed unchanged since last quarter."
)

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting a
# reported "UtilityAssist's evaluation system is complete" claim, confirm
# every recipe step was at least considered. Fill in exercise_8_considered
# with all 8 RECIPE_STEP_TAXONOMY keys you considered while working through
# Exercises 1-7.
# ---------------------------------------------------------------------------
exercise_8_considered = {
    "decompose_task_types", "golden_set_design", "metric_validity",
    "human_baseline", "judge_validation_bias", "statistical_rigor",
    "task_type_metric", "infrastructure",
}


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def _expected_classify(spec):
    if spec.get("calls_tools"):
        return "agent/tool-use"
    if spec.get("retrieves_context"):
        return "generation/RAG"
    if spec.get("closed_label_set"):
        return "classification/extraction"
    return "unclassified"


def _expected_groundedness(answer_facts, retrieved_facts):
    if not answer_facts:
        return 1.0
    supported = sum(1 for f in answer_facts if f in retrieved_facts)
    return supported / len(answer_facts)


def _expected_tool_acc(expected_calls, actual_calls):
    n = max(len(expected_calls), len(actual_calls))
    correct = sum(1 for e, a in zip(expected_calls, actual_calls) if e[0] == a[0])
    return correct / n


def score_exercise_1():
    key = {
        "no_task_shape_named": "decompose_task_types",
        "one_shared_dataset_two_surfaces": "golden_set_design",
        "judge_never_checked_for_verbosity": "judge_validation_bias",
        "raw_gap_shipped_without_a_test": "statistical_rigor",
        "silent_golden_set_edit": "infrastructure",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = {
        "stratified_floor_plan": "golden_set_design",
        "cohen_kappa_two_raters": "human_baseline",
        "pearson_r_judge_vs_human": "judge_validation_bias",
        "paired_permutation_test": "statistical_rigor",
        "content_hash_snapshot": "infrastructure",
    }
    correct = sum(1 for k, v in key.items() if exercise_2_answers.get(k) == v)
    return correct, len(key)


def score_exercise_3():
    correct = 0
    for name, spec in SURFACE_SPECS.items():
        if exercise_3_classifications.get(name) == _expected_classify(spec):
            correct += 1
    return correct, len(SURFACE_SPECS)


def score_exercise_4():
    correct = 0
    for item in BILLING_ITEMS:
        expected = _expected_groundedness(item["answer_facts"], item["retrieved_facts"])
        got = exercise_4_scores.get(item["id"])
        if got is not None and abs(got - expected) < 1e-9:
            correct += 1
    return correct, len(BILLING_ITEMS)


def score_exercise_5():
    correct = 0
    for t in OUTAGE_TRAJECTORIES:
        expected = _expected_tool_acc(t["expected"], t["actual"])
        got = exercise_5_scores.get(t["id"])
        if got is not None and abs(got - expected) < 1e-9:
            correct += 1
    return correct, len(OUTAGE_TRAJECTORIES)


def score_exercise_6():
    key = {
        "no_drift_check_ever_run": "infrastructure",
        "no_edge_case_stratum": "golden_set_design",
        "judge_score_trusted_with_no_ci": "statistical_rigor",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_action.lower()
    action_words = ["stratif", "kappa", "correlat", "bias", "significance", "p-value",
                     "p value", "groundedness", "trajectory", "hash", "version", "drift", "psi"]
    surface_words = ["billingreply", "outageagent", "surface", "rag", "agent", "tool"]
    has_action = any(w in text for w in action_words)
    has_surface = any(w in text for w in surface_words)
    return int(has_action) + int(has_surface), 2


def score_exercise_8():
    all_eight = set(RECIPE_STEP_TAXONOMY.keys())
    correct = len(all_eight & exercise_8_considered)
    return correct, len(all_eight)


def main():
    exercises = [
        ("Exercise 1 -- map situations to recipe steps", score_exercise_1),
        ("Exercise 2 -- mechanism-to-step matching", score_exercise_2),
        ("Exercise 3 -- task-type decomposition", score_exercise_3),
        ("Exercise 4 -- RAG groundedness metric", score_exercise_4),
        ("Exercise 5 -- agent trajectory metric", score_exercise_5),
        ("Exercise 6 -- concept-to-gap full mapping", score_exercise_6),
        ("Exercise 7 -- concrete readiness-gate action", score_exercise_7),
        ("Exercise 8 -- full-taxonomy completeness check", score_exercise_8),
    ]
    total_correct = 0
    total_possible = 0
    print("Chapter 13 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every step of the recipe correctly applied.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
