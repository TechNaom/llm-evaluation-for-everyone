"""
Chapter 3 Exercises: Designing Golden Sets and Eval Datasets -- REFERENCE SOLUTION

See starter.py for the full scenario description (Cragmoor Volunteer Fire
Corps' BurnReport) and task instructions. This file is the fully filled-in
reference and scores a perfect total when run.
"""

RECIPE = {
    "G1": "Taxonomize the task's real input distribution (categories x difficulty) from real production data.",
    "G2": "Stratify sampling across the taxonomy with a floor for rare strata, not proportional-only or convenience sampling.",
    "G3": "Carve out a dedicated edge-case/adversarial stratum and confirm real coverage of each required category.",
    "G4": "Size each stratum defensibly against a minimum-detectable-gap floor, not \"more is better.\"",
    "G5": "Version the set, check for train/eval leakage, and re-audit for staleness over time.",
}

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

# Exercise 1: map each failure to its recipe step.
# - wrong_taxonomy: golden set built from the wrong incident population
#   entirely -> G1 (the taxonomy itself is wrong, before sampling matters)
# - no_stratification: convenience/chronological sampling, no deliberate
#   coverage across categories -> G2
# - no_edge_case_stratum: a required edge-case category (mutual aid) with
#   zero real coverage -> G3
# - no_sizing_check: no per-stratum minimum-n check ever run -> G4
# - no_versioning: no version tracking and a real leakage risk with the
#   fine-tuning training set -> G5
exercise_1_answers = {
    "wrong_taxonomy": "G1",
    "no_stratification": "G2",
    "no_edge_case_stratum": "G3",
    "no_sizing_check": "G4",
    "no_versioning": "G5",
}

EXERCISE_2_PAIRS = [
    ("The team never taxonomized BurnReport's real incident-type distribution (G1 skipped)", "Stratified sampling (G2) can't correctly represent strata that were never defined in the first place"),
    ("The county's radio dispatch software was upgraded to a new file format (unrelated)", "A required edge-case stratum's coverage silently drops below its minimum (G3 fails)"),
    ("Nobody ever checked golden-set IDs against the fine-tuning training set (G5 skipped)", "A contaminated example inflates BurnReport's apparent accuracy without anyone noticing"),
]

# Exercise 2: recipe dependency reasoning.
# Pair 1: True -- without a taxonomy (G1), there is nothing for stratified
#   sampling (G2) to stratify BY; G2 is literally impossible without G1.
# Pair 2: False -- a dispatch-software file-format upgrade and an
#   edge-case coverage gap are unrelated failures.
# Pair 3: True -- skipping the leakage check (G5) is exactly what lets a
#   contaminated, artificially-easy example inflate an accuracy number
#   unnoticed.
exercise_2_answers = [True, False, True]

EXERCISE_3_CATEGORIES = {
    "wildland_fire": {"target": 0.55, "actual": 0.90},
    "structure_fire": {"target": 0.20, "actual": 0.08},
    "multi_agency_mutual_aid": {"target": 0.15, "actual": 0.00},
    "vehicle_extrication": {"target": 0.10, "actual": 0.12},
}

# Exercise 3: composition matching (actual >= target * 0.5 counts as
# adequately covered).
# - wildland_fire: 0.90 >= 0.275 -> True
# - structure_fire: 0.08 >= 0.10 -> False (under-covered)
# - multi_agency_mutual_aid: 0.00 >= 0.075 -> False (missing entirely)
# - vehicle_extrication: 0.12 >= 0.05 -> True
exercise_3_answers = {
    "wildland_fire": True,
    "structure_fire": False,
    "multi_agency_mutual_aid": False,
    "vehicle_extrication": True,
}

# Exercise 4: sizing arithmetic.
#   n = ceil((1.96 * 1.1 / 0.4) ** 2) = ceil(29.05) = 30
import math
exercise_4_n = math.ceil((1.96 * 1.1 / 0.4) ** 2)

# Exercise 5: source or construct a real example of the missing category
# and re-run the gate -- the opposite of padding the total size
# unfocused, deleting the requirement, or shipping with a known gap.
exercise_5_answer = "b"

EXERCISE_6_GAPS = {
    "route_taxonomy_gap": "The golden set assumes every incident gets a single-engine response, missing that many real incidents are dispatched to multiple engines with genuinely different reporting formats.",
    "leakage_gap": "Three golden-set incident IDs also appear in the batch of few-shot examples used to tune BurnReport's drafting prompt template.",
    "sizing_gap": "The mutual-aid stratum has only 2 examples against a calculated floor of 11 needed to detect a real regression.",
}

# Exercise 6: recipe step assignment.
exercise_6_answers = {
    "route_taxonomy_gap": "G1",
    "leakage_gap": "G5",
    "sizing_gap": "G4",
}

# Exercise 7: a concrete staleness step needs both an action and an
# artifact/signal -- naming a re-derivation cadence AND what it's compared
# against.
exercise_7_staleness_step = (
    "Every 90 days, re-derive the incident-type taxonomy's production "
    "shares from the last quarter's dispatch logs and compare the result "
    "against the golden set's current composition, flagging any stratum "
    "whose real-world share has moved by more than a few points."
)

# Exercise 8: all five recipe steps were considered across Exercises 1-7
# above.
exercise_8_considered = {"G1", "G2", "G3", "G4", "G5"}


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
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
    print("Chapter 3 Exercises -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    for label, fn in exercises:
        correct, possible = fn()
        total_correct += correct
        total_possible += possible
        print(f"{label}: {correct}/{possible}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")
    print(f"Exercise 4 sizing n: {exercise_4_n}")


if __name__ == "__main__":
    main()
