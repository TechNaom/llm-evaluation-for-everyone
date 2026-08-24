"""
Chapter 1 Project (L1 Guided): Diagnose Talbrook Freight Underwriters'
Evaluation Gaps

This is the course's first project -- a real, gradeable L1 Guided
project, not a preview. See README.md and RUBRIC.md for full context
and grading criteria.

THE SYSTEM
----------
Talbrook Freight Underwriters is a fictional commercial trucking
insurer. Its underwriting team uses RiskNote, an LLM-powered assistant
that reads a fleet's safety and claims history and drafts a structured
risk-assessment note for a human underwriter to review before setting a
policy premium. It has been running for two months. Here is what the
team knows about how its evaluation actually operates today:

  1. The team scores RiskNote's outputs with a metric that counts
     matching n-grams (short word sequences) against a reference risk
     note, treating higher overlap as "better." They chose this metric
     because it was easy to implement, and never wrote down what
     quality property (factual accuracy about the fleet's risk
     factors? formatting consistency? something else?) they actually
     wanted the score to reflect before choosing it.

  2. RiskNote's team also built a custom "risk-alignment score" over a
     year ago. Nobody currently on the team -- including the two
     people who wrote the original code -- can explain precisely what
     it compares or how it weighs different kinds of mismatches beyond
     "it gives a number between 0 and 100."

  3. On closer inspection, the risk-alignment score actually measures
     how closely the generated note's SECTION STRUCTURE and FORMATTING
     matches a reference template -- not whether the risk factors and
     figures stated inside those sections are factually correct. The
     team's real goal, stated in their own onboarding doc, is "every
     material risk factor must be accurately represented, with nothing
     invented and nothing omitted."

  4. RiskNote's evaluation dataset has 25 fleet safety records, all
     drawn from straightforward, unambiguous cases. None of them are
     designed to test whether RiskNote (or its evaluation metric)
     correctly catches a generated note that invents a safety
     violation not present in the source records, or omits a real one.

  5. A recent internal memo states: "our risk-alignment score matched
     underwriter spot-check reviews on 23 of 25 notes (92%), so we're
     confident it's ready to be the primary evaluation signal for
     future model updates." No chance-corrected agreement statistic
     (like Cohen's kappa) was ever computed alongside that 92% figure.

YOUR TASK
---------
For each of the five numbered facts above, in DIAGNOSIS below: identify
the single Metric Validity Checklist question (Q1-Q5) it maps to, write
the evidence in your own words, and write ONE concrete fix (not "be
more careful"). Then set PRIORITIZED_ORDER to the order you'd tackle
the five fixes in (a list of the five question IDs, most urgent first),
and write JUSTIFICATION explaining your prioritization in 2-4
sentences.

Fill in every TODO, then run:

    python3 starter.py

to see a structural self-check (this project is open-ended, so the
check verifies your diagnosis is complete and well-formed, not that it
matches one exact wording -- compare your reasoning against
solution.py for a full reference diagnosis).
"""

CHECKLIST = {
    "Q1": "What does this metric actually compute?",
    "Q2": "What do I actually care about?",
    "Q3": "Are Q1 and Q2 the same thing?",
    "Q4": "Have I checked that on real examples, especially ones designed to break it?",
    "Q5": "Have I measured agreement with a human judgment numerically?",
}

# TODO: for each fact (1-5 above), fill in "question" (one of the IDs
# above), "evidence" (a sentence in your own words), and "fix" (one
# concrete step, at least 15 characters).
DIAGNOSIS = {
    "fact_1_ngram_metric": {
        "question": "",  # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
    "fact_2_opaque_score": {
        "question": "",  # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
    "fact_3_wrong_target": {
        "question": "",  # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
    "fact_4_no_breaking_cases": {
        "question": "",  # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
    "fact_5_unvalidated_agreement": {
        "question": "",  # TODO
        "evidence": "",  # TODO
        "fix": "",       # TODO
    },
}

# TODO: order the five question IDs (e.g. ["Q2", "Q1", ...]) from most to
# least urgent to fix, in your judgment.
PRIORITIZED_ORDER = []

# TODO: 2-4 sentences justifying your prioritization above.
JUSTIFICATION = ""


# ===========================================================================
# Structural self-check -- do not need to edit anything below this line.
# This project is open-ended (there is more than one defensible fix per
# gap), so this check verifies completeness and internal consistency, not
# an exact match. Compare your full reasoning against solution.py.
# ===========================================================================

def check_diagnosis():
    errors = []
    expected_facts = {
        "fact_1_ngram_metric", "fact_2_opaque_score", "fact_3_wrong_target",
        "fact_4_no_breaking_cases", "fact_5_unvalidated_agreement",
    }
    given_facts = set(DIAGNOSIS.keys())
    if given_facts != expected_facts:
        errors.append(f"DIAGNOSIS must have exactly these keys: {sorted(expected_facts)}")

    questions_used = []
    for fact, entry in DIAGNOSIS.items():
        question = entry.get("question", "")
        evidence = entry.get("evidence", "")
        fix = entry.get("fix", "")
        if question not in CHECKLIST:
            errors.append(f"{fact}: 'question' must be one of {list(CHECKLIST)}, got {question!r}")
        else:
            questions_used.append(question)
        if len(evidence.strip()) < 10:
            errors.append(f"{fact}: 'evidence' is missing or too short")
        if len(fix.strip()) < 15:
            errors.append(f"{fact}: 'fix' is missing or too short (needs a real, concrete step)")

    if len(set(questions_used)) != 5:
        errors.append(
            f"Expected all 5 distinct checklist questions to be used across the 5 facts, "
            f"got {len(set(questions_used))} distinct questions -- each fact maps to a "
            f"DIFFERENT question in this scenario."
        )

    return errors


def check_priority():
    errors = []
    expected = set(CHECKLIST.keys())
    given = set(PRIORITIZED_ORDER)
    if given != expected or len(PRIORITIZED_ORDER) != 5:
        errors.append(
            f"PRIORITIZED_ORDER must contain each of {sorted(expected)} exactly once, "
            f"got {PRIORITIZED_ORDER}"
        )
    if len(JUSTIFICATION.strip()) < 40:
        errors.append("JUSTIFICATION should be a real 2-4 sentence explanation (40+ characters)")
    return errors


def main():
    print("Chapter 1 Project -- Structural Self-Check")
    print("=" * 60)

    diag_errors = check_diagnosis()
    pri_errors = check_priority()
    all_errors = diag_errors + pri_errors

    if not all_errors:
        print("PASS -- diagnosis is complete, well-formed, and covers all 5 questions.")
        print("Now compare your reasoning (not just structure) against solution.py,")
        print("and check your work against RUBRIC.md before considering this project done.")
    else:
        print(f"{len(all_errors)} issue(s) found:")
        for e in all_errors:
            print(f"  - {e}")
        print("\nFix the issues above and re-run this file.")


if __name__ == "__main__":
    main()
