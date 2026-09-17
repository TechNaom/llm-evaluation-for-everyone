# Interview Questions: Capstone — Designing a Complete LLM Evaluation System

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves.

## 1. (Beginner) A product has two surfaces, one RAG-based and one agentic. Can you evaluate both with the same metric?

**Strong answer:** No, not meaningfully. CorvaneAssist's KnowledgeReply
surface (RAG policy Q&A) needs a groundedness check -- does every claim in
the answer trace back to retrieved context. Its ActionAgent surface (tool-
use) needs a trajectory-match check -- did the agent call the right tool,
with the right arguments, in the right order. A text-similarity metric
applied to ActionAgent wouldn't even have a vocabulary to describe "called
`cancel_card` instead of `freeze_card`" as a failure, and a trajectory
metric makes no sense against a RAG answer with no tool calls at all. Step
1 of this chapter's own recipe -- decompose the product into task types --
exists specifically so this mismatch gets caught before a metric is chosen,
not after.

**Red flag:** Proposes one shared metric (e.g., a single overall quality
score from 1-5) across both surfaces without acknowledging they need
different metric FAMILIES, not just different thresholds on the same
family.

**Follow-up:** "What CAN be shared across both surfaces, if not the
metric itself?" (Answer: the surrounding discipline -- golden-set
stratification methodology, human-baseline calibration, judge validation
and bias mitigation, statistical rigor before shipping, and infrastructure
like versioning and drift detection all apply to both surfaces even though
the metric itself differs.)

**What this proves:** Understands that task-type decomposition is a
prerequisite decision, not a detail to fill in after the metric is already
chosen -- the same discipline Chapters 9-11 each built for one task type at
a time.

## 2. (Beginner) KnowledgeReply's judge correlated with human ratings at r = 0.929. Is that judge ready to deploy?

**Strong answer:** Closer than most of this course's earlier judges, but
not fully -- a strong correlation answers "does the judge broadly agree with
humans," not "is the judge free of known bias patterns." This chapter's own
bias-mitigation checklist showed 2 of 4 mitigations still open for this
exact judge: no length-penalty probe run, and no re-check cadence scheduled.
Chapter 6's own leniency-drift finding is the direct warning here -- a
judge validated once, under one set of conditions, can still drift or
carry an unprobed bias that a single correlation number doesn't reveal.

**Red flag:** Treats a strong correlation coefficient alone as sufficient
evidence a judge is production-ready, with no reference to the separate
bias-taxonomy check Chapter 6 built.

**Follow-up:** "If the correlation had been 0.5 instead of 0.929, would the
bias checklist even matter?" (Answer: less urgently -- a weak correlation
is itself disqualifying regardless of bias status; the bias checklist
matters most precisely when the correlation looks good enough to create
false confidence.)

**What this proves:** Keeps judge validation (Chapter 5) and judge bias
mitigation (Chapter 6) as two distinct, both-required checks rather than
treating a good correlation as the whole story.

## 3. (Intermediate) ActionAgent's revised prompt scored 15 percentage points better on 20 paired items, but the significance test returned p = 0.3615. What do you tell the team?

**Strong answer:** Not enough evidence yet to prefer the revised prompt --
p = 0.3615 means a gap this large (or larger) would appear by chance alone
roughly 36% of the time under random reshuffling of which candidate "won"
each paired item, nowhere near a conventional significance bar. This is
NOT the same as "no difference exists" -- it's "we don't have enough data
to distinguish a real effect from noise." The honest recommendation is
either gather more paired samples (Chapter 7's own minimum-n logic applies
here too) or hold the ship decision, not ship on the raw 15-point gap
because it looks compelling.

**Red flag:** Either ships on the raw percentage gap alone (ignoring the
test entirely) or claims the test "proves the two prompts are the same"
(overclaiming what a non-significant result means).

**Follow-up:** "How many paired items would likely be needed to detect this
size of gap reliably?" (Answer: can't state an exact number without the
underlying variance, but the same minimum-detectable-effect formula Chapter
7 built and this chapter's own Step 6a applied to KnowledgeReply's pilot --
44 needed to detect a much smaller 0.3-point gap there -- would give a
concrete number if applied to ActionAgent's own pass/fail variance.)

**What this proves:** Distinguishes "not significant" from "no effect,"
and connects the significance-testing step (Ch. 8) to the sample-size step
(Ch. 7) as parts of the same underlying statistical-rigor discipline.

## 4. (Intermediate) Walk through why KnowledgeReply's kr-02 item scored a 0.50 on groundedness even though the retrieved context did contain some of the answer's claims.

**Strong answer:** Groundedness is computed per-claim, not per-item as a
whole -- kr-02's answer contained two claims (`overdraft_cap_35` and
`grace_period_24h`), and only one of them (`overdraft_cap_35`) appeared in
the retrieved context. The second claim, a 24-hour grace period, was
invented outright -- fabricated by the model, not sourced from anything
retrieved. The score of 0.50 (1 of 2 claims supported) precisely captures
"half of this answer is trustworthy, half is fabricated," a distinction a
coarser item-level pass/fail judgment would collapse into a single
misleading verdict.

**Red flag:** Describes groundedness as measuring whether the answer
"sounds consistent with" the context, rather than whether each specific
claim traces back to something actually retrieved.

**Follow-up:** "Would a generic text-similarity score between the answer
and the context have caught this fabrication?" (Answer: not reliably --
the fabricated grace-period claim is phrased naturally and doesn't
obviously clash stylistically with the real policy text, the same kind of
plausible-but-wrong failure Chapter 2's BlurbCraft scenario built around a
metric that couldn't distinguish faithful from misleading output.)

**What this proves:** Understands groundedness as a claim-level, not
item-level, check, and connects it back to Chapter 1-2's own metric-
validity discipline (a metric has to track what actually matters, not just
correlate loosely with quality).

## 5. (Senior) Design the golden-set strategy for a product with two surfaces that see very different real-traffic distributions. Would you build one shared golden set or two separate ones?

**Strong answer:** Two separate ones, each stratified against its OWN
surface's real traffic -- this chapter's own worked example built
KnowledgeReply's plan against its question-type distribution (routine
lookups, fee-dispute nuance, multi-product comparison, ambiguous/out-of-
scope) and ActionAgent's plan against its action-type distribution (single-
action-clean, multi-step, ambiguous-authorization, should-refuse). A single
shared golden set would either force one surface's strata to dominate
sample allocation or produce a dataset with no coherent single "real
traffic distribution" to stratify against at all, since the two surfaces'
inputs aren't even comparable units. Notably, ActionAgent's own dedicated
`should_refuse` stratum matters more here than any KnowledgeReply stratum,
because an agent taking an action it should have refused is a categorically
worse failure than a RAG surface's unhelpful answer -- that asymmetry has
to be reflected in per-surface stratum design, not smoothed over by a
shared dataset.

**Red flag:** Defaults to one shared golden set "to keep things simple,"
without addressing how two structurally different traffic distributions
would even be combined into one stratification scheme.

**Follow-up:** "Should the two golden sets be the same SIZE?" (Answer: not
necessarily -- size should follow each surface's own minimum-detectable-
gap sample-size floor (Chapter 7's own formula), which depends on that
surface's own score variance, not an arbitrary match to the other surface's
count.)

**What this proves:** Applies Chapter 3's stratification discipline
correctly to a genuinely multi-surface product, and reasons about failure-
mode severity (should-refuse) as a stratification design input, not just a
traffic-frequency one.

## 6. (Senior) The live judge call in this chapter scored a genuinely close answer a 3 instead of a 5. How do you know this result was real evidence of judge quality, and not a fluke?

**Strong answer:** Three things support treating it as real evidence rather
than a fluke. First, it wasn't cherry-picked -- the item was chosen before
the call was made, as the direct live follow-up to Step 3's "not yet
validated" gap, not selected after seeing several outputs and picking the
most flattering one. Second, the judge's stated reasoning was specific and
checkable against the source text (it named the "unless" phrasing and the
"after a year" vs. "after 12 months" framing difference), not a generic
hedge -- a reader can independently verify the reasoning against the
policy text and confirm the judge's point is accurate. Third, it's
consistent with the judge's own already-measured r = 0.929 correlation --
a judge that generally tracks human quality judgment well is exactly the
kind of judge that would be expected to catch a subtle-but-real framing
issue, rather than either rubber-stamping everything or flagging noise.

**Red flag:** Treats a single live call as either "proof the judge is
great" or dismisses it as meaningless because it's only one data point --
both miss that a single well-reasoned, non-cherry-picked result is
consistent evidence alongside the already-computed validation statistics,
not a replacement for them.

**Follow-up:** "If this had been the ONLY evidence for judge quality, with
no prior r = 0.929 validation, would it be enough?" (Answer: no -- one
anecdote is never a substitute for Chapter 5's own systematic validation
step; it's meaningful precisely because it's ADDITIONAL to, and consistent
with, an already-computed statistic.)

**What this proves:** Can reason about what makes a single illustrative
example meaningful evidence (non-cherry-picked selection, checkable
reasoning, consistency with prior systematic validation) rather than
either overclaiming or dismissing anecdotal results.

## 7. (Architect) Design the System Readiness Gate for a three-surface product (add a classification/extraction surface to CorvaneAssist's existing two). What changes, and what stays the same?

**Strong answer:** The eight-step recipe's STRUCTURE stays identical --
decompose task types first, then per-surface golden sets, metric validity,
human baseline, judge validation and bias mitigation, statistical rigor,
each surface's own task-type metric, and shared infrastructure. What
changes is Step 7: the new classification/extraction surface needs Chapter
9's own methodology (e.g., macro-F1 with a validated decision threshold,
confusion-matrix-level error analysis) as its task-type-specific metric,
sitting alongside KnowledgeReply's groundedness and ActionAgent's
trajectory match in the combined gate -- three different metric families,
one shared surrounding discipline. The combined gate itself extends
naturally: it already names failing checks per surface, so adding a third
surface's own named failures doesn't require restructuring the gate logic,
only adding a third entry to the `surface_results` dictionary this
chapter's own worked example built.

**Red flag:** Proposes rebuilding the gate logic from scratch for three
surfaces, or forces the new classification surface into either the
groundedness or trajectory-match metric family rather than recognizing it
needs its own Chapter 9 methodology.

**Follow-up:** "What's the argument for keeping per-surface verdicts
separate rather than reporting one number across all three surfaces?" (This
chapter's own KnowledgeReply/ActionAgent HOLD verdicts already answer this:
a blended number would have hidden that KnowledgeReply's blocker is bias-
mitigation and groundedness while ActionAgent's is statistical significance
-- two teams need two different fixes, and one number tells neither team
what to do next.)

**What this proves:** Can generalize the eight-step recipe to an
arbitrary number of task-type surfaces without treating the two-surface
CorvaneAssist example as a hardcoded special case, and preserves the
per-surface diagnostic-value principle established across Chapters 4, 11,
and 12.

## 8. (Architect) This course spent 12 chapters building evaluation disciplines one at a time on isolated scenarios. What is actually gained by composing them into one system design in this final chapter, beyond demonstrating they can coexist?

**Strong answer:** Two things a single-discipline chapter cannot show.
First, ORDERING matters and is non-obvious until composed: task-type
decomposition has to precede metric choice; a human baseline has to precede
judge validation; judge validation has to precede bias mitigation; and
statistical rigor has to gate any comparison decision -- get this order
wrong (e.g., validate a judge before establishing what it's being validated
against) and the later steps produce numbers that look complete but rest on
nothing. Second, composition surfaces genuine TRADE-OFFS a single-surface
chapter can't: KnowledgeReply and ActionAgent need different metric
families but the same surrounding rigor, and a real organization has to
decide how to allocate limited eval-engineering time across two surfaces
with different risk profiles (a wrong ActionAgent action is categorically
worse than a wrong KnowledgeReply answer) -- a decision this course's own
L4 project asks a student to make explicitly, not one any single Chapters
1-12 scenario required. The honest HOLD verdict on both CorvaneAssist
surfaces, arrived at through the full composed recipe rather than any one
shortcut check, is the concrete demonstration that composition changes the
answer, not just the presentation.

**Red flag:** Describes this chapter as "just a review" or "just combining
the code from earlier chapters," missing that the ordering dependencies and
cross-surface trade-offs are themselves new content that no single earlier
chapter's own isolated scenario could teach.

**Follow-up:** "Could a team that had read Chapters 1-12 but skipped this
chapter design CorvaneAssist's evaluation system correctly on their own?"
(Defensible answers vary, but the strongest one: possibly, but this
chapter's own explicit step ordering and the two-surface trade-off analysis
are exactly the kind of synthesis knowledge that isn't automatic just from
knowing each individual piece -- the same reason the L4 Architecture
Challenge tier exists as a distinct project level above L1-L3's
single-discipline or single-comparison scope.)

**What this proves:** Can articulate what synthesis-level content
genuinely adds beyond the sum of its parts -- ordering dependencies and
cross-cutting trade-offs -- rather than treating a capstone as merely a
recap, and connects that directly to why the L4 project tier is a real
escalation, not just "more of L1-L3."

## Strategy Tips

- Ground every answer in this chapter's own real numbers: KnowledgeReply's
  judge-vs-human r = 0.929 with 2 of 4 bias mitigations still open;
  ActionAgent's kappa = 0.667 human baseline; the ActionAgent A/B test's
  p = 0.3615 non-significant result on a 15-point raw gap; kr-02's 0.50
  groundedness score from one fabricated claim; and the final HOLD/HOLD/
  HOLD System Readiness Gate verdict.
- Always be ready to explain WHY a step in the eight-step recipe has to
  come before another (task-type decomposition before metric choice; human
  baseline before judge validation; judge validation before bias
  mitigation; statistical rigor before any ship decision) -- interviewers
  at the architect level probe for whether ordering is understood as a
  dependency, not an arbitrary checklist sequence.
- For senior/architect questions, be ready to generalize the two-surface
  CorvaneAssist example to a third or fourth surface, and to defend keeping
  per-surface verdicts separate rather than collapsing them into one
  blended score -- the same diagnostic-value argument this course built
  since Chapter 4's adjudication process and reused in Chapters 11-12's own
  combined gates.
