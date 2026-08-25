# Chapter 5 Interview Questions: Designing and Validating an LLM Judge

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) A judge gives a fluent, plausible-sounding SCORE and REASON on every call. Is that evidence it can be trusted?

**Strong answer:** No. Fluency is not validity. This chapter's own
Pikeshire hook showed a deployed judge that produced a confident-sounding
score and reason on all 10 golden-set items and still only correlated at
Pearson r = 0.156 with real human gold labels -- a genuinely weak
relationship dressed up in reasonable-sounding language. A judge earns
trust through a rubric-grounded prompt, a justified model choice, a real
computed agreement statistic against human labels, and a checked
self-consistency across repeated calls -- never through how confident or
well-written its output sounds.

**Red flag:** Treats a judge's fluent output as itself evidence of
accuracy, without asking whether it was ever checked against anything.

**Follow-up:** "What's the minimum you'd want to see before trusting a
judge's scores for anything real?"

**What this proves:** Distinguishes "the output looks reasonable" from
"the output is valid" -- the same distinction this course has drawn for
metrics (Ch. 1-2) and human raters (Ch. 4), now applied to judges.

---

### 2. (Beginner) Why isn't a vague judge prompt like "rate this 1-5 for quality" good enough?

**Strong answer:** A vague prompt leaves the actual scoring criteria up to
the model's own guess about what "quality" means, which can drift from
call to call and from what the task actually requires. This chapter's own
Step J1 specificity check found Pikeshire's deployed prompt named zero of
the two criteria that actually determined a correct BillReply draft
(financial correctness and goodwill-credit policy compliance), while the
rubric-grounded rewrite named both. A judge prompt needs the same
concrete, checkable anchors a human rater's rubric needs -- Chapter 4's
own rubric-specificity discipline, applied to a judge prompt instead of a
person.

**Red flag:** Thinks any prompt that returns a number in the right range
counts as "working," without checking whether it names the right
criteria.

**Follow-up:** "How would you turn a vague one-sentence judge prompt into
a rubric-grounded one for a task you know?"

**What this proves:** Understands that judge-prompt design is a distinct,
checkable skill, not just "ask the model to rate it."

---

### 3. (Intermediate) Walk through how you'd validate a new LLM judge before trusting it for anything real.

**Strong answer:** Translate the human rubric into a judge prompt with
concrete scoring anchors tied to the same criteria the rubric uses (J1).
Choose and justify the judge model deliberately, naming cost, latency,
and capability tradeoffs rather than defaulting to whatever's already
integrated (J2). Validate the judge's scores against real human gold
labels with a computed agreement statistic -- a correlation for
score-type outputs, a kappa variant for categorical ones -- never on
rubric quality alone (J3). Check the judge's own self-consistency across
repeated calls on the same input, since a judge that scores differently
run to run can't be trusted even if its average happens to correlate
(J4). Finally, check for at least one plausible bias confound (verbosity,
position, self-preference) as an early flag, even before a full
mitigation playbook exists (J5).

**Red flag:** Describes "write a good prompt and run it" without naming
model justification, human-label validation, self-consistency checking,
or a bias check as distinct steps.

**Follow-up:** "Which of those five steps would you prioritize first if
you only had time for two?"

**What this proves:** Can operationalize "validate a judge" into a
concrete, ordered, repeatable procedure -- this course's own Judge
Validation Recipe (J1-J5).

---

### 4. (Intermediate) A rubric-grounded judge prompt raised Pearson r from 0.156 to 0.593 against human gold labels, but exact agreement actually dropped from 5/10 to 4/10. How do you explain that to a stakeholder who expected the rubric fix to make everything better?

**Strong answer:** Correlation and exact agreement measure different
things. Pearson r measures whether the judge's RELATIVE ranking of items
tracks the human rater's own ranking -- and the rubric fix genuinely,
substantially improved that. Exact agreement and kappa measure whether
the judge's SPECIFIC score values land on the same number as the human,
which a 3B local model can still get wrong even when it's checking the
right criteria, because of real arithmetic and reading mistakes (this
chapter's own PIK-101 and PIK-102 cases: the judge got the DIRECTION of a
correct-vs-incorrect financial outcome backwards). Judge-prompt design
(J1) and judge-model capability (J2) are separate axes -- a better prompt
can move one number substantially while barely moving, or even worsening,
another.

**Red flag:** Assumes a correlation gain automatically implies every other
agreement measure improved by a similar margin, or picks whichever number
looks best without explaining the other.

**Follow-up:** "If you could only fix one of prompt design or model
capability with a fixed budget, which would you prioritize here, and
why?"

**What this proves:** Understands that judge validation requires
reporting multiple statistics side by side, not picking the most
favorable one -- and can explain why they can move in different
directions.

---

### 5. (Senior) A judge passes a self-consistency check with a tight score range across repeated calls. Does that mean it's unbiased?

**Strong answer:** No -- self-consistency and accuracy/bias are separate
properties. A recent large-scale evaluation this chapter cites found
production judges with near-perfect repeat-call consistency (kappa
&#8805;0.95) that still carried severe, systematic position bias, framing
it directly: "a judge that deterministically prefers position A across
runs would achieve a perfect test-retest score, but would also exhibit
maximum-possible position bias." This chapter's own PIK-109 case shows
the risk from the opposite angle: three repeated calls drifted 3 &#8594; 2
&#8594; 1, landing closest to the correct human score only on the LAST
run -- any single one of those three runs alone would have looked
perfectly "stable" with no way to tell it was actually one sample from an
unstable distribution.

**Red flag:** Treats a passed self-consistency check as sufficient
evidence the judge doesn't need a separate validation-against-humans
check.

**Follow-up:** "If you had to choose between a highly consistent but
weakly-correlated judge and a less consistent but strongly-correlated
one, which would you deploy, and what would you do about the other gap?"

**What this proves:** Goes beyond "measure consistency" into
distinguishing what consistency does and doesn't prove -- exactly the gap
Chapter 6's full bias taxonomy exists to close.

---

### 6. (Senior) Your validated, rubric-grounded judge's scores correlate positively with response length, even on a dataset where longer responses were disproportionately the wrong ones. What do you do?

**Strong answer:** Flag it as a real, if preliminary, bias signal and
investigate before deploying further -- don't dismiss it because the
judge otherwise validated well on J1-J4. This chapter's own Step J5
found exactly this pattern in Pikeshire's DEPLOYED judge: the human
rater's own scores correlated NEGATIVELY with draft length (-0.266,
correctly punishing padded-but-wrong drafts), and so did the rebuilt
judge (-0.361) -- but the deployed judge's scores moved in the OPPOSITE
direction (+0.225), the only one of the three that tracked length in the
direction real verbosity bias would predict. A narrow, early check like
this doesn't prove a fully diagnosed bias (verbosity-bias direction and
magnitude vary by judge model and prompt, per this chapter's cited
research), but it's a real signal that a team should not ship past
without at least naming it -- the full measurement-and-mitigation
treatment is Chapter 6's job, not a reason to ignore the early signal
here.

**Red flag:** Treats validation against human labels (J3) and
self-consistency (J4) passing as proof there's nothing left to check, and
dismisses a length-correlation finding as noise without investigating.

**Follow-up:** "How would you distinguish 'the judge is biased toward
length' from 'longer responses in this specific sample happened to
actually be better'?"

**What this proves:** Understands validation as an ongoing set of checks,
not a single pass/fail gate -- and can reason about a confound without
having the full bias-mitigation toolkit yet.

---

### 7. (Architect) Design a judge-validation standard for an organization deploying LLM judges across a dozen different features.

**Strong answer:** Require, per feature: (1) a rubric-grounded judge
prompt reviewed against the SAME criteria the feature's own human rubric
uses, with a specificity check (all required criteria named, no vague
adjectives) before deployment; (2) a documented, justified model choice
naming cost/latency/capability tradeoffs, re-evaluated whenever a cheaper
or more capable model becomes available; (3) validation against a real
human-labeled golden set with BOTH a correlation-style statistic (for
score-type outputs) and an exact/near-exact agreement statistic reported
side by side -- never picking the more favorable number alone, and never
skipping this step because the model is "capable enough"; (4) a
self-consistency check across repeated calls on a held-out sample,
flagging any item with an unstable score range for individual review, not
just an aggregate pass/fail; (5) a standing bias-check pass (length,
position, self-preference at minimum) run before deployment and on a
fixed re-check cadence, escalating to full mitigation (Chapter 6's scope)
whenever a signal is found. Make the validation bar proportionate to
stakes -- a judge gating a safety-relevant decision needs a stricter
correlation/kappa threshold and more frequent re-validation than a
judge triaging low-stakes routing.

**Red flag:** Proposes a single validation pass with no re-check cadence,
or treats judge model capability as a substitute for measuring actual
agreement with human labels.

**Follow-up:** "How would this standard change for a judge whose
disagreement with a human rater has already caused a real downstream
incident, versus one that hasn't?"

**What this proves:** Architect-level judgment -- turns the recipe into
an enforceable, stakes-proportionate, org-wide standard, not a
single-project habit.

---

### 8. (Architect) A stakeholder says "our judge validated at r = 0.85 against human labels six months ago, and the model hasn't changed since, so it's still trustworthy today." What's the gap?

**Strong answer:** A validation result from six months ago describes THAT
judge prompt, on THAT human-labeled golden set, at THAT point in time --
"the model hasn't changed" rules out one specific drift source (model
version) but not several others that have nothing to do with the model
itself: the underlying task distribution can shift (new categories of
input appearing, per Chapter 3's own staleness discipline), the human
raters the judge was validated against can themselves have drifted
(Chapter 4's own re-calibration gap), or the judge prompt can have been
quietly edited since without a fresh validation pass. This chapter's own
combined recipe gate models the right instinct directly: even a judge
that passed J1 through J4 with real, measured improvement still failed
the OVERALL gate, because J5's bias signal was flagged but not mitigated
-- a "passed once" result is real evidence about the past, not a
permanent certificate, and every one of J1-J5 needs its own re-check
trigger, not just the model-version one this stakeholder happened to
rule out.

**Red flag:** Accepts "the model hasn't changed" as sufficient evidence
that a judge's validation still holds, without asking about the human
labels, the task distribution, or the prompt itself.

**Follow-up:** "What event, short of a scheduled re-check, should trigger
an immediate re-validation regardless of the calendar?"

**What this proves:** Understands judge validation as time-bound
evidence tied to multiple independent drift sources, not a one-time
certificate -- the same discipline this course built for golden-set
staleness (Ch. 3) and rater re-calibration (Ch. 4), now applied to
judges.

## Strategy Tips

- Ground every answer in a specific, computed number from this chapter's
  own results (r = 0.156 to 0.593, exact agreement 5/10 to 4/10, 2/4
  items flagged inconsistent, the +0.225 vs. -0.266/-0.361 length
  correlations), not just the word "validated."
- For senior/architect questions, always distinguish "the judge passed a
  consistency check" from "the judge is accurate or unbiased," and
  "validated once" from "validated now" -- interviewers probe for whether
  you treat judge validation as ongoing or a one-time gate.
- If you're new to engineering interviews: it's fine to start by naming
  the rubric-grounded prompt first, then the model justification, then
  the human-label validation, then the consistency check, then the early
  bias flag -- the same order this chapter's own recipe uses.
