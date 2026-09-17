# Interview Questions: Evaluating Agents and Tool-Use

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves.

## 1. (Beginner) A support-agent dashboard reports "87.5% of tickets resolved." What's missing before you'd trust that number?

**Strong answer:** Whether "resolved" means anything more than "some
action-shaped tool call appeared in the trajectory." Stormridge Outdoor
Gear Co.'s OrderPilot hook scored exactly this range (7 of 8 tickets
"resolved" under a naive proxy that just checks whether a refund or address
update call appears anywhere) while its own trajectory logs show a refund
issued with no order lookup or return-status check at all, and a refund
request answered by updating the customer's shipping address instead.
Before trusting a resolution rate, check whether the metric verifies the
RIGHT action was taken, with the right arguments, or just that an
action-shaped call happened at all.

**Red flag:** Treats "an action was taken and the ticket closed" as
sufficient evidence the ticket was handled correctly, with no question
about whether that specific action was the right one.

**Follow-up:** "Could a ticket be scored 'resolved' by this proxy and still
represent a real financial loss to the company?" (Answer: yes -- Ticket 1
issued a $42.00 refund without ever confirming the item was returned; if
the item genuinely wasn't returned, that's an unrecoverable loss the naive
proxy scores as a success.)

**What this proves:** Understands that a resolution-shaped output is not
the same claim as a correct resolution, the same distinction Chapter 1
built for exact-match vs. actual quality.

## 2. (Beginner) What are the three separate things TRAJECT-Bench says a tool-call correctness check needs to verify?

**Strong answer:** Tool selection correctness (was the right tool called at
all), argument correctness (were the parameters right), and
dependency/order satisfaction (were the calls made in a sequence that
respects real dependencies between them). TRAJECT-Bench's own abstract
states that existing evaluation "largely focus[es] on the final answers
yet overlook[s] the detailed tool usage trajectory, i.e., whether tools are
selected, parameterized, and ordered correctly" -- naming all three as
separate failure surfaces a final-answer-only check cannot distinguish.
This chapter's own Ticket 4 (right tool then wrong tool at the last step),
Ticket 3 (right tool, wrong argument), and Ticket 6 (right tools, wrong
order) are each a clean, isolated example of exactly one of the three
failing while the other two hold.

**Red flag:** Collapses all three into one vague "the agent made a
mistake" description without naming which specific dimension -- tool
choice, arguments, or order -- actually failed.

**Follow-up:** "Could a trajectory pass all three of these checks and still
be a bad trajectory?" (Answer: yes -- it could still be inefficient
[extra, redundant steps], or technically correct but slower/more expensive
than necessary; tool-call correctness is necessary but not the complete
picture of trajectory quality.)

**What this proves:** Can name the specific failure surfaces rather than a
single undifferentiated "correctness" concept.

## 3. (Intermediate) A trajectory calls the right three tools in the right order, but one argument is wrong. Walk through how you'd score that step.

**Strong answer:** This is exactly Ticket 3: `look_up_order` and
`check_return_status` both match the gold trajectory exactly, and the
final `issue_refund` call uses the right tool with the right `order_id` and
`reason`, but the wrong `amount_usd` ($39.99 instead of $59.99). An
args-matching function scoring per-key exact equality gives this call an
`args_match_score` of 0.667 (2 of 3 keys correct), which falls below a
0.999 "CORRECT" threshold and gets classified `WRONG_ARGS` rather than
`CORRECT` or `WRONG_TOOL` -- the tool choice and order were both right, only
the argument value was wrong, and the classification should say exactly
that rather than lump it in with a completely wrong tool call.

**Red flag:** Scores the whole trajectory as simply "failed" without
identifying which specific call, and which specific argument, was
responsible -- this loses the actionable detail a team would need to fix
the actual root cause (in this case, likely a miscalculation upstream of
the tool call itself).

**Follow-up:** "Should a one-cent rounding difference in a refund amount be
scored the same way as a $20 error?" (Answer: not necessarily -- this
chapter's own exact-match `args_match_score` treats them identically,
disclosed explicitly as a real limitation; a production system would likely
add a numeric tolerance band for currency fields rather than require exact
floating-point equality.)

**What this proves:** Can walk through a concrete scoring mechanism step by
step rather than describing "argument correctness" only in the abstract.

## 4. (Intermediate) Explain the difference between "task completion rate" and "tool-call precision," using a case where they'd disagree.

**Strong answer:** Task completion rate asks whether the trajectory, taken
as a whole, reached the CORRECT final outcome for the ticket. Tool-call
precision asks, of all the calls the agent actually made, what fraction
were individually correct (right tool, right args, correctly aligned to a
real gold step). Ticket 6 shows them disagreeing directly: task completion
is `True` (the correct refund amount was, in fact, issued, on an order that
really did have a received return) while that ticket also contributes an
order-dependency violation and a step misclassified as `WRONG_TOOL` in the
per-step report -- a "correct outcome" trajectory that still has real
process problems underneath it. Averaged across the whole 8-ticket batch,
task completion rate came out to 0.500 while tool-call precision came out
to 0.714 -- different numbers, from different questions, that a single
blended trajectory score would erase.

**Red flag:** Treats "task completion" and "tool-call correctness" as two
names for the same underlying thing, unable to describe a case where one
is high and the other is low (or vice versa).

**Follow-up:** "Which of the two would you weight more heavily for a
launch decision, and why might that answer change by use case?" (Answer:
depends on the cost of process risk vs. outcome risk for that specific
system -- a system with irreversible actions [issuing a real refund] may
need to gate hard on trajectory-level order violations even when outcomes
look fine, since a lucky correct outcome today doesn't guarantee the same
out-of-order pattern stays lucky on the next ticket.)

**What this proves:** Understands these as genuinely separate axes of
evaluation, not two words for the same measurement, and can reason about
when each one matters more.

## 5. (Senior) Design a dependency/order-violation checker for a multi-tool agent. What does it need to compare that a step-by-step trajectory classifier does not?

**Strong answer:** It needs to compare RELATIVE POSITIONS of specific tool
calls for the SAME underlying entity (e.g., the same `order_id`),
independent of whether those calls happen to be correctly aligned to a gold
trajectory by name. This chapter's own `order_violations()` function
implements exactly this: for a rule like "`check_return_status` must occur
before `issue_refund`" for the same `order_id`, it directly compares call
positions in the ACTUAL trajectory, never consulting the LCS-based
alignment used elsewhere. This chapter found a real, disclosed reason this
independence matters: its own `classify_trajectory()` step classifier
mislabeled Ticket 6's order problem as a `WRONG_TOOL` substitution (because
the LCS alignment happened to leave two identically-named
`check_return_status` calls unmatched by picking a different, equally
valid length-2 common subsequence), while the independent
`order_violations()` check correctly flagged it as an order violation
regardless.

**Red flag:** Proposes detecting order violations purely by comparing the
aligned step labels from a general-purpose trajectory classifier, without
recognizing that the classifier's own alignment choices can obscure a pure
ordering problem.

**Follow-up:** "Why not just fix the alignment algorithm to always prefer
the 'correct' pairing?" (Answer: for name-only LCS alignment, "correct" is
ambiguous when multiple equally-long common subsequences exist and the
names alone don't disambiguate which occurrence maps to which -- a
dedicated order-violation check that operates on raw positions sidesteps
the ambiguity entirely rather than trying to out-guess it.)

**What this proves:** Can reason about why a single algorithm's internal
representation (alignment) can silently distort a downstream label, and
designs an independent, purpose-built check for the specific property that
actually matters (order) rather than trusting one general classifier for
everything.

## 6. (Senior) A live 3B-parameter model produces a syntactically perfect tool call that skips a required verification step. Is this a tool-calling reliability problem?

**Strong answer:** It's two separate questions with two separate answers.
JSON-syntax/schema reliability: yes, reliable -- this chapter's own live
`llama3.2:latest` call produced a correctly-schema'd `escalate_to_human`
call with valid arguments on the first attempt, no malformed JSON, no
invented tool or argument names. Tool-call SELECTION/strategy reliability:
no -- the same call skipped both `check_return_status` and `look_up_order`
that its own system prompt explicitly required before deciding anything,
scored `EXTRA_STEP` plus two `MISSING_STEP` flags against the ticket's own
gold trajectory. These are genuinely different failure surfaces: a model
can be perfectly reliable at PRODUCING a valid tool call while being
unreliable at CHOOSING the right one, or the right sequence of them, at a
given decision point.

**Red flag:** Treats "the model can call tools" (syntax) as equivalent to
"the model calls tools correctly" (strategy/selection), collapsing two
different reliability questions into one pass/fail verdict.

**Follow-up:** "This chapter's call took 432.7 seconds to return -- far
slower than prior chapters' own live-call latencies. What does that tell
you, and what doesn't it tell you?" (Answer: it's consistent with this
sandbox's own documented intermittent-hang pattern on cold model loads, and
is a real, disclosed operational finding worth budgeting for; it does NOT
by itself tell you anything about the tool-calling SELECTION quality of
the response once it arrives -- latency and correctness are independent
axes here too.)

**What this proves:** Distinguishes syntax reliability from selection/
strategy reliability as genuinely separate questions about a tool-calling
model, rather than treating "did it produce valid JSON" as the whole
tool-calling reliability question.

## 7. (Architect) Design a combined agent-trajectory eval gate. What checks would you require, and why keep them as separate PASS/FAIL signals rather than one blended trajectory score?

**Strong answer:** Require at minimum: (1) task completion rate, checked
against the CORRECT final outcome for each case, not against whether a
resolving-shaped action merely occurred; (2) tool-call precision, the
fraction of calls actually made that were fully correct (right tool, right
args, correctly aligned); and (3) a hard zero-tolerance floor on
dependency/order violations for any rule the business considers
non-negotiable (e.g., never refund before verifying a return). Keep them
separate because they catch genuinely different failure modes that a
single blended score would erase: this chapter's own Ticket 6 is a task
that COMPLETED correctly while VIOLATING an order dependency, and a team
that only looked at a blended pass rate would never see the process risk
sitting underneath an apparently clean outcome. Reported this way against
Stormridge's own 8-ticket batch -- task completion 0.500 (floor 0.80),
tool-call precision 0.714 (floor 0.90), 2 order violations (max 0) -- all
three FAIL, verdict HOLD, with each failure mode individually visible and
actionable on its own.

**Red flag:** Proposes a single weighted "trajectory quality score"
combining completion, precision, and order compliance into one number,
losing visibility into whether a HOLD verdict is driven by wrong outcomes,
wrong mechanics, or a compliance violation riding along on lucky correct
outcomes.

**Follow-up:** "A team wants to ship because task completion 'only just
missed' its floor at 0.75 against a 0.80 bar. What do you say?" (Answer:
a near-miss on task completion specifically means a real, material fraction
of cases are still reaching the wrong outcome -- the same discipline this
course's every prior task-type gate has modeled against rounding a
near-miss up to a ship decision.)

**What this proves:** Can design a composable, per-failure-mode gate for
the agent/tool-use task family specifically, and treats a HOLD verdict as
informative diagnosis rather than an obstacle to argue past.

## 8. (Architect) This chapter's own step classifier had a real, disclosed bug: it mislabeled a pure ordering problem as a wrong-tool substitution. How should that change how you trust an evaluation harness you build yourself?

**Strong answer:** Building the eval harness does not make its output
ground truth -- the same skepticism this course applies to LLM judges
(Chapter 5's entire Judge Validation Recipe) applies equally to
hand-written heuristic code. This chapter's own `classify_trajectory()`
function, when its LCS-based name-only alignment left two identically-named
`check_return_status` calls unmatched at different positions (because a
different, equally-valid length-2 common subsequence was chosen first),
labeled the mismatch `WRONG_TOOL` even though the tool names were
identical -- the real problem was pure ordering, correctly caught instead
by an independent `order_violations()` function that never consults the
alignment at all. The practical lesson: run every non-trivial eval function
against real data and READ the output line by line rather than assuming a
correctly-written algorithm produces correctly-labeled results; and design
independent, single-purpose checks for the specific failure modes that
matter most (here, order) rather than routing every correctness question
through one general-purpose classifier and trusting its labels blindly.

**Red flag:** Treats "I wrote the eval code myself, so I know it's
correct" as a substitute for actually running it against real trajectories
and inspecting the output, or assumes a bug found in one's own evaluation
tooling is a one-time embarrassment to quietly patch rather than a
structural reminder to keep verifying.

**Follow-up:** "Would adding more example trajectories to the test suite
have caught this bug before it shipped?" (Answer: only if the test suite
specifically included a case with a repeated tool name at swapped
positions, like Ticket 6 -- which is exactly why running real, varied data
through an eval function and reading its actual output, not just checking
that it runs without crashing, is what surfaces this class of bug.)

**What this proves:** Applies this course's own foundational lesson --
metrics and judges need independent validation, not blind trust -- to the
eval-BUILDING process itself, not just to the systems being evaluated.

## Strategy Tips

- Ground every answer in this chapter's own numbers: the naive 87.5%
  "resolved" rate vs. the real 50% task completion rate; Ticket 3's 0.667
  args-match score; Ticket 6's order violation riding along on an otherwise
  "completed" task; the 15/21 (0.714) tool-call precision and 15/24 (0.625)
  recall across the 8-ticket batch; the live `llama3.2:latest` call's
  syntactically valid but strategically premature `escalate_to_human`
  response (432.7 seconds); and the combined gate's HOLD verdict (all three
  checks failed).
- Always separate "an action happened" (the naive proxy) from "the right
  action happened, correctly, in the right order" (this chapter's actual
  subject) -- interviewers probe for whether you reflexively ask what a
  resolution-shaped trajectory might be hiding, not just whether you can
  define "tool-call correctness."
- For senior/architect questions, be ready to name the concrete mechanism
  (LCS-based name alignment, per-key argument matching, an independent
  order-violation checker comparing raw positions, a full-trajectory
  outcome check) rather than just the vocabulary term -- and be ready to
  discuss this chapter's own disclosed classifier bug as a worked example
  of why an eval harness needs the same skepticism as the system it
  evaluates.
