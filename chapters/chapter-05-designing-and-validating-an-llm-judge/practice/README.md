# Chapter 5 Practice Bank: Designing and Validating an LLM Judge

Eight short, independent scenarios, each its own fictional system -- none
of them Pikeshire Regional Utilities Board/BillReply or Halden University
Financial Aid Office/AppealDraft again. Each scenario is a few sentences
and one judgment question. The point isn't depth on one system (that's
what the exercises did) -- it's speed and accuracy across many different
systems, the way a real judge-validation review actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb toward 8/8.

## The eight scenarios

1. **Stonewell Credit Union** -- a loan-denial-explanation judge's prompt
   is "rate 1-5 for quality," naming zero specific regulatory disclosures.
2. **Bellcross Home Health Agency** -- a care-visit-summary judge model
   was picked purely for convenience, with no tradeoff ever named.
3. **Kettlebrook Public Defenders Office** -- a case-note judge has run in
   production for six weeks, never once checked against gold labels.
4. **Dunbridge Regional Airport Authority** -- a complaint-response judge
   has never been re-run on the same item to check consistency.
5. **Longmere Veterans Support Network (judgment)** -- does passing a
   self-consistency check make a separate human-label validation
   unnecessary?
6. **Cloverdale Family Law Clinic (judgment)** -- prioritize between two
   real but unequal gaps, only one fixable before a deadline.
7. **Rosemont Municipal Court (production-gear)** -- pick the one
   investment that actually establishes judge trustworthiness.
8. **Grovemont School District (production-gear)** -- name all three
   recipe steps most directly missing from a vague, unvalidated,
   never-repeated judge setup.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise on a
ninth, fresh scenario: Foxglen Community Mental Health Center's
IntakeNoteReview.
