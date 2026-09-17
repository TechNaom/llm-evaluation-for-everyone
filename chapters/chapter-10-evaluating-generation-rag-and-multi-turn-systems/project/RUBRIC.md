# Chapter 10 Project Rubric: Redmere Home Appliance Company's ManualAssist

This chapter's project combines four deterministic checks (TODOs 1-4) with
an open-ended launch decision memo (TODO 5) — see `README.md` for why this
shape fits Module 5's own applied lab. Grade your own completed
`starter.py` against the five criteria below (20 points total).

## 1. Faithfulness scoring correctness (0-5)

- **5:** `decompose_claims`, `claim_supported`, and `faithfulness_score` are
  all implemented correctly (deterministic 10/10 across the 10-item
  batch), correctly finding mean faithfulness = 0.800 and correctly
  flagging `toaster_return` and `dryer_lint` as the two items with at
  least one unsupported claim.
- **3:** 7-9/10 items score correctly (a partial claim-decomposition or
  overlap-ratio error).
- **0:** 6 or fewer items score correctly, or the functions are left as
  stubs.

## 2. Relevance scoring correctness (0-4)

- **4:** `relevance_score` is implemented correctly (deterministic 10/10),
  correctly finding mean relevance = 0.300 across the batch.
- **2:** 7-9/10 items score correctly (a partial coverage/focus error).
- **0:** 6 or fewer items score correctly, or the function is left as the
  stub.

## 3. RAG quality report and combined gate correctness (0-4)

- **4:** `rag_quality_report` correctly flags every item (deterministic
  10/10 on flags), and `rag_faithfulness_gate` correctly returns "HOLD"
  (not "SHIP") with both individual checks reported (deterministic 2/2).
- **2:** The gate verdict is correct but the per-item report has flag
  errors, or vice versa.
- **0:** The gate verdict is wrong (returns "SHIP" on data that fails both
  checks) or either function is left as a stub.

## 4. Structural completeness of the memo (0-1)

- **1:** The memo is 400+ characters and mentions faithfulness, relevance,
  at least one fabrication item ID by name, and an explicit SHIP or HOLD
  recommendation (deterministic check, 6/6).
- **0:** The memo is missing one or more of the above, or under 400
  characters.

## 5. Launch decision memo judgment (0-6)

- **6:** The memo cites the mean faithfulness (0.800, below the 0.90
  floor), the mean relevance (0.300, below the 0.50 floor), names BOTH
  `toaster_return` and `dryer_lint` by name as fabrications (not just one),
  explains what each one fabricated (a false full-refund return policy;
  an invented cleaning interval and alert feature), states an explicit
  HOLD recommendation, AND explicitly names the relevance metric's own
  known imprecision near its floor as a reason not to treat every
  OFF_TOPIC flag as equally serious as a FABRICATION flag.
- **3:** The memo reaches a defensible HOLD conclusion citing most of the
  required numbers and at least one fabrication by name, but treats every
  flagged item (FABRICATION and OFF_TOPIC alike) as equally serious.
- **0:** The memo recommends SHIP despite both gate checks failing, names
  no specific fabricated item, or is under 400 characters.

## Passing bar

**16/20 (80%)** or higher, with no single criterion scoring 0, is a
passing result for this chapter's own self-graded check.

## How this rubric was used to grade `solution.py`

Run `python3 solution.py`. It scores a perfect 38/38 on the structural
self-check (34/34 across TODOs 1-4, 6/6 on the memo's structural check). On
the judgment criteria: faithfulness and relevance scoring are implemented
exactly per the lesson's own formulas (criteria 1-2); the combined gate
correctly returns HOLD with both checks visible and the per-item report
correctly flags `toaster_return` and `dryer_lint` as FABRICATION (criterion
3); and the launch memo cites both required numbers, names both
fabrications specifically with what each one fabricated, states an
explicit HOLD, and explicitly flags the relevance metric's own known
imprecision near its floor rather than treating every OFF_TOPIC flag as
equally serious as a FABRICATION flag (criterion 5) — a full 20/20
reference solution on the judgment rubric.

## What this project does NOT ask you to do (and why)

This project stops at building and applying a RAG faithfulness/groundedness
launch gate to pilot data it hands you. It does not ask you to design the
pilot's sampling plan from zero (Chapter 3's discipline, already exercised
in the L1 and L2 projects), determine statistical significance of any
observed gap between candidate prompts (Chapter 8's job, exercised in the
L3 project), or build the multi-turn coherence/goal-completion half of this
chapter's own toolkit (exercised instead in the exercises and practice
bank, since the curriculum map's own lab description for this chapter names
the RAG faithfulness/groundedness eval specifically, not a multi-turn
eval). Applying Chapter 10's own faithfulness-and-relevance toolkit
correctly to one real, fixed launch decision is itself the specific,
common, and under-taught skill this project exists to build — pulling in
earlier chapters' dataset-construction or later chapters' significance-
testing work here, or this chapter's own multi-turn material, would dilute
that focus rather than sharpen it.
