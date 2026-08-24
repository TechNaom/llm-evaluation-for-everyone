"""
Chapter 3 Practice Bank: Designing Golden Sets and Eval Datasets -- REFERENCE SOLUTION

Eight short, independent scenarios, each its own fictional system -- none
of them Hearthwick Senior Living Network/DischargeDraft, Cragmoor
Volunteer Fire Corps/BurnReport, or Wrenlow Community Health Clinic/
IntakeBrief again. Each scenario is a few sentences and one judgment
question. The point isn't depth on one system (that's what the exercises
did) -- it's speed and accuracy across many different systems, the way a
real golden-set review actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

RECIPE = {
    "G1": "Taxonomize the task's real input distribution (categories x difficulty) from real production data.",
    "G2": "Stratify sampling across the taxonomy with a floor for rare strata, not proportional-only or convenience sampling.",
    "G3": "Carve out a dedicated edge-case/adversarial stratum and confirm real coverage of each required category.",
    "G4": "Size each stratum defensibly against a minimum-detectable-gap floor, not \"more is better.\"",
    "G5": "Version the set, check for train/eval leakage, and re-audit for staleness over time.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Saltmarsh Fisheries Cooperative: a catch-report drafting
# tool's golden set was built entirely from summer-season reports, even
# though winter-season reports have a genuinely different species mix and
# fall under different regulations. Which recipe step does this violate?
# ---------------------------------------------------------------------------
# G1 -- the taxonomy itself never named "season" as a real axis of the
# task's input distribution, so the golden set was drawn from an
# incomplete population before sampling was ever the issue.
scenario_1_answer = "G1"

# ---------------------------------------------------------------------------
# Scenario 2 -- Ironvale Manufacturing Guild: a safety-incident-report
# drafter's team ran a proportional stratified draw, but the rarest
# incident type (chemical exposure, 3% of incidents) rounded down to zero
# examples with no minimum floor applied. Which recipe step does this
# violate?
# ---------------------------------------------------------------------------
# G2 -- the taxonomy correctly named the stratum, but a purely
# proportional allocation with no floor let a real, rare stratum round to
# zero -- exactly the gap a floor-plus-proportional allocation exists to
# prevent.
scenario_2_answer = "G2"

# ---------------------------------------------------------------------------
# Scenario 3 -- Nettlecombe Organic Farms Cooperative: a crop-inspection
# report drafter's team has a real taxonomy and a real stratified sample,
# but has never checked whether the golden set contains a single real
# example of a disputed inspection result or an incomplete field-data
# case. Which recipe step does this violate?
# ---------------------------------------------------------------------------
# G3 -- task-type stratification alone doesn't guarantee edge-case
# coverage within those types; a dedicated edge-case checklist is a
# separate, deliberate step.
scenario_3_answer = "G3"

# ---------------------------------------------------------------------------
# Scenario 4 -- Bramblewick Insurance Adjusters: a claims-summary
# drafter's golden set has 8 examples in its rarest stratum, against a
# calculated floor of 22 needed to reliably detect a real quality drop in
# that stratum. Which recipe step does this violate?
# ---------------------------------------------------------------------------
# G4 -- the stratum exists and has some coverage, but not enough to
# reliably detect a real regression at the size that matters.
scenario_4_answer = "G4"

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Redwing Pediatric Network: a team's fix for a
# golden set missing an entire visit-type stratum is to relabel a few
# existing well-visit examples as that missing type, without actually
# sourcing or writing any distinct real content for it. Does this
# actually close the coverage gap, or does a real gap remain? Answer
# "yes" if it's an adequate fix, "no" if a real gap remains.
# ---------------------------------------------------------------------------
# "no" -- relabeling existing routine content doesn't create real
# coverage of the missing case type; the golden set still has zero actual
# examples of what that stratum is supposed to represent, and any
# regression specific to it remains just as invisible as before.
scenario_5_answer = "no"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Cinderfell Ski Resort Patrol: two real, unequal
# gaps, only one fixable before the season opens: (a) the injury-report
# drafter's golden set has never been checked for leakage against the
# model's fine-tuning training set, or (b) the golden set's file-naming
# convention doesn't match the team's new folder structure. Which is the
# higher-priority fix? Answer "a" or "b".
# ---------------------------------------------------------------------------
# "a" -- an unchecked leakage risk can silently inflate the model's
# apparent accuracy right when the season's real injury patterns start
# testing it; a file-naming mismatch is cosmetic and has no bearing on
# whether the eval numbers can be trusted.
scenario_6_answer = "a"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Grayling River Conservancy: a team has
# budget for one investment in a water-quality-incident report drafter's
# evaluation process. Which of four candidates -- more compute for faster
# drafting, a coverage-gap audit comparing the golden set's composition
# against real incident-log shares, a prettier dashboard, or a bigger
# drafting model -- most directly checks whether a proposed golden set is
# actually representative? Answer with the option's letter: "a" (more
# compute), "b" (coverage-gap audit), "c" (prettier dashboard), or "d"
# (bigger model).
# ---------------------------------------------------------------------------
# "b" -- a coverage-gap audit directly answers "is this golden set
# representative"; the other three options don't touch representativeness
# at all.
scenario_7_answer = "b"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Larchmont School District: an
# absence-report drafter's golden set has no taxonomy behind it at all
# (built from a single semester's convenience sample), was sampled only
# from the most recent month's queue rather than any stratified draw, and
# nobody has ever checked whether the set's size could even detect a real
# regression. Name ALL THREE recipe steps most directly missing (as a
# list of three IDs, e.g. ["G1", "G2", "G3"]).
# ---------------------------------------------------------------------------
# G1 (no taxonomy of the real input distribution), G2 (a convenience
# sample, not a stratified draw), G4 (no per-stratum sizing check ever
# run).
scenario_8_answers = ["G1", "G2", "G4"]


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def score():
    results = []

    results.append(("Scenario 1 (Saltmarsh Fisheries Cooperative)", scenario_1_answer == "G1", 1))
    results.append(("Scenario 2 (Ironvale Manufacturing Guild)", scenario_2_answer == "G2", 1))
    results.append(("Scenario 3 (Nettlecombe Organic Farms Cooperative)", scenario_3_answer == "G3", 1))
    results.append(("Scenario 4 (Bramblewick Insurance Adjusters)", scenario_4_answer == "G4", 1))
    results.append(("Scenario 5 (Redwing Pediatric Network, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Cinderfell Ski Resort Patrol, judgment)", scenario_6_answer.strip().lower() == "a", 1))
    results.append(("Scenario 7 (Grayling River Conservancy)", scenario_7_answer.strip().lower() == "b", 1))

    s8_key = {"G1", "G2", "G4"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Larchmont School District)", s8_given == s8_key, 1))

    return results


def main():
    print("Chapter 3 Practice Bank -- Score Report (REFERENCE SOLUTION)")
    print("=" * 60)
    results = score()
    total_correct = 0
    total_possible = 0
    for label, correct, possible in results:
        total_correct += int(correct) * possible
        total_possible += possible
        mark = "PASS" if correct else "FAIL"
        print(f"{label}: {mark}")
    print("=" * 60)
    print(f"TOTAL: {total_correct}/{total_possible}")


if __name__ == "__main__":
    main()
