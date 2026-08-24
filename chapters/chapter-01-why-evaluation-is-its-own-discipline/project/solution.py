"""
Chapter 1 Project (L1 Guided): Diagnose Talbrook Freight Underwriters'
Evaluation Gaps -- REFERENCE SOLUTION

See starter.py for the full scenario and task instructions. This file
is one complete, valid reference diagnosis -- not the only correct
wording, but a full-credit example against RUBRIC.md.
"""

CHECKLIST = {
    "Q1": "What does this metric actually compute?",
    "Q2": "What do I actually care about?",
    "Q3": "Are Q1 and Q2 the same thing?",
    "Q4": "Have I checked that on real examples, especially ones designed to break it?",
    "Q5": "Have I measured agreement with a human judgment numerically?",
}

DIAGNOSIS = {
    "fact_1_ngram_metric": {
        "question": "Q2",
        "evidence": (
            "The team adopted an n-gram overlap metric purely because it was "
            "easy to build, without ever writing down whether factual "
            "accuracy, formatting, or something else was the actual quality "
            "property they wanted the score to reflect."
        ),
        "fix": (
            "Before touching the metric again, write a one-paragraph target "
            "definition: 'this metric should measure X,' agreed on by the "
            "underwriting team, then check any candidate metric against it."
        ),
    },
    "fact_2_opaque_score": {
        "question": "Q1",
        "evidence": (
            "Nobody currently on the team, including its original authors, "
            "can explain precisely what the year-old risk-alignment score "
            "computes or how it weighs different kinds of mismatches -- only "
            "that it outputs a number."
        ),
        "fix": (
            "Read the scoring function's source code line by line and write "
            "a plain-language spec of exactly what it compares and how it "
            "weights mismatches, before anyone trusts its output further."
        ),
    },
    "fact_3_wrong_target": {
        "question": "Q3",
        "evidence": (
            "The risk-alignment score actually measures section structure "
            "and formatting similarity to a template, but the team's own "
            "onboarding doc states the real goal is accurate representation "
            "of material risk factors -- two different properties entirely."
        ),
        "fix": (
            "Stop using the risk-alignment score as the primary signal for "
            "factual accuracy; replace it with a metric or judge rubric that "
            "specifically checks risk-factor correctness against the source "
            "safety records, independent of section formatting."
        ),
    },
    "fact_4_no_breaking_cases": {
        "question": "Q4",
        "evidence": (
            "All 25 records in the eval dataset are straightforward and "
            "unambiguous -- none are designed to test whether RiskNote or "
            "its metric catches an invented safety violation or an omitted "
            "real one."
        ),
        "fix": (
            "Add a deliberate set of adversarial examples to the eval "
            "dataset: generated notes with a planted fabricated violation "
            "and generated notes that silently omit a real one, and confirm "
            "the chosen metric actually flags both."
        ),
    },
    "fact_5_unvalidated_agreement": {
        "question": "Q5",
        "evidence": (
            "The team reported a 92% raw-agreement figure between the "
            "risk-alignment score and underwriter spot checks and treated it "
            "as sufficient proof of readiness, without computing any "
            "chance-corrected statistic like Cohen's kappa."
        ),
        "fix": (
            "Before approving the score as the primary evaluation signal, "
            "compute Cohen's kappa between the score's verdicts and a real "
            "human-labeled sample, and require a minimum kappa threshold, "
            "not just a raw percentage, before sign-off."
        ),
    },
}

# Prioritization: fix the target/definition mismatch first (Q2, Q3) since
# nothing else can be judged correct or incorrect without knowing what
# "correct" means; then understand the existing opaque metric (Q1) so the
# team knows what they're actually replacing or keeping; then build real
# breaking-case coverage (Q4), since that's what would have caught fact 3's
# mismatch empirically if it had existed; then validate agreement
# numerically (Q5), which only becomes meaningful once the metric itself
# targets the right thing and has been tested on real breaking cases.
PRIORITIZED_ORDER = ["Q2", "Q3", "Q1", "Q4", "Q5"]

JUSTIFICATION = (
    "Q2 and Q3 come first because nothing else can be judged right or "
    "wrong until the team names the real target and confirms the metric "
    "actually matches it -- fact 3 shows the existing score was quietly "
    "measuring the wrong thing entirely, which no amount of more data or "
    "more validation would have caught on its own. Q1 comes next because "
    "understanding the opaque score's real mechanics is a prerequisite for "
    "deciding whether to fix or replace it. Q4 and Q5 come last because "
    "breaking-case testing and agreement statistics are only meaningful "
    "once the metric is actually targeting the right property -- validating "
    "a metric that measures the wrong thing just produces a more confident "
    "wrong answer."
)


# ===========================================================================
# Structural self-check -- identical to starter.py, included so this file
# is runnable standalone.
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
    print("Chapter 1 Project -- Structural Self-Check (REFERENCE SOLUTION)")
    print("=" * 60)

    diag_errors = check_diagnosis()
    pri_errors = check_priority()
    all_errors = diag_errors + pri_errors

    if not all_errors:
        print("PASS -- diagnosis is complete, well-formed, and covers all 5 questions.")
    else:
        print(f"{len(all_errors)} issue(s) found:")
        for e in all_errors:
            print(f"  - {e}")


if __name__ == "__main__":
    main()
