# Chapter 4 Interview Questions: Human Evaluation and Inter-Annotator Agreement

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) A teammate says "our sole rater's scores look totally reasonable -- a mean of 4.2, nothing weird" as proof the ground truth is solid. What's missing?

**Strong answer:** Internal plausibility isn't evidence of validity. This
chapter's own Sedgemoor example showed a sole rater (Dana) with a mean of
4.21 and no wild outliers -- numbers that looked completely healthy with
nothing to compare them against. A single rater's private, unwritten idea
of "good" can produce a plausible-looking distribution while still being
systematically wrong; there's no way to tell the difference without a
second, independent rater's scores to check against.

**Red flag:** Accepts a single rater's internal consistency as sufficient
evidence without asking whether a second rater was ever involved.

**Follow-up:** "What would you need in place before trusting that rater's
scores as ground truth?"

**What this proves:** Distinguishes "the numbers look fine" from "the
numbers are valid" -- the same distinction Chapters 1-2 draw for metrics,
applied here to human raters.

---

### 2. (Beginner) Why is raw percent agreement between two raters not enough on its own?

**Strong answer:** Raw percent agreement doesn't correct for how much
agreement would happen by chance given each rater's own scoring tendency.
This chapter's own real data showed 33% raw exact agreement between two
raters on a 24-item golden set -- and a computed Cohen's kappa of just
0.150, "slight" agreement on the standard interpretation scale, once
chance agreement was subtracted out. A raw percentage alone can make a
weak process look moderately reasonable.

**Red flag:** Treats a raw percentage as interchangeable with a
chance-corrected statistic, or doesn't know what "chance-corrected" means.

**Follow-up:** "How would two raters who both lean heavily toward high
scores inflate raw percent agreement without actually agreeing on
content?"

**What this proves:** Understands why kappa exists as a distinct concept
from percent agreement, not just a fancier way to say the same thing.

---

### 3. (Intermediate) Walk through how you'd stand up a trustworthy human-rating process for a new LLM feature, from scratch.

**Strong answer:** Write a concrete, example-anchored rubric that ties
every point on the scale to specific, checkable criteria -- not vague
adjectives like "good" or "helpful." Run a calibration session where at
least two raters independently rate a shared reference set first, then
discuss and resolve disagreements before real, independent rating begins.
Rate the real golden set with at least two independent raters and compute
a chance-corrected agreement statistic (Cohen's kappa, or a weighted
variant for ordinal scales), not just raw percent agreement. Define a
disagreement threshold and route anything above it to a real, independent
adjudicator -- never a silent average. Finally, re-check agreement on a
fixed cadence going forward, since a calibration that held once doesn't
prove it holds after staffing changes or time passes.

**Red flag:** Describes "get a couple of people to rate things" without
naming rubric design, calibration, a chance-corrected statistic,
adjudication, or ongoing re-checks as distinct steps.

**Follow-up:** "Which of those steps would you prioritize first if you
only had budget for two?"

**What this proves:** Can operationalize "run a human evaluation process"
into a concrete, ordered, repeatable procedure -- this course's own
Human Evaluation Recipe (H1-H5).

---

### 4. (Intermediate) A calibration session raised two raters' agreement to 88% on a shared 8-item set. On the real 24-item golden set, they landed at 33% raw agreement. What happened?

**Strong answer:** Calibration on a small shared reference set doesn't
automatically transfer to the full, real dataset. This chapter's own data
showed exactly this pattern -- the same two raters, Dana and Marcus,
reached 88% exact agreement after a structured discussion round on 8
calibration items, then only 33% raw agreement (kappa 0.150) on the real
24-item set they rated independently afterward with no further
discussion. A short calibration session builds shared understanding on
the specific items discussed; it doesn't guarantee the same alignment
generalizes to items that were never part of that discussion.

**Red flag:** Assumes a good calibration-session number is itself proof
the real rating process will hold up, without treating the real dataset's
own agreement as something that still has to be measured separately.

**Follow-up:** "What would you change about the calibration process to
make it generalize better?"

**What this proves:** Understands that calibration and real-data
agreement are two separate measurements, not one number standing in for
the other.

---

### 5. (Senior) A low kappa tells you disagreement is real. How do you find out WHY two raters disagree, not just that they do?

**Strong answer:** Correlate each rater's scores against the real
underlying properties of the items being rated -- both the property the
rubric is actually supposed to measure, and properties that have nothing
to do with the rubric at all. This chapter's own bias-correlation check
did exactly this: one rater's scores correlated at r = 0.892 with an
unrelated property (how warm a rewrite's tone read) and only r = 0.427
with the rubric's own stated target (whether required legal elements were
preserved) -- revealing that a rubric existing on paper isn't the same as
a rater's actual behavior matching it. This diagnostic only became
possible once a second, independent rater's scores gave something real to
check against.

**Red flag:** Treats a low kappa as the end of the investigation rather
than a signal to dig into WHAT's actually driving each rater's scores.

**Follow-up:** "If you found this kind of bias in a production rating
process, would you retrain the rater, replace them, or something else?"

**What this proves:** Goes beyond "measure agreement" into "diagnose
disagreement" -- distinguishes a metric-level check from a root-cause
investigation.

---

### 6. (Senior) Your adjudication process just revised 25% of a golden set's ground-truth scores by 2+ points, and every single revision moved the same direction. Is that a good sign or a bad one?

**Strong answer:** Both, and it's important to name both halves honestly.
It's a good sign that the adjudication process caught it at all -- a
silent-average approach would have buried this pattern permanently. It's
a genuinely concerning sign that the errors were systematic, not random:
this chapter's own Sedgemoor data showed all six adjudicated items moving
DOWN from the sole rater's original score, in exactly the case type where
a warm tone was masking a real accuracy failure -- a real, directional
bias in the original rater's judgment, not noise settling out. The right
response is to treat this as a signal to investigate the original rater's
process (the same bias-correlation check from question 5), not just to
accept the adjudicated numbers and move on.

**Red flag:** Reads "25% revised, adjudication worked" as a fully solved
problem without asking why every revision moved the same direction.

**Follow-up:** "Would you retroactively re-examine any decisions the team
already made using the original, unadjudicated scores?"

**What this proves:** Distinguishes "the process caught a problem" from
"the underlying problem is fixed" -- adjudication resolves specific items,
it doesn't retroactively fix decisions already made on bad ground truth.

---

### 7. (Architect) Design an inter-annotator agreement standard for an organization running human ratings across a dozen different LLM features.

**Strong answer:** Require, per feature: (1) a concrete, example-anchored
rubric, versioned and reviewed before any rating begins; (2) a mandatory
calibration session against a shared reference set before independent
rating, with a documented before/after agreement number; (3) at least two
independent raters on every item, with both unweighted and (for ordinal
scales) linear-weighted Cohen's kappa computed and reported -- never raw
percent agreement alone; (4) a defined disagreement threshold routing
anything above it to an independent adjudicator who did not originally
rate the item, with adjudicated items tracked and periodically
re-examined for systematic direction/bias, not just resolved and
forgotten; (5) a fixed re-calibration cadence (time-based and triggered by
staffing changes), with kappa recomputed on fresh, not reused, reference
items. Make kappa thresholds proportionate to stakes -- a safety-adjacent
feature needs a higher bar than a low-stakes one -- and require the bias-
correlation diagnostic (rater scores checked against both the stated
rubric target and plausible confounds) whenever kappa comes in below a
"moderate" threshold.

**Red flag:** Proposes a single fixed kappa threshold for every feature
regardless of stakes, or a standard with no re-calibration cadence or
adjudication-pattern review.

**Follow-up:** "How would this standard change for a feature where a rater
bias has already caused a real incident, versus one that hasn't?"

**What this proves:** Architect-level judgment — turns the recipe into an
enforceable, stakes-proportionate, org-wide process, not a single
project's habit.

---

### 8. (Architect) A stakeholder says "our two raters hit kappa = 0.85 a year ago, so this feature's human ratings are settled." What's the gap?

**Strong answer:** Agreement measured a year ago describes THAT
calibration, on THOSE raters, at THAT point in time -- it does not prove
the same agreement holds today. Raters can drift for reasons that have
nothing to do with whether the written rubric itself changed: staffing
turnover, rating fatigue, unconscious familiarity effects, or simply
forgetting fine calibration details discussed long ago. This chapter's own
gate demonstrated the mechanism directly -- even a genuinely improved
process (a real rubric, a real calibration session, computed kappa, a
working adjudication process) still failed its own gate on exactly this
point: no re-calibration cadence had been scheduled, so a strong result
today would describe today's raters on today's data, with no built-in
signal for whether it holds in three months. "Measured once, passed once"
answers whether the rating process was trustworthy then; it doesn't answer
whether it still is.

**Red flag:** Treats a past kappa result as a permanent certificate with
no re-check trigger tied to time or staffing changes.

**Follow-up:** "What event, short of a scheduled re-check, should trigger
an immediate re-calibration regardless of the calendar?"

**What this proves:** Understands rater agreement as time-bound evidence,
not a one-time certificate -- the same discipline Chapter 3 established
for golden-set staleness, applied here to the raters themselves.

## Strategy Tips

- Ground every answer in a specific, computed number from this chapter's
  own results (33% raw / 0.150 kappa, 0.405 weighted kappa, 88% calibration
  agreement that didn't transfer, 25% of items adjudicated all moving one
  direction), not just the word "agreement."
- For senior/architect questions, always distinguish "agreement was
  measured once" from "agreement still holds now" -- interviewers probe
  for whether you treat rater calibration as ongoing or as a one-time gate.
- If you're new to engineering interviews: it's fine to start by naming
  the rubric first, then calibration, then the agreement statistic, then
  adjudication, then re-checking -- the same order this chapter's recipe
  uses.
