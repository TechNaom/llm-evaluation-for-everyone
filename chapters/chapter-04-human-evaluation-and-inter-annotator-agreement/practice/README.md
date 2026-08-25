# Chapter 4 Practice Bank: Human Evaluation and Inter-Annotator Agreement

Eight short, independent scenarios, each its own fictional system -- none
of them Sedgemoor Legal Aid Collective/PlainNotice, Cresthaven Transit
Authority/RiderReply, or Nethergate Public Library Consortium/OverdueDraft
again. Each scenario is a few sentences and one judgment question. The
point isn't depth on one system (that's what the exercises did) -- it's
speed and accuracy across many different systems, the way a real
human-eval-process review actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb toward 8/8.

## The eight scenarios

1. **Oakhaven Tenant Advocacy Group** -- a lease-notice-summary drafter's
   only rater guidance is "rate 1-5 how helpful this looks," naming no
   specific lease terms a high score requires.
2. **Millrace Housing Cooperative** -- two raters started rating the real
   golden set the same afternoon they were assigned, with no shared
   calibration set or discussion first.
3. **Fenbrook County Clerk's Office** -- "95% raw agreement" reported as
   proof of a solid process, with no chance-corrected statistic computed.
4. **Aldermarsh School District** -- every rater disagreement, including
   3-4 point gaps, silently averaged with no adjudicator.
5. **Cobbleton Senior Care Network (judgment)** -- does re-rating the same
   small calibration set every quarter count as a real agreement re-check?
6. **Briarhollow Legal Aid Society (judgment)** -- prioritize between two
   real but unequal gaps, only one fixable before a deadline.
7. **Ravensmere Community Health Alliance (production-gear)** -- pick the
   one investment that actually builds trustworthy ground truth.
8. **Coldfen Transit Cooperative (production-gear)** -- name all three
   recipe steps most directly missing from a single-rater process with no
   rubric and no re-check plan.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise on a
ninth, fresh scenario: Elmscroft Wildlife Rescue's IncidentDraft.
