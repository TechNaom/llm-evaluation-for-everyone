# Interview Questions: Sample Size, Variance, and Confidence Intervals

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves.

## 1. (Beginner) A team reports "our eval pass rate is 88%." What's missing from that sentence?

**Strong answer:** A sense of how much that number would move if you
re-sampled a different, equally-sized batch from the same underlying
quality -- the number's uncertainty. Any score computed from a finite
sample is a random variable, not a fact about the whole population.
Emberdale's own 25-item pilot batch showed exactly this: 88% was the
correct pass rate on those 25 items, but its own 95% confidence interval
reached down to 70%, and a bigger 400-item recheck later found the true
rate closer to 75%.

**Red flag:** Treats the point estimate as the whole story, with no
mention of sample size, variance, or a confidence interval.

**Follow-up:** "If you only had budget to compute ONE more number
alongside that 88%, what would it be?"

**What this proves:** Understands that every eval score needs an
uncertainty estimate attached, not just recall of the word "confidence
interval."

## 2. (Beginner) What does the standard error of a mean actually measure, and why does it shrink with the square root of n rather than n itself?

**Strong answer:** It measures how much the SAMPLE MEAN itself would
bounce around across repeated samples of the same size from the same
population -- distinct from the standard deviation, which measures how
spread out individual scores are. It shrinks with sqrt(n) because
averaging n independent values reduces variance by a factor of n, and
standard error is the square root of that variance -- so quadrupling n
only halves the standard error, not quarters it. This is why "just
collect more data" is a real fix but an expensive one with diminishing
returns.

**Red flag:** Confuses standard deviation (spread of individual points)
with standard error (spread of the sample mean), or claims SE shrinks
linearly with n.

**Follow-up:** "If your standard error is 0.16 at n=25, roughly what
would it be at n=100?"

**What this proves:** Holds the distinction between individual-item
variance and mean-estimate uncertainty, the foundation every CI in this
chapter is built on.

## 3. (Intermediate) Why is the Wilson interval preferred over the simple Wald interval for a pass rate, especially with a small sample or an extreme observed rate?

**Strong answer:** The Wald interval (point estimate plus or minus
z times its standard error) can produce a bound outside [0, 1] --
this chapter's own Emberdale example got a Wald upper bound of 1.007 on
an 88% pass rate from n=25, which is nonsense for a probability. The
Wilson score interval, derived directly from the binomial distribution,
stays inside [0, 1] by construction and has better coverage properties
precisely in the small-n or extreme-p regime where Wald breaks down --
NIST's own handbook notes its width "does not strongly depend upon the
value of n and/or p," unlike Wald.

**Red flag:** Says "just clip the Wald bound to 1.0 if it goes over,"
treating a coverage problem as a display problem.

**Follow-up:** "Would you expect Wald and Wilson to differ more or less
as n gets very large? Why?"

**What this proves:** Understands that a broken interval's SYMPTOM
(an impossible bound) and its actual defect (poor coverage) are
different things, and that clamping fixes only the symptom.

## 4. (Intermediate) You want to know how big a golden set needs to be to reliably detect a specific gap. Walk through the calculation.

**Strong answer:** Start from the standard margin-of-error formula,
inverted to solve for n: for a mean, N &ge; (z/&delta;)&sup2;&sigma;&sup2;,
where &delta; is the smallest gap you care about detecting and &sigma; is
the score's standard deviation; for a proportion, the analogous
N &ge; z&sup2;p(1-p)/&delta;&sup2;. Plug in the smallest gap that matters
practically (not the smallest gap that's theoretically possible to
detect, which would demand an enormous n) and round up -- it's a sizing
FLOOR. This chapter verified that Chapter 3's own
<code>recommended_min_n</code> heuristic produces the exact same integer
as NIST's textbook formula at every tested gap size, confirming it wasn't
an approximation, it was the real formula all along.

**Red flag:** Can't explain WHY smaller &delta; or larger &sigma; both
require bigger n, or treats "more data is always better" as the answer
instead of computing a specific number.

**Follow-up:** "Emberdale's n=25 pilot needed n&ge;64 to reliably detect
an 8-point pass-rate gap. What went wrong in their process, concretely?"

**What this proves:** Can actually perform the sizing calculation and
explain each term, not just recite that "sample size matters."

## 5. (Senior) When would you reach for a bootstrap confidence interval instead of a formula-based one (t-based for a mean, Wilson for a proportion)?

**Strong answer:** When the score distribution doesn't obviously fit the
assumption behind the formula-based method -- heavily skewed, bounded in
an unusual way, multi-modal, or when you need a CI for a statistic with
no clean closed-form formula at all (a median, a ratio of two metrics, a
custom composite score). The bootstrap resamples the observed data itself
with replacement, many times (typically 500-1000+, this chapter used
5000), and reads the interval directly off the resulting distribution --
no normality or binomial assumption required. It is not automatically
better, though: this chapter's own pass-rate bootstrap CI pinned to 1.000
near the boundary with only 22/25 passes, a known percentile-bootstrap
weakness, while the Wilson interval on the same data handled that
boundary correctly. Checking a bootstrap CI against a formula-based one
when both apply is a useful sanity check, not a redundant step.

**Red flag:** Claims the bootstrap is a strictly superior, universal
replacement for every formula-based CI.

**Follow-up:** "Your bootstrap CI and your t-based CI for the same mean
come back nearly identical. Is that a wasted double-check, or does it
tell you something useful?"

**What this proves:** Knows the bootstrap's actual use case and its real
limitations, not just that "bootstrap = doesn't assume normality" as an
unqualified selling point.

## 6. (Senior) Your team reports a mean score with a 95% CI. Six months later, someone asks: "does that mean there's a 95% chance the true mean is in that range?" How do you answer, precisely?

**Strong answer:** Not quite -- the precise frequentist meaning is that
if you repeated this sampling-and-CI-construction procedure many times,
about 95% of the resulting intervals would contain the true mean. Any ONE
already-computed interval either does or doesn't contain the true value;
there's no probability left to assign to it after the fact. In practice,
treating "95% CI" as "we're pretty confident the true value is roughly in
this range" is a reasonable working shorthand for decision-making, but
being able to state the technically correct interpretation on request --
and to recognize when the shorthand is being stretched into an overclaim
-- is the mark of someone who actually understands what the number means
rather than pattern-matching the phrase "95% confidence."

**Red flag:** States the "95% chance the true value is in this range"
interpretation as flatly correct with no caveat, or can't articulate the
distinction when pushed.

**Follow-up:** "Does a Bayesian credible interval have the same
subtlety, or does it actually answer the 'probability the true value is
here' question directly?"

**What this proves:** Distinguishes the technically precise meaning of a
confidence interval from the practically useful shorthand, and knows
which one they're using when.

## 7. (Architect) Design a standard for how your organization reports and gates on eval scores across many teams and systems.

**Strong answer:** Require, for every reported eval score used in a
ship/no-ship decision: (1) the point estimate AND its confidence interval
-- a t-based CI for a mean, Wilson for a proportion -- never a bare
number; (2) a documented sample-size justification tied to the smallest
gap that matters for that specific decision, computed BEFORE data
collection, not after; (3) a bootstrap cross-check whenever the score
distribution is skewed, bounded unusually, or otherwise doesn't
obviously fit the formula-based method's assumptions; (4) a rule that
the decision is made on the CI's relevant bound (e.g. the lower bound
against a launch bar), not the point estimate alone; and (5) a
requirement to re-run the sizing calculation whenever the underlying
score variance could plausibly have shifted (new model, new judge,
materially different content mix), since a sample-size result is tied to
the variance it was computed from, not a permanent clearance. Make
sample-size targets stakes-proportionate: a safety-relevant gate needs a
tighter detectable gap (and therefore bigger n) than a low-stakes
internal metric.

**Red flag:** Proposes "always report a CI" with no guidance on WHICH CI
method for which score type, or treats one sizing calculation as valid
forever regardless of what changes later.

**Follow-up:** "Two teams report pass rates with overlapping confidence
intervals and want to know if their systems are actually different. Is
that question answered by this chapter's toolkit, or does it need
something else?" (Answer: something else -- a direct significance test,
Chapter 8's subject; overlapping CIs alone don't settle it.)

**What this proves:** Turns the chapter's individual tools into an
enforceable, stakes-proportionate organizational standard, and correctly
scopes what this chapter's toolkit does and does not answer.

## 8. (Architect) A stakeholder says: "our CI is really wide, that's a problem with our statistics." How do you respond?

**Strong answer:** A wide CI isn't a flaw in the statistics -- it's the
statistics doing their job and reporting real uncertainty that already
existed in an undersized sample; the "problem," if there is one, is
upstream, in how much data was collected relative to the gap that needs
detecting. I'd walk through the sample-size formula with them: to narrow
the CI (or, equivalently, to lower the required n for a given target
precision) you either accept detecting only a LARGER gap, reduce the
underlying score variance (a more consistent rubric or judge), or
collect more data -- there's no way to make a small sample report a tight
interval without one of those three trade-offs actually happening. I'd
also check whether a formula-based CI is even appropriate for this
score's distribution, since a wide CI from a percentile-bootstrap near a
boundary (this chapter's own pass-rate example) can sometimes be tightened
by switching to a more appropriate method (Wilson) rather than by
collecting more data at all.

**Red flag:** Agrees the wide CI is itself the problem and looks for a
way to report a narrower one without changing the sample, the target
gap, or the method.

**What this proves:** Reframes "the interval is wide" as information
about the underlying data-collection decision, not a defect to be
massaged away -- the core honesty discipline this chapter and this course
are built around.

## Strategy Tips

- Ground every answer in this chapter's own numbers: Emberdale's n=25
  pilot (mean 4.40, 95% CI [4.063, 4.737]; pass rate 88%, Wilson CI
  [0.700, 0.958]), the required n=64 to detect an 8-point pass-rate gap,
  and the 400-item recheck that found a true rate of 75.25%, below the
  80% launch bar.
- Always separate a POINT ESTIMATE clearing a bar from a CONFIDENCE
  INTERVAL clearing a bar -- interviewers probe for whether you actually
  check the interval's relevant bound, not just the headline number.
- For senior/architect questions, be ready to say precisely what this
  chapter's toolkit does NOT answer (whether a difference between two
  systems is statistically significant) and name that it's Chapter 8's
  job -- that shows you know the boundaries of your own toolkit, not just
  its contents.
