# Interview Questions: Evaluating Classification and Extraction

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves.

## 1. (Beginner) A team reports "90% accuracy" for a 5-class ticket classifier. What question do you ask first?

**Strong answer:** How is that accuracy distributed across classes,
especially the rare ones? Vosswick Home Insurance's ClaimRoute hit 90%
overall accuracy on a 50-ticket sample while its cancellation class (2/50
tickets, 4% of traffic) had a recall of exactly 0.000 -- it never once
correctly routed a cancellation ticket. The aggregate number was
arithmetically correct and completely hid the one failure mode that
actually mattered for the business.

**Red flag:** Accepts a single accuracy number as sufficient evidence of
readiness, with no question about per-class performance or class balance.

**Follow-up:** "If cancellation were 40% of traffic instead of 4%, would
90% accuracy even be achievable with a 0% cancellation recall?" (Answer:
no -- the math only allows a rare class to be fully missed while accuracy
stays high because it barely contributes to the denominator.)

**What this proves:** Understands that accuracy on imbalanced data is a
specific, well-documented failure mode, not just recalls the phrase "check
for imbalance."

## 2. (Beginner) What's the difference between macro-averaged and weighted-averaged F1, and when would they give very different numbers?

**Strong answer:** Macro F1 computes each class's F1 independently and
takes the unweighted mean, treating every class as equally important
regardless of size. Weighted F1 averages the same per-class F1 scores but
weights each by how many true instances that class has, so large classes
dominate. They diverge most sharply on imbalanced data with a badly-
performing minority class: ClaimRoute's macro F1 was 0.727 (dragged down
by cancellation's 0.000) while its weighted F1 was 0.884 (barely moved,
because cancellation is only 4% of the weighted sum) -- a 0.157-point gap
from the same underlying confusion matrix, from one arithmetic choice.

**Red flag:** Says "they're basically the same" or can't explain why one
would be more sensitive to a rare class's failure than the other.

**Follow-up:** "Which of the two would you put in a launch gate for a
system where the rare class is the highest-stakes one?" (Answer: macro,
specifically because it doesn't let the majority classes mask the rare
one.)

**What this proves:** Understands averaging as a design decision with real
consequences, not an interchangeable reporting detail.

## 3. (Intermediate) Why is exact-match scoring often the wrong choice for evaluating an LLM's field extraction, and what's a better alternative?

**Strong answer:** Exact match treats "POL-90311." (a correct value with a
trailing period) and "POL-64718" (a genuinely wrong policy number, off by
one digit) as equally, completely wrong -- both score 0. On ClaimRoute's
own 10-item extraction sample, exact match scored only 0.400 (4/10) while
a token-level F1 (bag-of-tokens overlap after light normalization) scored
0.787, correctly crediting four formatting-only near-misses while still
scoring the genuinely missing value and the genuinely wrong digit near
zero. Token-level F1 (the same family of metric SQuAD's own evaluation
script uses for span extraction) separates real extraction failures from
cosmetic string-formatting differences the model was never asked to match
byte-for-byte.

**Red flag:** Proposes fixing this by relaxing exact match to
case-insensitive only, without addressing punctuation, extra words, or
partial credit generally.

**Follow-up:** "Would token-level F1 still be the right choice if the
downstream system required the EXACT string to populate a database field
with a fixed format?" (Answer: no -- that's a case where exact match, after
a well-specified normalization step, is actually the right metric, because
the tolerance for variation really is zero.)

**What this proves:** Matches the extraction metric to the task's actual
tolerance for formatting variation, rather than reflexively preferring
"more lenient" metrics in every case.

## 4. (Intermediate) Explain the difference between span-level exact match and partial match (IoU-thresholded), and when each is appropriate.

**Strong answer:** Span-level exact match requires the predicted character
span to have identical start and end offsets to the true span -- the
strictest possible extraction metric. Partial match computes
Intersection-over-Union (IoU) between the predicted and true spans and
credits any overlap above a chosen threshold (commonly 0.5). On this
chapter's 5-item claim-date example, exact match scored 2/5 while partial
match at IoU&gt;=0.5 scored 4/5, crediting a truncated "March 14" span that
still names the right event but was clipped a few characters short. The
right choice is a task decision: a downstream system needing the precise
date for a legal deadline should require IoU near 1.0 (or exact match),
while a system just needing the general reference credited correctly can
tolerate a lower IoU threshold.

**Red flag:** Treats one of the two metrics as universally "the correct"
one, with no acknowledgment that the right threshold depends on downstream
use.

**Follow-up:** "What does IoU equal for a predicted span that completely
misses the true span, and what does that mean for the score?" (Answer: 0 --
no overlap means 0 IoU, and it correctly fails any partial-match threshold
above 0.)

**What this proves:** Can reason about extraction thresholds as a
task-specific tolerance decision, not a fixed universal constant.

## 5. (Senior) Your classifier's confidence score is being used to auto-route only "high confidence" items. How do you verify that's safe?

**Strong answer:** Check calibration before trusting the confidence score
at face value -- a model can be well-discriminating (good at ranking which
items are more likely positive) while being badly calibrated (its actual
numeric confidence doesn't match empirical accuracy). Build a reliability
diagram: bin predictions by confidence, and compare each bin's mean
confidence to its actual fraction-positive. On this chapter's own
20/40-item cancellation-flag example, every confidence bucket ran
over-confident, worst in the [0.6, 0.8) bucket at a 0.204 gap -- items
the model called roughly 70% likely to be cancellations were only actually
positive 50% of the time. Summarize the gap with Expected Calibration
Error (ECE, the count-weighted average bin gap) and set an explicit ECE
ceiling in the launch gate, not just a discrimination metric like AUC.

**Red flag:** Conflates "the model ranks items well" (discrimination) with
"the model's confidence numbers are trustworthy" (calibration) as if they
were the same property.

**Follow-up:** "Could a model have perfect discrimination (it always ranks
true positives above true negatives) and still be badly calibrated?"
(Answer: yes -- discrimination is about relative ordering, calibration is
about whether the absolute numbers mean what they claim; a model whose
scores are always 0.99 for positives and 0.98 for negatives discriminates
perfectly but is wildly overconfident on the negatives.)

**What this proves:** Distinguishes calibration from discrimination
precisely and knows a concrete tool (reliability diagram, ECE) for
checking it, not just naming "calibration" as a concept.

## 6. (Senior) A team picks a decision threshold by eyeballing "0.5 seems reasonable." What's wrong with that, and what's the alternative?

**Strong answer:** 0.5 is an arbitrary default with no connection to the
actual cost of a false positive versus a false negative for this specific
task. Threshold selection should be driven by a stated business
constraint: this chapter's own example set a policy of maximizing recall
subject to precision staying at or above 0.80 (because each auto-flagged
false alarm costs a retention specialist's time), scanned candidate
thresholds from loosest to strictest, and selected 0.70 as the lowest
threshold clearing that floor -- yielding precision=0.800, recall=0.500.
A different task with a different cost structure (say, a false negative
that lets a real emergency ticket sit unrouted) would justify a completely
different threshold, chosen against a recall floor instead. The threshold
is an output of the constraint, not a default input.

**Red flag:** Cannot articulate what changes about the threshold-selection
process for a task where false negatives are much more costly than false
positives, or vice versa.

**Follow-up:** "Suppose no threshold in the scanned range meets the stated
precision floor. What does that tell you, and what are your options?"
(Answer: the classifier isn't good enough yet for this constraint at any
threshold -- options are improving the underlying model/features, relaxing
the business constraint with stakeholder sign-off, or keeping a human in
the loop rather than shipping a threshold that can't meet the bar.)

**What this proves:** Treats threshold selection as an optimization against
an explicit, stakes-aware constraint, not an aesthetic or default choice.

## 7. (Architect) Design a launch gate for a classification-plus-extraction system that a rare-but-costly-class problem like ClaimRoute's would actually fail.

**Strong answer:** Require at minimum: (1) per-class precision/recall/F1
reported, not just overall accuracy, with an explicit macro-F1 floor
(macro specifically, because it's the one averaging scheme that can't hide
a collapsed rare class behind larger classes' strong performance); (2) an
extraction metric matched to the field's actual formatting tolerance
(token-level or span-level partial match, not exact match, unless the
downstream consumer genuinely requires byte-exact values) with its own
floor; (3) any confidence-based threshold validated for calibration (an
ECE ceiling) BEFORE being trusted as an input to threshold selection,
since an uncalibrated score can make a threshold decision look defensible
while not delivering the precision it claims; and (4) the gate returning a
transparent, auditable SHIP/HOLD verdict per check rather than one
blended score -- this chapter's own gate on ClaimRoute's real numbers
returned HOLD, failing on macro F1 (0.727 vs. a 0.85 floor) and
calibration ECE (0.108 vs. a 0.10 ceiling) while nearly clearing the
extraction floor (0.787 vs. 0.80). A blended single score across those
three very different failure modes would have been far easier to game or
misread than three explicit, separately-inspectable checks.

**Red flag:** Proposes a single blended "quality score" combining
classification and extraction metrics into one number, losing the
visibility into WHICH specific failure mode is driving a bad outcome.

**Follow-up:** "The team wants to ship anyway because two of three checks
are 'close.' What do you say?" (Answer: 'close' on a macro-F1 floor
specifically means a real class is still being materially underserved --
the gate exists precisely so a near-miss doesn't get rounded up to a pass
by the team that most wants to ship.)

**What this proves:** Can design a composable, per-failure-mode launch
gate rather than reducing classification-and-extraction quality to one
number, and treats a HOLD verdict as informative rather than a nuisance to
argue past.

## 8. (Architect) How would you extend this chapter's evaluation approach to a multi-label classification system, and what new failure modes appear?

**Strong answer:** Multi-label evaluation needs metrics single-label
metrics can't express: subset accuracy (the WHOLE predicted label set must
match exactly -- harsh, since missing one of two correct tags on an item
fails the entire item), Hamming loss (the fraction of individual
true/false label-presence decisions that are wrong, more forgiving of
partial credit), and per-label precision/recall/F1 aggregated with the
same macro/micro choice this chapter built for single-label data. The new
failure mode is that a model can look reasonable on any ONE of these three
views while performing badly by another: this chapter's own 12-item
multi-label example scored 0.583 subset accuracy (worse-looking) against
0.839 micro F1 (better-looking) on the exact same predictions -- neither
number is wrong, and reporting only one risks either under- or
over-stating real quality depending on which one a team happens to reach
for. An architecture-level standard should require reporting subset
accuracy AND per-label macro F1 side by side, specifically so a team can't
cherry-pick the more flattering of the two.

**Red flag:** Treats multi-label evaluation as "just run the single-label
metrics per label and average," without naming subset accuracy or Hamming
loss as necessary, qualitatively different metrics.

**Follow-up:** "If a stakeholder asks for 'one number' to track over time
for a multi-label system, what do you tell them?" (Answer: pick per-label
macro F1 as the primary tracked number specifically because -- like the
single-label case -- it's the one least likely to hide a collapsed rare
label, but keep subset accuracy and Hamming loss visible in the same
dashboard rather than discarding them.)

**What this proves:** Recognizes multi-label evaluation as needing its own
metric vocabulary, not a mechanical extension of single-label averaging,
and anticipates the specific way stakeholders might misuse a single
summary number.

## Strategy Tips

- Ground every answer in this chapter's own numbers: ClaimRoute's 90%
  accuracy vs. 0.727 macro F1 vs. 0.884 weighted F1 vs. 0.000 cancellation
  recall; the extraction set's 0.400 exact match vs. 0.787 token-level F1;
  the span set's 2/5 exact vs. 4/5 partial (IoU&gt;=0.5) match; the
  threshold-selection result (0.70 threshold, precision=0.800,
  recall=0.500); the calibration result (ECE=0.108, worst gap 0.204 in the
  [0.6, 0.8) bucket); and the combined gate's HOLD verdict (2 of 3 checks
  failed).
- Always separate "one aggregate number" from "per-class/per-field
  visibility" -- interviewers probe for whether you reflexively ask what's
  hiding behind a single reported metric, not just whether you can define
  precision and recall.
- For senior/architect questions, be ready to name the concrete mechanism
  (macro averaging, token/span-level partial match, a reliability
  diagram + ECE, a stated business constraint driving threshold selection)
  rather than just the vocabulary term -- that shows applied judgment, not
  memorized definitions.
