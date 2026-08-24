"""
Chapter 3 Exercises: Designing Golden Sets and Eval Datasets

Scenario for these exercises (deliberately different from the lesson's
Hearthwick Senior Living Network/DischargeDraft hook, so you apply the
recipe fresh, not just recall the lesson's answers):

    Cragmoor Volunteer Fire Corps is a fictional volunteer wildland-fire
    department. After every incident, a battalion chief files a report
    drafted from radio dispatch logs with the state fire marshal.
    BurnReport is an LLM tool that drafts that report automatically, for
    the chief to review and sign off on.

Fill in every TODO below, then run this file:

    python3 starter.py

to see your score. Compare against solution.py for reference answers.
"""

RECIPE = {
    "G1": "Taxonomize the task's real input distribution (categories x difficulty) from real production data.",
    "G2": "Stratify sampling across the taxonomy with a floor for rare strata, not proportional-only or convenience sampling.",
    "G3": "Carve out a dedicated edge-case/adversarial stratum and confirm real coverage of each required category.",
    "G4": "Size each stratum defensibly against a minimum-detectable-gap floor, not \"more is better.\"",
    "G5": "Version the set, check for train/eval leakage, and re-audit for staleness over time.",
}

# ---------------------------------------------------------------------------
# Exercise 1 -- Map five BurnReport golden-set failures to the single
# Recipe step (G1-G5) that best explains each one.
# ---------------------------------------------------------------------------
EXERCISE_1_FAILURES = {
    "wrong_taxonomy": (
        "BurnReport's golden set was built entirely from structure-fire "
        "call logs, even though BurnReport's actual job is drafting "
        "reports for wildland-fire incidents, which have a genuinely "
        "different reporting structure."
    ),
    "no_stratification": (
        "The team grabbed the twenty most recent reports in chronological "
        "order to build the golden set, rather than sampling deliberately "
        "across incident types."
    ),
    "no_edge_case_stratum": (
        "The golden set has never once included a multi-agency mutual-aid "
        "incident, which has genuinely different reporting requirements "
        "than a single-department response."
    ),
    "no_sizing_check": (
        "The team picked a golden-set size because it 'felt like enough' "
        "-- nobody checked whether any individual stratum actually had "
        "enough examples to detect a real quality regression."
    ),
    "no_versioning": (
        "Nobody tracks which version of the golden set produced which "
        "score, and some of the same incidents used to build the golden "
        "set may also have been used to fine-tune BurnReport's drafting "
        "prompt."
    ),
}

# TODO 1: fill in the Recipe step ID (e.g. "G1") that best explains each
# failure above.
exercise_1_answers = {
    "wrong_taxonomy": "",       # TODO
    "no_stratification": "",    # TODO
    "no_edge_case_stratum": "", # TODO
    "no_sizing_check": "",      # TODO
    "no_versioning": "",        # TODO
}

# ---------------------------------------------------------------------------
# Exercise 2 -- Recipe dependency. For each pair below, decide whether the
# FIRST condition would make the SECOND outcome more likely (True) or the
# two are independent (False).
# ---------------------------------------------------------------------------
EXERCISE_2_PAIRS = [
    ("The team never taxonomized BurnReport's real incident-type distribution (G1 skipped)", "Stratified sampling (G2) can't correctly represent strata that were never defined in the first place"),
    ("The county's radio dispatch software was upgraded to a new file format (unrelated)", "A required edge-case stratum's coverage silently drops below its minimum (G3 fails)"),
    ("Nobody ever checked golden-set IDs against the fine-tuning training set (G5 skipped)", "A contaminated example inflates BurnReport's apparent accuracy without anyone noticing"),
]

# TODO 2: fill in True/False for each pair above, in order.
exercise_2_answers = [
    None,  # TODO -- no taxonomy (G1) and stratification being impossible (G2)
    None,  # TODO -- an unrelated software upgrade and an edge-case coverage gap
    None,  # TODO -- no leakage check (G5) and an unnoticed contaminated example
]

# ---------------------------------------------------------------------------
# Exercise 3 (production-gear: composition matching) -- For each BurnReport
# incident category below, the golden set's ACTUAL share is given next to
# the real production TARGET share. Decide whether the category is
# adequately covered (True, actual share is at least half the target
# share) or under-covered (False).
# ---------------------------------------------------------------------------
EXERCISE_3_CATEGORIES = {
    "wildland_fire": {"target": 0.55, "actual": 0.90},
    "structure_fire": {"target": 0.20, "actual": 0.08},
    "multi_agency_mutual_aid": {"target": 0.15, "actual": 0.00},
    "vehicle_extrication": {"target": 0.10, "actual": 0.12},
}

# TODO 3: fill in True/False for each category above.
exercise_3_answers = {
    "wildland_fire": None,             # TODO
    "structure_fire": None,            # TODO
    "multi_agency_mutual_aid": None,   # TODO
    "vehicle_extrication": None,       # TODO
}

# ---------------------------------------------------------------------------
# Exercise 4 (production-gear: sizing arithmetic) -- Using the same
# rule-of-thumb formula from the lesson:
#   n = ceil((z * score_std_dev / min_detectable_gap) ** 2)
# with z = 1.96, compute the recommended minimum n for a stratum where
# score_std_dev = 1.1 and min_detectable_gap = 0.4.
# ---------------------------------------------------------------------------
exercise_4_n = None  # TODO: int

# ---------------------------------------------------------------------------
# Exercise 5 (production-gear: first fix) -- BurnReport's golden set just
# failed the edge-case-coverage gate: it has zero real examples of the
# multi_agency_mutual_aid category. Pick the ONE next step below that is
# the most appropriate first fix (write the option's key, e.g. "b").
#   a. Increase the total golden-set size across the board without
#      targeting any specific stratum.
#   b. Deliberately source or construct at least one real
#      multi_agency_mutual_aid example and add it before re-running the
#      gate.
#   c. Remove multi_agency_mutual_aid from the required taxonomy since
#      it's rare.
#   d. Ship the current golden set and note the gap in a comment for
#      later.
# ---------------------------------------------------------------------------
exercise_5_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Exercise 6 (production-gear: recipe step assignment) -- For each of the
# three fresh gaps below, name the recipe step (G1-G5) most directly
# missing.
# ---------------------------------------------------------------------------
EXERCISE_6_GAPS = {
    "route_taxonomy_gap": "The golden set assumes every incident gets a single-engine response, missing that many real incidents are dispatched to multiple engines with genuinely different reporting formats.",
    "leakage_gap": "Three golden-set incident IDs also appear in the batch of few-shot examples used to tune BurnReport's drafting prompt template.",
    "sizing_gap": "The mutual-aid stratum has only 2 examples against a calculated floor of 11 needed to detect a real regression.",
}

# TODO 6: fill in the recipe step ID for each gap above.
exercise_6_answers = {
    "route_taxonomy_gap": "",  # TODO
    "leakage_gap": "",         # TODO
    "sizing_gap": "",          # TODO
}

# ---------------------------------------------------------------------------
# Exercise 7 (production-gear: concrete staleness action) -- Name ONE
# concrete step Cragmoor's team could take to keep BurnReport's golden set
# from silently going stale over time. Must name both a concrete ACTION
# and a concrete ARTIFACT/SIGNAL to pass (e.g. "re-derive X from Y and
# compare against Z").
# ---------------------------------------------------------------------------
exercise_7_staleness_step = ""  # TODO: one concrete sentence

# ---------------------------------------------------------------------------
# Exercise 8 (production-gear: completeness gate) -- Before trusting a
# golden set with a real regression-detection decision, confirm every one
# of the 5 Recipe steps was at least considered. Fill in
# exercise_8_considered with all 5 "G1".."G5" IDs you considered while
# working through Exercises 1-7 above.
# ---------------------------------------------------------------------------
exercise_8_considered = set()  # TODO: add all 5 "G1".."G5" IDs


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score_exercise_1():
    key = {
        "wrong_taxonomy": "G1",
        "no_stratification": "G2",
        "no_edge_case_stratum": "G3",
        "no_sizing_check": "G4",
        "no_versioning": "G5",
    }
    correct = sum(1 for k, v in key.items() if exercise_1_answers.get(k) == v)
    return correct, len(key)


def score_exercise_2():
    key = [True, False, True]
    correct = sum(
        1 for i, v in enumerate(key)
        if i < len(exercise_2_answers) and exercise_2_answers[i] is v
    )
    return correct, len(key)


def score_exercise_3():
    key = {}
    for cat, vals in EXERCISE_3_CATEGORIES.items():
        key[cat] = vals["actual"] >= vals["target"] * 0.5
    correct = sum(1 for k, v in key.items() if exercise_3_answers.get(k) is v)
    return correct, len(key)


def score_exercise_4():
    import math
    expected = math.ceil((1.96 * 1.1 / 0.4) ** 2)
    correct = 1 if exercise_4_n == expected else 0
    return correct, 1


def score_exercise_5():
    correct = 1 if exercise_5_answer.strip().lower() == "b" else 0
    return correct, 1


def score_exercise_6():
    key = {
        "route_taxonomy_gap": "G1",
        "leakage_gap": "G5",
        "sizing_gap": "G4",
    }
    correct = sum(1 for k, v in key.items() if exercise_6_answers.get(k) == v)
    return correct, len(key)


def score_exercise_7():
    text = exercise_7_staleness_step.lower()
    action_words = ["re-derive", "reconcile", "recompute", "compare", "audit", "check", "review", "recheck", "re-check"]
    artifact_words = ["taxonomy", "production", "traffic", "log", "share", "distribution", "composition", "version", "hash"]
    has_action = any(w in text for w in action_words)
    has_artifact = any(w in text for w in artifact_words)
    correct = int(has_action) + int(has_artifact)
    return correct, 2


def score_exercise_8():
    all_five = set(RECIPE.keys())
    correct = len(all_five & exercise_8_considered)
    return correct, len(all_five)


def main():
    exercises = [
        ("Exercise 1 -- map failures to recipe steps", score_exercise_1),
        ("Exercise 2 -- recipe dependency reasoning", score_exercise_2),
        ("Exercise 3 -- composition matching", score_exercise_3),
        ("Exercise 4 -- sizing arithmetic", score_exercise_4),
        ("Exercise 5 -- choosing the right first fix", score_exercise_5),
        ("Exercise 6 -- recipe step assignment", score_exercise_6),
        ("Exercise 7 -- concrete staleness action", score_exercise_7),
        ("Exercise 8 -- full-recipe completeness check", score_exercise_8),
    ]

    total_correct = 0
    total_possible = 0
    print("Chapter 3 Exercises -- Score Report")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every gap correctly mapped to the recipe.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
