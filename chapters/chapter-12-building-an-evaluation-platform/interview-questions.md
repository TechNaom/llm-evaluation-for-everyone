# Interview Questions: Building an Evaluation Platform

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves.

## 1. (Beginner) A team built a correct, validated eval at launch. Six months later, is that eval still trustworthy? What would you check first?

**Strong answer:** Not automatically -- a validated eval is a one-time
achievement, not an ongoing guarantee. Thornquist Home Services Group's
DispatchNotes team built a correct eval at launch (Chapters 1-11's own
discipline, applied correctly) and then had no way to tell, six months
later, whether the underlying model, prompt, or dataset had changed
underneath it. Check, in order: has the golden set itself changed without
a version bump (a silent hand-edit); is there a run history at all, or just
a single "latest score" that's been overwritten repeatedly; and has anyone
actually looked at whether the score distribution has moved recently, not
just whether today's number happens to look fine.

**Red flag:** Assumes a metric that was correctly built and validated once
stays trustworthy indefinitely, with no mechanism to detect if the thing
being measured (the dataset) or the thing producing the outputs (the
model) changed underneath it.

**Follow-up:** "DispatchNotes' regression went undetected for 21 days. What
specifically was missing that let that happen?" (Answer: no named owner,
no run registry, no drift check, and no regression gate -- the eval logic
itself was fine; the infrastructure around it didn't exist.)

**What this proves:** Understands the chapter's own core distinction:
evaluation LOGIC (Chapters 1-11) vs. evaluation INFRASTRUCTURE (this
chapter) are separate problems, and a team can have excellent logic and
zero infrastructure at the same time.

## 2. (Beginner) Why version an eval dataset at all -- isn't a golden set supposed to be fixed?

**Strong answer:** It's supposed to be fixed, which is exactly why an
unannounced edit is dangerous: if nobody can tell an item changed, a
run-over-time comparison silently stops being a fair comparison. This
chapter's own content-hash snapshot caught exactly two items
(`dn-03`, `dn-07`) hand-edited in DispatchNotes' golden set with no version
bump and no announcement -- "just fixing a typo." Without the hash check,
that edit would be invisible, and any later score change could be
wrongly blamed on the model when it was really the measuring stick that
moved.

**Red flag:** Treats "the golden set is fixed" as a property that holds by
policy alone, with no verification mechanism to confirm it actually stayed
fixed.

**Follow-up:** "Would adding a new item to the golden set trigger the same
version-hash change as editing an existing one?" (Answer: yes -- the
version hash is built from the full sorted set of item hashes, so any
addition, removal, or edit changes it; the diff function then names
specifically which of the three happened.)

**What this proves:** Understands that "fixed" is a claim that needs a
verification mechanism, not just a stated intention.

## 3. (Intermediate) Walk through how the Population Stability Index (PSI) catches a distribution shift that a simple mean-score comparison would miss.

**Strong answer:** PSI compares the SHAPE of a score distribution --
proportion of scores in each bin -- between a baseline and a current run,
not just the average. A distribution that moves from "mostly high scores"
to "a bimodal mix of very high and much lower scores" can keep a similar
mean while genuinely changing shape underneath it. This chapter's own PSI
formula, `&Sigma;(ActualProp(b) - ExpectedProp(b)) &times;
ln(ActualProp(b)/ExpectedProp(b))`, flagged DispatchNotes' 2026-06-05 run at
PSI=0.537 ("significant drift" per the &gt;0.2 threshold) the same day the
underlying model was swapped -- a genuinely distribution-level signal,
separate from (and complementary to) the regression gate's mean-based
significance test run in parallel.

**Red flag:** Describes PSI only as "a fancier average" without
articulating that it specifically detects shape/distribution changes a
single summary statistic like a mean can miss.

**Follow-up:** "This chapter also found PSI flagged 2026-06-02 as 'moderate
drift' at 5 bins. Was that a real signal?" (Answer: no -- the bin-sensitivity
sweep showed the same day reading 'stable' at 3 bins, revealing it was
small-sample noise, not an early real signal; the real drift start,
confirmed by both PSI and the independent regression gate, was
2026-06-05.)

**What this proves:** Can explain the mechanism (bin-by-bin distribution
comparison) rather than reciting the formula as a black box, and knows
this chapter's own disclosed limitation about PSI's noise sensitivity.

## 4. (Intermediate) Your drift detector and your regression gate disagree on when a problem started. Which do you trust, and why keep both?

**Strong answer:** Keep both because they answer genuinely different
questions: drift detection (PSI) asks "has the distribution SHAPE moved,"
regression detection (the reused paired permutation test) asks "is the
CURRENT run statistically AND practically significantly worse than
baseline." This chapter's own data shows them agreeing on the real signal
date (2026-06-05, the model swap) but disagreeing on a noisy early reading
-- PSI flagged 2026-06-02 as "moderate drift" at 5 bins while the
regression gate correctly stayed quiet that day (p=0.193, not significant).
Neither is strictly more trustworthy in general; treating a same-day
agreement between two independently-computed signals as stronger evidence
than either alone is the actual discipline, the same "independent
verification" principle this course has applied since Chapter 1's own
kappa-vs-raw-agreement comparison.

**Red flag:** Picks one signal as universally authoritative without
explaining what the other one uniquely catches, or assumes any single
disagreement between two different statistical checks means one of them is
simply broken.

**Follow-up:** "If your regression gate flagged a problem but PSI stayed
'stable,' what would that combination suggest?" (Answer: a genuine mean
shift without a shape change -- e.g., every score dropped by roughly the
same amount rather than the distribution splitting or skewing -- still a
real regression worth gating on, just a different underlying pattern than
a shape-level drift.)

**What this proves:** Understands drift and regression detection as
complementary, not redundant or competing, checks.

## 5. (Senior) Design a combined evaluation-platform gate for an organization running multiple LLM products. What should it check, and why report each check separately rather than one blended verdict?

**Strong answer:** At minimum: (1) dataset-version stability (no
unannounced edits since the last comparison point); (2) distribution-level
drift (PSI or an equivalent); (3) a regression check against a real
baseline, both statistically and practically significant; and (4)
ownership/governance (a named owner, an alert threshold, a re-baseline
cadence). Report each separately because a blended verdict destroys
exactly the diagnostic value a team needs to fix the right thing first --
this chapter's own combined gate showed DispatchNotes failing all four
simultaneously, and named each one specifically (2 items edited in place;
PSI=3.514, significant drift; a -0.132 regression at p&lt;0.001; no
owner on file) rather than returning one opaque FAIL. QuoteDraft and
ClaimReplyDraft, by contrast, passed cleanly on the same four checks,
confirming the gate doesn't just fail everything indiscriminately.

**Red flag:** Proposes a single weighted "platform health score" blending
all four signals into one number, losing the ability to tell a team
whether their problem is a dataset hygiene issue, a genuine model
regression, or simply an unowned product nobody is watching.

**Follow-up:** "A product passes the technical checks (dataset, drift,
regression) but has no owner on file. Should the gate still hold it?"
(Answer: yes -- this chapter's own gate treats missing ownership as an
independent HOLD condition, because the technical checks only run
automatically if someone owns the job of running and responding to them;
a technically-clean but unowned product is one silent infrastructure
change away from becoming DispatchNotes.)

**What this proves:** Can design a composable, per-failure-mode gate for
infrastructure specifically (not just a single model's output quality),
and treats ownership as a first-class technical check, not a soft
afterthought.

## 6. (Senior) The same PSI function, on the same data, gave a different drift verdict depending on the bin count. How do you decide how many bins to use in production?

**Strong answer:** There's no universal default -- the right choice depends
on the actual per-run sample size available, not the textbook default of
10 bins. This chapter's own bin-sensitivity sweep showed 3 bins under-react
(missing the real 2026-06-05 signal until 2026-06-07, two days late) while
10 bins over-react to sampling noise on a 30-item-per-run sample (several
bins holding only 2-3 items, so one item moving bins swings PSI sharply).
The practical answer: choose a bin count deliberately against the batch
size actually available each run, and treat any single PSI reading with
suspicion until it's been checked at more than one bin count or confirmed
by an independent signal (this chapter used the regression gate for
exactly that cross-check).

**Red flag:** Treats PSI's textbook 10-bin default, or any single fixed bin
count, as safe to apply universally regardless of the actual per-run
sample size, with no acknowledgment that small samples make bin choice
materially consequential.

**Follow-up:** "Would this same sensitivity issue affect a product running
1,000 items per eval batch instead of 30?" (Answer: less severely -- larger
per-bin counts reduce the relative impact of any single item moving bins,
which is exactly why the sensitivity is disclosed as a real, sample-size-
dependent limitation rather than a fundamental flaw in PSI itself.)

**What this proves:** Can reason about a statistical method's own
parameter sensitivity as a function of sample size, not just apply a
formula with a default setting and trust the output.

## 7. (Architect) Design the full evaluation-infrastructure stack for an organization running many LLM products, informed by DispatchNotes' actual failure. What are the non-negotiable pieces, and what's the failure mode of skipping each one?

**Strong answer:** Four pieces, each with a distinct failure mode if
skipped: (1) dataset versioning -- skip it, and a silent hand-edit
invalidates every run-over-time comparison without anyone knowing; (2) an
immutable run registry -- skip it, and a single "latest score" gets
overwritten, making it impossible to answer "when did this start" after
the fact (exactly DispatchNotes' own situation: a 21-day-old regression
nobody could date); (3) a distribution-level drift check alongside a
mean-based regression gate -- skip either one, and you lose either
shape-change sensitivity or precise significance testing, which this
chapter showed catch genuinely different things; and (4) named ownership
with an alert threshold and re-baseline cadence -- skip it, and the other
three pieces exist as code that nobody's job includes actually running.
Applied end to end against Thornquist's own three products, this stack
correctly passed the two healthy products and failed DispatchNotes on all
four checks simultaneously -- an honest 2-of-3 result, not engineered
toward a tidy "everything passes now" ending.

**Red flag:** Proposes only the technical/statistical pieces (versioning,
registry, drift, regression) with no governance/ownership layer, or
proposes governance alone with no technical detection mechanism -- both
halves are necessary; neither is sufficient alone.

**Follow-up:** "If you could only build ONE of these four pieces first for
a resource-constrained team, which would you pick, and why?" (Answer:
defensible answers vary, but the run registry is a strong first pick --
without it, none of the other three checks have historical data to compare
against, since drift, regression, and even a version-change symptom all
require comparing a CURRENT run to a RECORDED PAST one.)

**What this proves:** Can design the complete infrastructure stack from
first principles, tie each piece to a specific real failure mode it
prevents, and make a defensible prioritization call under resource
constraints -- the systems-design synthesis this chapter's own module
exists to build toward Chapter 13's capstone.

## 8. (Architect) This chapter argues evaluation infrastructure "finds problems" but doesn't "fix them." Is that distinction meaningful, or just a hedge?

**Strong answer:** It's meaningful and load-bearing, not a hedge. Building
the full evaluation platform against Thornquist's three products did not
raise DispatchNotes' actual score -- the underlying model swap that caused
the regression is still in production at the end of the chapter, and the
final Evaluation Platform Recipe report honestly shows DispatchNotes still
FAILING (2 of 3 products PASS). What the platform changed is that the
regression is now attributable to a specific date (2026-06-05, found by
both the drift check and the regression sweep independently), visible on
a dashboard without anyone remembering to look, and impossible to
silently re-introduce once actually fixed, because the regression gate
runs against every future run automatically. That's the same distinction
the EDDOps paper (arXiv:2411.13768) draws when it frames evaluation as "a
continuous, governing function rather than a terminal checkpoint" -- a
governing function constrains and surfaces problems continuously; it
doesn't retroactively repair what already happened.

**Red flag:** Claims building the infrastructure "solves" the regression,
conflating visibility and attribution (what infrastructure actually
provides) with remediation (a separate engineering action the
infrastructure makes possible but does not perform itself).

**Follow-up:** "How does this distinction connect to Chapter 13's own
capstone?" (Answer: Chapter 13 asks for a complete evaluation SYSTEM
design for a realistic multi-task product -- this chapter's own honest
"infrastructure finds, doesn't fix" boundary is exactly the scope a
capstone architecture needs to state explicitly, the same way every
chapter in this course has named its own boundary rather than
overclaiming what one piece of the discipline covers.)

**What this proves:** Can articulate evaluation infrastructure's actual
scope precisely -- visibility, attribution, and gating, not remediation --
and connects that boundary explicitly to the course's own closing
capstone rather than treating it as a throwaway caveat.

## Strategy Tips

- Ground every answer in this chapter's own real numbers: the 21-day gap
  between the actual model swap (2026-06-05) and manual discovery
  (2026-06-26) vs. the 0-day gap the platform's own regression gate would
  have produced; DispatchNotes' PSI=3.514 "significant drift" reading;
  the -0.1318 mean-score regression at p&lt;0.001; and the final 2-of-3
  Evaluation Platform Recipe report.
- Always separate evaluation LOGIC (Chapters 1-11 -- is a single number
  trustworthy) from evaluation INFRASTRUCTURE (this chapter -- does the
  organization keep noticing when a trustworthy number changes) --
  interviewers probe for whether you reflexively conflate "we have a good
  metric" with "we would actually catch a regression in it."
- For senior/architect questions, be ready to name the concrete mechanism
  (content-hash dataset snapshots, an append-only run registry, a
  bin-count-sensitive PSI check, a reused paired permutation test, a
  four-check combined gate, a named-ownership governance audit) rather
  than just the vocabulary term -- and be ready to discuss this chapter's
  own disclosed PSI bin-sensitivity limitation as a worked example of why
  even infrastructure-level checks need independent verification, not
  blind trust in a single computed number.
