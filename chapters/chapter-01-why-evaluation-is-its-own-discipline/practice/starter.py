"""
Chapter 1 Practice Bank: Why Evaluation Is Its Own Discipline

Eight short, independent scenarios, each its own fictional system --
none of them Corvasse Claims Group/ClaimBrief, Palmetto Utility
Co-op/OutageBrief, or Marrow Bay Transit/RouteBrief again. Each scenario
is a few sentences and one judgment question. The point isn't depth on
one system (that's what the exercises did) -- it's speed and accuracy
across many different systems, the way a real evaluation review
actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

CHECKLIST = {
    "Q1": "What does this metric actually compute?",
    "Q2": "What do I actually care about?",
    "Q3": "Are Q1 and Q2 the same thing?",
    "Q4": "Have I checked that on real examples, especially ones designed to break it?",
    "Q5": "Have I measured agreement with a human judgment numerically?",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Alderpoint Municipal Broadband: a customer-support-ticket
# summarizer is graded with a metric that penalizes any summary that uses
# different sentence structure than a reference, even when the facts are
# all correct. The team has never written down whether sentence-structure
# similarity is actually what they care about. Which checklist question
# explains this gap?
# ---------------------------------------------------------------------------
scenario_1_answer = ""  # TODO: "Q1".."Q5"

# ---------------------------------------------------------------------------
# Scenario 2 -- Millhaven Grain Co-op: a crop-report generator's team
# built a custom scoring function six months ago. Nobody currently on the
# team can explain exactly what it compares or how it weighs different
# kinds of mismatches -- only that "it gives a number." Which checklist
# question explains this gap?
# ---------------------------------------------------------------------------
scenario_2_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 3 -- Coldharbor Marine Salvage: an incident-report tool's eval
# dataset has 40 examples, all describing routine, error-free salvage jobs.
# None of them test whether the tool correctly flags a report that invents
# a detail not present in the source dive-log notes. Which checklist
# question explains this gap?
# ---------------------------------------------------------------------------
scenario_3_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 4 -- Duskfern Wildlife Rescue: a team reports that their new
# LLM judge "agreed with our vet techs 90% of the time" and treats that
# number, by itself, as proof the judge is trustworthy -- no chance-
# corrected statistic was ever computed. Which checklist question explains
# this gap?
# ---------------------------------------------------------------------------
scenario_4_answer = ""  # TODO

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Emberglass Ceramics Guild: a team's fix for an
# invalid metric is to keep using it, but only trust its score when it's
# very close to 0 or 1 ("the extremes are probably right even if the
# middle isn't"). Does this actually solve the underlying validity
# problem, or does a real gap remain? Answer "yes" if it's an adequate
# fix, "no" if a real gap remains.
# ---------------------------------------------------------------------------
scenario_5_answer = ""  # TODO: "yes" or "no"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Fenrow Aerial Surveying: two real, unequal gaps,
# only one fixable before next week's client demo: (a) the eval dataset has
# zero examples testing whether the report-generator invents a location
# coordinate not present in the source flight log, or (b) the eval
# dashboard's chart colors don't match the company's brand palette. Which
# is the higher-priority fix? Answer "a" or "b".
# ---------------------------------------------------------------------------
scenario_6_answer = ""  # TODO: "a" or "b"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Graywick Public Radio: a team has budget
# for one investment in their transcript-summarizer's evaluation process.
# Which of four candidates -- a bigger model, computing Cohen's kappa
# between their judge and a human sample, a faster transcription pipeline,
# or a redesigned dashboard UI -- most directly validates whether their
# current judge is trustworthy? Answer with the option's letter: "a"
# (bigger model), "b" (kappa computation), "c" (faster pipeline), or "d"
# (dashboard redesign).
# ---------------------------------------------------------------------------
scenario_7_answer = ""  # TODO: "a", "b", "c", or "d"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Frostgate Ski Patrol: an incident-log
# tool's team never named what quality property they cared about before
# choosing a metric, uses a dataset with no examples designed to catch a
# fabricated detail, and just switched to an LLM judge without ever
# comparing its scores to a human's. Name ALL THREE checklist questions
# most directly missing (as a list of three IDs, e.g. ["Q1", "Q2", "Q3"]).
# ---------------------------------------------------------------------------
scenario_8_answers = []  # TODO: list of three checklist IDs


# ===========================================================================
# Scoring harness -- do not need to edit anything below this line.
# ===========================================================================

def score():
    results = []

    results.append(("Scenario 1 (Alderpoint Municipal Broadband)", scenario_1_answer == "Q2", 1))
    results.append(("Scenario 2 (Millhaven Grain Co-op)", scenario_2_answer == "Q1", 1))
    results.append(("Scenario 3 (Coldharbor Marine Salvage)", scenario_3_answer == "Q4", 1))
    results.append(("Scenario 4 (Duskfern Wildlife Rescue)", scenario_4_answer == "Q5", 1))
    results.append(("Scenario 5 (Emberglass Ceramics Guild, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Fenrow Aerial Surveying, judgment)", scenario_6_answer.strip().lower() == "a", 1))
    results.append(("Scenario 7 (Graywick Public Radio)", scenario_7_answer.strip().lower() == "b", 1))

    s8_key = {"Q2", "Q4", "Q5"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Frostgate Ski Patrol)", s8_given == s8_key, 1))

    return results


def main():
    print("Chapter 1 Practice Bank -- Score Report")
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
    if total_possible and total_correct == total_possible:
        print("Perfect score -- every scenario correctly diagnosed.")
    else:
        print("Keep going -- fill in the remaining TODOs and re-run this file.")


if __name__ == "__main__":
    main()
