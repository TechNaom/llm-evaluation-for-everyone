# Interview Questions: Judge Bias and Failure Modes

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves.

## 1. (Beginner) What is position bias in an LLM judge, and why does it matter?

**Strong answer:** Position bias is when a judge's pairwise pick depends on
the ORDER two candidates are shown in, rather than their content — it
favors "the first one" (or "the second one") regardless of which is
actually better. It matters because it makes a pairwise winner
meaningless: if the judge would pick the other candidate just from
swapping the labels, the "winner" carries no signal about quality. This
chapter's own Pikeshire probe showed it starkly — on five pairs of
equal-quality drafts, the winner flipped 100% of the time when the order
was swapped, and on four of five the judge just picked whichever was
labeled "A."

**Red flag:** Confuses position bias with the judge simply being wrong;
misses that the defining feature is the score reacting to order, an
irrelevant variable.

**Follow-up:** "How would you even detect it — what experiment tells
position bias apart from a real preference?"

**What this proves:** Understands that a bias is defined by the irrelevant
thing the score reacts to, not just by inaccuracy.

## 2. (Beginner) A judge validated well in the Chapter 5 sense — it correlated with human labels and was self-consistent. Does that mean it's unbiased?

**Strong answer:** No. Validation and bias are different axes. Validation
asks "does the score track a human's, on average, on repeated calls";
bias asks "does the score move in response to things that should be
irrelevant." A judge can pass the first and fail the second badly — this
chapter's judge validated fine last chapter and still showed a 100%
position-bias flip rate. A large-scale study makes the point directly:
"the most reproducible judges are among the least valid," documenting
production judges with >0.95 test-retest reliability that still carried
severe position bias.

**Red flag:** Treats "validated" as a synonym for "trustworthy in all
respects," with no separate bias check.

**Follow-up:** "Which bias can a self-consistency check never catch, no
matter how tight?"

**What this proves:** Separates validation from bias — the core reason
this chapter exists as its own chapter after Chapter 5.

## 3. (Intermediate) How would you test a judge for position bias, concretely?

**Strong answer:** Build pairs of candidates whose quality is genuinely
equal (paraphrases of the same correct answer work well, so any change of
winner is pure order effect). Run each pair through the judge twice —
once with candidate X as "A" and once swapped so X is "B" — and translate
each winner back to its underlying content. Compute the flip rate: the
fraction of pairs where the winning CONTENT changed between the two
orderings. A flip rate near zero is fine; anything well past a small
threshold (say 10%) means the winners are order-driven. This chapter's
probe used exactly this design and found a 5/5 (100%) flip rate.

**Red flag:** Runs each pair in only one order and calls a single winner
"the judge's preference," with no swap.

**Follow-up:** "What threshold flip rate would make you refuse to ship
the feature, and why is that a decision to document rather than a
constant?"

**What this proves:** Can design a clean bias experiment where the
confound is isolated, not tangled with real quality differences.

## 4. (Intermediate) You run a verbosity-bias probe — short vs padded replies with identical content — and it comes back completely clean, no score difference. What do you conclude?

**Strong answer:** That it came back clean is a real result, not a failed
test, and I would report it as such rather than hunt for a signal. Two
honest readings: first, verbosity bias is documented as heterogeneous
across model families (some prefer longer, some the opposite, some
neutral), so a clean probe on one model is consistent with the
literature, not a contradiction of it. Second, and more actionable, if
the judge's rubric is anchored to checkable content — "does it state the
correct outcome and stay in policy" — then a correct reply hits the score
ceiling whether it's 13 words or 85, leaving length no room to move the
score. That's the verbosity mitigation working structurally. I would keep
the content-anchored rubric and the explicit length-blindness
instruction, and re-probe if the rubric ever loosens to a vague quality
score or if we switch to a model known to prefer length.

**Red flag:** Treats a null result as a wasted experiment, or
manufactures a bias narrative the data doesn't support.

**Follow-up:** "What change to the rubric would you expect to make
verbosity bias suddenly appear?"

**What this proves:** Can interpret a null result honestly and connect it
to the rubric design that produced it — the exact discipline this course
teaches.

## 5. (Senior) Walk through a concrete mitigation for each of the four judge biases.

**Strong answer:** Position — run every pairwise comparison in both orders
and only trust a winner that wins both; otherwise call it a tie and route
to a human (the original LLM-as-judge paper's own remedy). Verbosity/length
— anchor the score to checkable content criteria (structural defense) and
add an explicit "do not reward length or tone" instruction (belt and
suspenders). Self-preference — judge with a DIFFERENT-family model than
the one that generated the candidate, since the bias tracks familiarity/low
perplexity rather than literal self-authorship, so a different model
breaks the familiarity match. Leniency/length drift — score every item in
a fresh, STATELESS call with no shared conversation history, so a run of
harsh or generous scores can't contaminate the next one. The meta-point:
you apply a mitigation because the failure mode is known, not only after
it burns you on today's specific model.

**Red flag:** Offers one generic "write a better prompt" answer for all
four, or can't distinguish a structural defense from an explicit
instruction.

**Follow-up:** "Which of these four can you NOT fully demonstrate under a
single-model, zero-cost setup, and how would you handle that honestly?"

**What this proves:** Holds the full taxonomy AND a distinct, correct
remedy for each — the chapter's core deliverable.

## 6. (Senior) Your leniency-drift probe showed the same item scored lower after a run of generous scores — drift in the STRICTER direction, opposite what "leniency" predicts. How do you interpret and act on that?

**Strong answer:** First, report the direction as found — don't relabel it
to fit the expected story. The name "leniency drift" describes one
observed direction, but the underlying phenomenon is that session context
moves the score at all; the direction can go either way and did here
(2 fresh → 1 after three 5s). The actionable conclusion survives the
surprise: a score collected inside a long running chat is contaminated by
its neighbors, regardless of which way it drifts. So the mitigation is the
same — score every item statelessly, in its own fresh call — and I'd flag
that any historical scores collected in-session need re-scoring
statelessly before being trusted as calibration data.

**Red flag:** Forces the result into the "leniency" label, or dismisses a
real, measured context effect because it went the "wrong" way.

**Follow-up:** "How would you design the probe to measure the size and
direction of drift more precisely across a larger sample?"

**What this proves:** Reports data as it comes back and still extracts the
correct, direction-independent action — intellectual honesty under a
surprising result.

## 7. (Architect) Design a judge-bias standard for an organization deploying LLM judges across many features.

**Strong answer:** Require, per feature: (1) a standing position-bias
check for any judge doing pairwise comparisons — both orders, flip rate
tracked as a health metric, a documented threshold above which the
feature does not ship or auto-route; (2) a content-anchored rubric plus
an explicit length-blindness instruction as the default verbosity defense,
with a periodic short-vs-padded probe to confirm it holds; (3) a
different-family judge model for any self-vs-other or self-generated
comparison, with the same-model case flagged as a known risk to be closed;
(4) stateless, fresh-call scoring as the default execution model, banning
long in-session scoring runs for anything trusted as calibration; and (5)
a rule that null probe results are recorded, not discarded, and that
mitigations for known failure modes are applied regardless of whether the
bias reproduced on the current model — because model swaps can surface a
dormant bias overnight. Make the bar stakes-proportionate: a judge gating
a safety-relevant decision needs a stricter flip-rate threshold and more
frequent re-probing than a low-stakes router.

**Red flag:** Proposes a one-time bias audit with no re-check trigger, or
treats a clean probe on today's model as permanent clearance.

**Follow-up:** "What event, short of a scheduled re-probe, should force an
immediate bias re-check?" (Answer: any judge-model swap or prompt/rubric
change.)

**What this proves:** Turns the per-bias playbook into an enforceable,
stakes-proportionate, model-swap-aware org standard.

## 8. (Architect) Your zero-cost setup runs a single local model as both drafter and judge, so you cannot run the different-model self-preference mitigation. How do you handle that honestly?

**Strong answer:** State the limitation plainly rather than skip the bias.
I'd document that self-preference could not be mitigated as specified
because the same model both drafts and judges, mark it as a known,
unmitigated risk in the readiness memo, and refuse to claim the judge is
"bias-clean." I'd still run the detection probe (self-generated vs
human-style scoring) to get whatever signal a single model can give, and
note that a clean single-model probe does NOT rule out the bias — since it
tracks low perplexity/familiarity, a larger judge comparing its own
fluent phrasing against an unusual-but-correct human draft can show a real
delta. The concrete plan is a gated one: before any high-stakes use,
budget for a second, different-family model (even a one-off hosted call)
to run the self-vs-other comparison and confirm the delta doesn't move.

**Red flag:** Either silently drops the bias because it can't be tested,
or claims the judge is unbiased on the strength of a probe the setup
can't actually run.

**What this proves:** Handles a real resourcing limit with disclosure and
a concrete future plan, instead of a false all-clear — the exact honesty
this course is built around.

## Strategy Tips

- Ground every answer in this chapter's own numbers: the 100% position-bias
  flip rate (4/5 picked "A"), the +0.00 verbosity and self-preference
  deltas, the 2→1 leniency drift, and 0/5 winners surviving the swap check.
- Always separate "the judge is validated" from "the judge is unbiased,"
  and "a probe came back clean" from "the bias doesn't exist" — interviewers
  probe for whether you treat a null result honestly.
- For senior/architect questions, pair every bias with its specific
  mitigation and name which mitigations guard against biases that didn't
  reproduce on your model but do elsewhere — that shows you mitigate known
  risks, not just observed ones.
