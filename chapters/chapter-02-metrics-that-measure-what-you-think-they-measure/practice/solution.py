"""
Chapter 2 Practice Bank: Metrics That Measure What You Think They Measure -- REFERENCE SOLUTION

Eight short, independent scenarios, each its own fictional system -- none
of them Vellichor Publishing House/BlurbCraft, Talus Peak Search and
Rescue/IncidentDraft, or Petrel Bay Harbor Authority/BerthLog again. Each
scenario is a few sentences and one judgment question. The point isn't
depth on one system (that's what the exercises did) -- it's speed and
accuracy across many different systems, the way a real evaluation review
actually feels.

Fill in every TODO, then run:

    python3 starter.py

to see your score.
"""

RECIPE = {
    "S1": "Match the metric family to the task's shape.",
    "S2": "Get a small set of real outputs with real human quality judgments.",
    "S3": "Compute a real correlation between the metric's scores and the human judgments.",
    "S4": "If more than one candidate metric is plausible, compare correlations side by side.",
    "S5": "Check whether the chosen metric could be gamed before trusting it in production.",
}

# ---------------------------------------------------------------------------
# Scenario 1 -- Windrow Grain Cooperative: a crop-report generator drafts
# open-ended field-condition summaries. The team scores these summaries
# with exact match against a fixed reference summary, on the grounds that
# "exact match is the simplest metric to implement." Which recipe step
# does this violate?
# ---------------------------------------------------------------------------
# S1 -- an open-ended, no-single-correct-wording task scored with exact
# match is a task-shape mismatch, chosen for implementation convenience
# rather than fit to the task.
scenario_1_answer = "S1"

# ---------------------------------------------------------------------------
# Scenario 2 -- Tallgrass Veterinary Network: a pet-visit summarizer's
# team has a semantic-similarity metric in production, giving every
# summary a score between 0 and 1. Nobody has ever gotten a real
# veterinarian's quality rating on any of the summaries scored this way.
# Which recipe step does this violate?
# ---------------------------------------------------------------------------
# S2 -- no real human quality judgments have ever been collected, so
# there is nothing to validate the metric against.
scenario_2_answer = "S2"

# ---------------------------------------------------------------------------
# Scenario 3 -- Copperlin Dental Group: a patient-visit-note generator's
# team has both an automatic metric's scores AND a batch of real
# dentist-provided quality ratings on hand, collected months ago, but has
# never once computed a correlation between the two. Which recipe step
# does this violate?
# ---------------------------------------------------------------------------
# S3 -- both the metric scores and the human ratings exist; the only
# missing piece is actually computing the correlation between them.
scenario_3_answer = "S3"

# ---------------------------------------------------------------------------
# Scenario 4 -- Slatecross Construction Co: a safety-incident-report
# tool's team has only ever used one candidate metric (word-overlap F1)
# and has never tried, or compared against, any alternative such as an
# LLM judge, using the same human-labeled sample. Which recipe step does
# this violate?
# ---------------------------------------------------------------------------
# S4 -- no second candidate metric was ever compared against the first
# on the same human-labeled sample.
scenario_4_answer = "S4"

# ---------------------------------------------------------------------------
# Scenario 5 (Judgment) -- Tamarisk Desert Botanical Garden: a team's fix
# for a poorly correlating metric is to keep using it, but manually
# override any score that "looks obviously wrong" before it reaches a
# dashboard. Does this actually solve the underlying validity problem, or
# does a real gap remain? Answer "yes" if it's an adequate fix, "no" if a
# real gap remains.
# ---------------------------------------------------------------------------
# "no" -- manually overriding scores that "look obviously wrong" only
# catches the failures a reviewer happens to notice by eye; it does
# nothing to fix the metric itself, doesn't scale, and leaves every
# subtler miscalibration (the kind that doesn't jump out on a glance --
# exactly the shape of VLC-209's 0.62 sitting inside the faithful
# 0.65-0.85 cluster in this chapter's own lesson) completely uncaught.
scenario_5_answer = "no"

# ---------------------------------------------------------------------------
# Scenario 6 (Judgment) -- Amaranth Community Food Bank: two real, unequal
# gaps, only one fixable before next week's board review: (a) the
# donation-summary metric has never been checked for whether it can be
# gamed by an optimization loop, or (b) the evaluation dashboard's chart
# colors don't match the food bank's brand palette. Which is the
# higher-priority fix? Answer "a" or "b".
# ---------------------------------------------------------------------------
# "a" -- an unchecked gaming vulnerability is a real trust and
# rollout-safety risk; a dashboard color mismatch is cosmetic and has no
# bearing on whether the evaluation numbers can be trusted.
scenario_6_answer = "a"

# ---------------------------------------------------------------------------
# Scenario 7 (Production-gear) -- Quillmark Legal Aid Society: a team has
# budget for one investment in their case-note summarizer's evaluation
# process. Which of four candidates -- a bigger model, computing Pearson
# r between their metric and a real human-labeled sample, a faster
# document-scanning pipeline, or a redesigned dashboard UI -- most
# directly validates whether their current metric is trustworthy? Answer
# with the option's letter: "a" (bigger model), "b" (correlation
# computation), "c" (faster pipeline), or "d" (dashboard redesign).
# ---------------------------------------------------------------------------
# "b" -- computing the correlation against real human labels is the one
# investment that directly answers "is this metric trustworthy"; the
# other three options don't touch metric validity at all.
scenario_7_answer = "b"

# ---------------------------------------------------------------------------
# Scenario 8 (Production-gear) -- Anthracite Mining Safety Board: an
# inspection-report tool's team scores an open-ended narrative with exact
# match (never asked whether that family fits the task), has never
# collected real human ratings, and just adopted a new similarity metric
# without ever comparing it against the old one on the same human-labeled
# sample. Name ALL THREE recipe steps most directly missing (as a list of
# three IDs, e.g. ["S1", "S2", "S3"]).
# ---------------------------------------------------------------------------
# S1 (wrong family for an open-ended task), S2 (no real human ratings
# collected), S4 (no side-by-side comparison of the new metric against
# the old one on the same labels).
scenario_8_answers = ["S1", "S2", "S4"]


# ===========================================================================
# Scoring harness -- identical to starter.py, included so this file is
# runnable standalone.
# ===========================================================================

def score():
    results = []

    results.append(("Scenario 1 (Windrow Grain Cooperative)", scenario_1_answer == "S1", 1))
    results.append(("Scenario 2 (Tallgrass Veterinary Network)", scenario_2_answer == "S2", 1))
    results.append(("Scenario 3 (Copperlin Dental Group)", scenario_3_answer == "S3", 1))
    results.append(("Scenario 4 (Slatecross Construction Co)", scenario_4_answer == "S4", 1))
    results.append(("Scenario 5 (Tamarisk Desert Botanical Garden, judgment)", scenario_5_answer.strip().lower() == "no", 1))
    results.append(("Scenario 6 (Amaranth Community Food Bank, judgment)", scenario_6_answer.strip().lower() == "a", 1))
    results.append(("Scenario 7 (Quillmark Legal Aid Society)", scenario_7_answer.strip().lower() == "b", 1))

    s8_key = {"S1", "S2", "S4"}
    s8_given = set(scenario_8_answers)
    results.append(("Scenario 8 (Anthracite Mining Safety Board)", s8_given == s8_key, 1))

    return results


def main():
    print("Chapter 2 Practice Bank -- Score Report (REFERENCE SOLUTION)")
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
