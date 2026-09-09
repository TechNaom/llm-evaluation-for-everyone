# Interview Questions: Significance Testing for Model and Prompt Comparison

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves.

## 1. (Beginner) A team says "our new prompt scored higher on average, so it's better." What's missing?

**Strong answer:** A test of whether that gap is distinguishable from
sampling noise. A higher point estimate is not automatically a real
difference -- Calderwood's own ClaimDecisionDraft comparison found Prompt B
scoring 3.900 vs. Prompt A's 3.700 on the same 30 items, a real, correctly-
computed 0.2-point gap, but a paired t-test (t=1.795, critical value 2.045)
and a paired permutation test (p=0.142) both found it was not
distinguishable from noise at that sample size. The arithmetic was never
wrong; the claim "B is better" was unsupported.

**Red flag:** Treats "higher mean" and "actually better" as the same claim,
with no mention of a significance test.

**Follow-up:** "If you only had budget to compute ONE more number alongside
that higher mean, what would it be?"

**What this proves:** Understands that a point estimate needs a test before
it becomes a comparison claim, not just recall of the phrase "statistical
significance."

## 2. (Beginner) What does it mean for two golden-set items scored under Prompt A and Prompt B to be "paired," and why does it matter?

**Strong answer:** Paired means the SAME item was scored under both
candidates -- item 7's Prompt-A score and item 7's Prompt-B score are not
independent draws, they share whatever made item 7 easy or hard in the
first place. This matters because a paired test (comparing each item's OWN
A-vs-B difference to zero) uses that shared structure and has more
statistical power than an independent-samples test, which throws it away.
Calderwood's own comparison showed this directly: an unpaired permutation
test on the same 60 scores found p=0.5046, while the correct paired
sign-flip permutation test on the 30 per-item differences found p=0.142 --
a real difference in sensitivity from using (or not using) the pairing.

**Red flag:** Says "paired just means you have two groups to compare," with
no mention of the same underlying item appearing in both groups.

**Follow-up:** "If the p-values from the paired and unpaired tests
disagreed sharply, which one would you trust for this design, and why?"

**What this proves:** Understands paired vs. independent as a design fact
about the DATA, not a stylistic choice of which test to run.

## 3. (Intermediate) Walk through why a permutation test doesn't need to assume the scores are normally distributed.

**Strong answer:** A permutation test builds its own null distribution
directly from the observed data: under the null hypothesis of no real
effect, the labels ("A" vs. "B," or the sign of each paired difference)
could just as easily have come out differently, so repeatedly reshuffling
them (or flipping signs, for paired data) and recomputing the test
statistic shows what the statistic would look like if there were truly no
effect. The p-value is just the fraction of those reshuffled outcomes at
least as extreme as the one actually observed. Nowhere in this procedure
does the test assume scores follow a normal distribution or any other
specific shape -- unlike the paired t-test, which assumes the differences
are approximately normal. This chapter cross-checked both on the same data
(t=1.795 vs. permutation p=0.142) and found them agreeing, itself a useful
sanity check.

**Red flag:** Confuses a permutation test with a bootstrap test, or claims
permutation tests require a large sample to be valid.

**Follow-up:** "The unpaired permutation test and the paired one both
resample the SAME 30-item comparison. Why do they give such different
p-values (0.5046 vs. 0.142)?"

**What this proves:** Understands permutation testing as a resampling
principle, not a memorized formula, and can explain why it's
distribution-free.

## 4. (Intermediate) When would you reach for McNemar's test instead of a paired t-test?

**Strong answer:** When the eval outcome is binary (pass/fail against a
rubric bar) rather than a continuous score, and the same items were scored
under both candidates. McNemar's test is built from the 2x2 contingency
table of the two candidates' agreement and disagreement on the same items,
using ONLY the discordant pairs -- items where one candidate passed and the
other failed. This chapter's own Calderwood example: converting the 0-5
scores to pass/fail (bar=4) gave A a 60% pass rate and B a 70% pass rate,
which looks like a real 10-point gap, but McNemar's statistic (1.800,
critical value 3.841 at alpha=0.05) found only 5 discordant pairs total --
nowhere near enough to call the shift real. Using a paired t-test on binary
0/1 outcomes, or an independent-samples proportion test like Chapter 7's
Wilson interval on two PAIRED pass rates, would both be the wrong tool
here.

**Red flag:** Proposes comparing the two pass rates with Chapter 7's Wilson
interval as if they were independent proportions, ignoring that the same
items produced both.

**Follow-up:** "If Calderwood had 200 discordant pairs instead of 5, would
you expect McNemar's test to behave differently? Why?"

**What this proves:** Matches the test to the OUTCOME TYPE (binary vs.
continuous) as well as the design (paired vs. independent), not just one or
the other.

## 5. (Senior) Your team ran a comparison, computed p=0.03, and wants to ship Candidate B immediately. What do you ask before agreeing?

**Strong answer:** Two things, at minimum, before p=0.03 alone justifies a
decision. First, effect size: this chapter's own n=400 recheck found a
statistically significant paired t-test (t=2.321, p&lt;0.05 by both the
t-test and a permutation cross-check) with a Cohen's dz of only 0.116 --
negligible by any standard convention -- meaning the difference, while
real, is too small to matter for most product decisions. Second, how many
comparisons were actually run to get to this one p=0.03: if it's the only
comparison made, alpha=0.05 means what it says; if it's the "winning" one
out of 20 candidates tested against the same golden set, the effective
false-positive rate is inflated well past 5%, exactly as this chapter's own
simulation demonstrated (1 false positive out of 20 genuinely null
candidates at an uncorrected threshold).

**Red flag:** Treats p&lt;0.05 alone as sufficient grounds to ship, with no
question about effect size or how many other candidates were tested.

**Follow-up:** "The team says 'we only tested this ONE candidate, honest.'
How would you verify that, or does it even matter if you can't?"

**What this proves:** Reflexively checks BOTH effect size and multiple-
comparisons exposure before treating a p-value as a shipping decision --
the core discipline this chapter exists to build.

## 6. (Senior) Design a testing protocol for a team that wants to compare many prompt variants against a fixed, expensive-to-relabel golden set.

**Strong answer:** Pre-register the set of candidates and the significance
threshold BEFORE running any comparisons -- deciding after seeing results
which comparisons "count" is itself a form of p-hacking. Use a paired test
(t-test or sign-flip permutation, cross-checked against each other) for
every candidate vs. the current baseline, since they all share the same
golden set. Apply a Bonferroni correction (alpha divided by the number of
candidates tested) or, for a team running many rounds over time, hold out
a separate confirmation set that a "winning" candidate from the exploration
set must ALSO clear before shipping -- this protects against the
inflation this chapter's own simulation demonstrated concretely (1 false
positive out of 20 null candidates at uncorrected alpha=0.05, 0 after
correction). Report effect size alongside every significant result, and
require both a statistically significant AND a practically meaningful gap
before recommending a ship.

**Red flag:** Proposes testing every candidate at alpha=0.05 independently
with no correction, or proposes a correction so strict it makes detecting
any real effect practically impossible without addressing sample size.

**Follow-up:** "A team says pre-registering candidates ahead of time is too
rigid for how they actually work -- they want to try things iteratively.
What's the concrete alternative to protect against p-hacking in that
setting?" (Answer: a held-out confirmation set that any promising candidate
must still clear, rather than a fixed pre-registered list.)

**What this proves:** Can design an actual organizational process, not just
recite "correct for multiple comparisons" as a slogan.

## 7. (Architect) A stakeholder asks: "if p&lt;0.05 means it's probably not noise, why do we also need effect size?" How do you answer, precisely?

**Strong answer:** A p-value answers "how surprising would this result be
if there were truly no effect" -- it does NOT answer "how big or important
is the effect." The two are genuinely different questions, and the same
chapter's own reveal demonstrates why they can point in different
directions at once: at n=400, Calderwood's recheck found p&lt;0.05 (the
effect is very likely real) with Cohen's dz=0.116 (the effect is
negligibly small in practical terms). As Sullivan and Feinn put it,
statistical significance "depends upon both sample size and effect size,"
which is exactly why, with a large enough sample, a trivial true effect
will eventually clear any fixed significance threshold. An organizational
standard should therefore require BOTH a significance test result AND an
effect-size figure before treating any comparison as decision-grade -- one
without the other is an incomplete report, the same discipline Chapter 7
built for a single score's confidence interval.

**Red flag:** Claims p-values already incorporate effect size, or argues
effect size is "nice to have" rather than a required companion figure.

**Follow-up:** "Could a result have a LARGE effect size and still not be
statistically significant? What would that tell you, concretely?" (Answer:
yes -- a genuinely large but noisy effect measured on too small a sample;
it would tell you to collect more data before concluding anything, not
that the effect isn't there.)

**What this proves:** Can explain the logical independence of significance
and effect size precisely, not just recite "you need both" without being
able to say why.

## 8. (Architect) Design a standard for how your organization decides "Candidate B replaces Candidate A" across every eval-owning team.

**Strong answer:** Require, for every replace-the-baseline decision: (1)
a test that matches the actual comparison design -- a paired test (t-test
or permutation) when the same golden set was scored under both candidates,
McNemar's test specifically for paired binary outcomes, never an
independent-samples test on paired data; (2) a resampling cross-check
(permutation or bootstrap) alongside any formula-based test, following
Chapter 7's own "check a formula-based result against a resampling method"
discipline; (3) an effect-size figure (Cohen's dz or an equivalent) reported
alongside every p-value, with a documented minimum effect size the
organization considers worth shipping for, separate from the significance
threshold; (4) a Bonferroni correction or a held-out confirmation set
whenever more than one candidate or more than one repeated check is run
against the same golden set; and (5) a rule that "HOLD" (not yet
distinguishable from noise, or significant but below the effect-size floor)
is a legitimate, default-safe outcome, not a failure to be argued around.
Make the significance threshold and effect-size floor stakes-proportionate:
a safety-relevant decision needs a stricter bar on both than a low-stakes
internal tool.

**Red flag:** Proposes "always run a t-test" with no branching for paired
vs. independent design or continuous vs. binary outcomes, or omits a
multiple-comparisons guard entirely.

**Follow-up:** "Two teams each report p&lt;0.05 comparisons, one from a
single pre-registered test and one as the best of 15 candidates tried
against the same fixed set. Should your standard treat these the same way?"
(Answer: no -- the second needs a corrected threshold or a held-out
confirmation the first doesn't, even though the raw p-values look
identical.)

**What this proves:** Turns this chapter's individual tools into an
enforceable, stakes-proportionate organizational standard that composes
correctly with Chapter 7's own confidence-interval and sample-size
discipline.

## Strategy Tips

- Ground every answer in this chapter's own numbers: Calderwood's n=30
  pilot (mean diff 0.200, paired t=1.795 vs. critical value 2.045, paired
  permutation p=0.142 -- HOLD), the n=400 recheck (t=2.321, p&lt;0.05,
  Cohen's dz=0.116 -- statistically real but negligible), the McNemar
  result (stat=1.800 vs. critical value 3.841, 5 discordant pairs), and the
  multiple-comparisons simulation (1 false positive out of 20 null
  candidates at uncorrected alpha=0.05, 0 after Bonferroni correction).
- Always separate a HIGHER MEAN from a SIGNIFICANT DIFFERENCE, and a
  SIGNIFICANT DIFFERENCE from a PRACTICALLY MEANINGFUL one -- interviewers
  probe for whether you actually hold all three ideas apart, not just the
  first two.
- For senior/architect questions, be ready to name the concrete guard
  against multiple-comparisons inflation (Bonferroni correction, or a
  held-out confirmation set) and explain WHEN each is more appropriate --
  that shows applied judgment, not just the vocabulary term.
