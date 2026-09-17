# Interview Questions: Evaluating Generation, RAG, and Multi-Turn Systems

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves.

## 1. (Beginner) A RAG assistant scores 4.75/5 on an LLM-judge relevance check. Is it safe to ship? What else would you check?

**Strong answer:** No -- relevance measures whether an answer sounds like
it addresses the question, not whether its claims are actually true.
Mossvale Regional Library Network's StackFinder hook scored exactly this
range (4.75/5 mean relevance) while fabricating a $0.25/day late-fee
schedule the library doesn't charge and inventing a $12 passport-photo
service the retrieved passage never mentioned. Before shipping, run a
faithfulness/groundedness check: decompose each answer into its individual
claims and verify each one against the retrieved context, independent of
the relevance score.

**Red flag:** Treats a high relevance score as sufficient evidence of
overall answer quality, with no question about whether the answer's claims
are actually grounded in anything real.

**Follow-up:** "Could an answer score high on BOTH relevance and
faithfulness and still be a bad answer?" (Answer: yes -- it could still be
poorly written, incomplete, or violate a tone/format requirement; relevance
and faithfulness cover fabrication and topicality specifically, not every
possible quality dimension.)

**What this proves:** Understands that relevance and faithfulness are
different, independently-measured properties, not recalls the phrase
"check for hallucinations" without a concrete mechanism.

## 2. (Beginner) What does RAGAS's faithfulness metric actually compute, step by step?

**Strong answer:** Three steps, per RAGAS's own documentation: (1) claim
decomposition -- extract all individual claims made within the response;
(2) verification -- assess whether each claim can be inferred from the
retrieved context; (3) scoring -- Faithfulness Score = (claims supported by
context) / (total claims in response). This chapter's own self-implemented
version follows the same three-step shape with a simpler lexical-overlap
verification step instead of RAGAS's own LLM-based entailment check: on
the <code>late_fee</code> item, both of the answer's two claims failed
verification against a context that says the opposite, producing a real,
computed 0.000.

**Red flag:** Describes faithfulness as "checking if the answer is true"
in the abstract, without naming claim decomposition as the specific
mechanism that makes per-claim fabrication visible instead of averaged
into one holistic judgment.

**Follow-up:** "Why decompose into claims at all, instead of scoring the
whole answer as faithful or not faithful in one shot?" (Answer: a
multi-sentence answer can have some true claims and some fabricated ones;
scoring the whole answer as a single unit would either give partial credit
with no visibility into WHICH claim was fabricated, or an all-or-nothing
score that's too harsh on an otherwise-correct answer with one small
addition.)

**What this proves:** Can explain a specific metric's actual computation,
not just its name or purpose.

## 3. (Intermediate) A lexical-overlap faithfulness checker marks a factually WRONG claim as "supported." What likely went wrong, and how would you catch it?

**Strong answer:** Negation blindness -- the checker counts shared words
without checking whether they're attached to a negation. This chapter's
own <code>programs_registration</code> item demonstrates it directly: the
context says "no registration required," the answer says "registration is
required," and the two share enough overlapping words ("registration,"
"required") to clear a 0.5 overlap threshold at a computed 0.643 ratio --
scored 1.000 faithful despite directly contradicting the source. Catching
this specifically requires either a real NLI (natural-language-inference)
model that reasons about entailment rather than word overlap, or at
minimum a negation-cue comparison that checks whether the SAME referenced
fact carries matching negation on both sides -- a nontrivial alignment
problem a simple global negation-word count doesn't solve, since a longer
context passage may contain unrelated negations elsewhere.

**Red flag:** Proposes fixing this by just adding "not," "no," and "never"
to a stopword-removal exclusion list, without recognizing that fixing
negation blindness requires comparing WHERE the negation applies, not
just whether negation words are present anywhere in the text.

**Follow-up:** "This chapter's own live Ollama call showed the mirror-image
problem -- a TRUE claim getting flagged as unsupported. What caused that
one?" (Answer: heavy paraphrase -- the model's real answer used different
wording ("do not belong to the donor in the first place") than the context
("are not returned to the donor"), dropping lexical overlap to 0.20-0.44,
below the 0.5 threshold, despite being substantively correct.)

**What this proves:** Understands lexical-overlap faithfulness checking as
a real but limited heuristic with named, predictable failure directions in
BOTH directions (false negative on paraphrase, false positive on negation
flips), not an infallible ground-truth oracle.

## 4. (Intermediate) Explain RAGAS's own answer relevancy metric and why it deliberately excludes factual accuracy.

**Strong answer:** RAGAS's own documentation states the metric "measures
how relevant a response is to the user input," and computes it by having
an LLM generate several synthetic reverse-questions from the answer, then
averaging the embedding cosine similarity between those generated
questions and the real original question. It deliberately excludes
factual accuracy because relevance and faithfulness are answering two
different questions: "does this response address what was asked" versus
"is what it says actually true." Conflating them into one score would make
it impossible to distinguish this chapter's own <code>passport_photos</code>
item (relevance 0.588, coverage 1.000 -- uses every word in the question --
while faithfulness is 0.000, a complete fabrication) from
<code>checkout_limit</code> (faithfulness 1.000, fully grounded, while
relevance is 0.000, a complete non-answer) -- two opposite failure modes
that would land near the same middle-of-the-range blended score.

**Red flag:** Cannot explain WHY excluding factual accuracy from relevance
is a deliberate design choice rather than an oversight, or conflates
"relevant" with "good" as if they were synonyms.

**Follow-up:** "If you could only ship ONE of faithfulness or relevance as
a launch gate, which would you pick for a customer-facing support bot, and
why?" (Answer: faithfulness, generally -- a faithful-but-irrelevant answer
is merely unhelpful, while a relevant-but-unfaithful answer actively
misleads the customer with false confidence; though the right answer
depends on the specific cost of each failure mode for the actual use
case.)

**What this proves:** Understands relevance as a specific, bounded metric
with a stated exclusion, and can reason about the practical tradeoff
between the two failure modes it's designed to keep separate from
faithfulness.

## 5. (Senior) Design a multi-turn coherence check for a conversational system. What can it catch that a per-turn faithfulness check cannot?

**Strong answer:** A per-turn faithfulness check verifies each turn's
claims against the retrieved context available AT that turn -- it cannot
catch a contradiction BETWEEN two turns, because turn 4's claim is never
compared against turn 2's own prior claim. A slot-consistency checker
closes this gap: track a small set of facts the assistant asserts across
turns (e.g., "is a late fee charged," "what is the checkout period"), and
flag when the same fact gets two different values later in the same
conversation. This chapter's own Conversation A demonstrates the exact
failure: turn 2 correctly states Mossvale's fine-free policy (no late
fees), turn 4 invents a $0.50/day fee -- each turn's own faithfulness check
against its own turn-level context could pass or fail independently, but
neither one, on its own, is designed to notice the two turns disagree with
each other. Coherence score dropped to 0.667, with the contradiction
explicitly identified (turn 0 vs. turn 1 in the assistant-turn index).

**Red flag:** Proposes running the SAME single-turn faithfulness check on
every turn and calling that "multi-turn evaluation," without adding any
mechanism that compares facts ACROSS turns.

**Follow-up:** "MultiChallenge, a 2025 benchmark, found even Claude 3.5
Sonnet reached only 41.4% accuracy on realistic multi-turn challenges
despite near-perfect scores on older single-turn-style benchmarks. Why
would a model that answers single questions well still struggle with
multi-turn coherence specifically?" (Answer: single-turn benchmarks test
whether a model CAN produce a correct answer given full context in one
shot; multi-turn coherence additionally requires the model to track and
stay consistent with its OWN prior commitments across a growing
conversation history, a distinct capability single-turn evaluation never
exercises.)

**What this proves:** Can design a mechanism specifically for the
cross-turn failure mode, and can connect it to real benchmark evidence
that this is a genuinely hard, underserved problem, not a hypothetical
edge case.

## 6. (Senior) A team measures goal completion by running a sentiment classifier on each conversation's FINAL turn. What's wrong with that, and what's the alternative?

**Strong answer:** Sentiment measures tone, not task completion. This
chapter's own Conversation C demonstrates the gap directly: its final
assistant turn -- "Sure, I can help with that! Is there anything else I can
look up for you today?" -- would likely score very positively on sentiment,
while the actual renewal was never confirmed, no new due date was stated,
and hold status was never checked. Goal completion, evaluated against a
concrete checklist run over the WHOLE conversation (not just the final
turn), correctly scored this conversation 0.000. The alternative is an
explicit per-task checklist of required outcomes (e.g., "stated_renewal_
outcome," "stated_new_due_date," "checked_hold_status"), each checked
against the full concatenated assistant-side text of the conversation, not
any single turn in isolation.

**Red flag:** Treats a positive final-turn tone as a reasonable PROXY for
successful task completion, without questioning whether tone and outcome
can diverge.

**Follow-up:** "Could a conversation have LOW sentiment on its final turn
but still have fully completed the goal?" (Answer: yes -- an assistant
correctly delivering unwelcome-but-accurate news, e.g. "unfortunately this
item can't be renewed because someone else has a hold on it," could score
negatively on sentiment while having fully and correctly completed the
actual task of answering the renewal question.)

**What this proves:** Distinguishes tone/sentiment from task completion as
clearly separate signals that can move independently in either direction,
and knows a concrete alternative mechanism (a full-transcript checklist),
not just the vocabulary term "goal completion."

## 7. (Architect) Design a combined launch gate for a RAG-plus-multi-turn system. What four checks would you require, and why keep them separate rather than blended?

**Strong answer:** Require at minimum: (1) faithfulness, with an explicit
floor, computed via claim decomposition against retrieved context per
answer; (2) relevance, with its own separate floor, deliberately NOT
blended with faithfulness, since the two catch opposite failure modes
(this chapter's own <code>passport_photos</code> vs. <code>checkout_limit</code>
items are the concrete proof -- averaging their scores would make both
look like unremarkable middling answers); (3) multi-turn coherence, a
slot-consistency check across every turn in a conversation, since a
per-turn faithfulness pass says nothing about whether two turns contradict
each other; and (4) goal completion, a checklist evaluated against the
FULL conversation transcript, since per-turn tone or fluency says nothing
about whether the underlying task was actually accomplished. Report all
four as separate PASS/FAIL checks feeding one transparent SHIP/HOLD
verdict, exactly as this chapter's own combined gate did on Mossvale's
data (0.800/0.511/0.833/0.500 against floors of 0.90/0.70/0.90/0.80 --
HOLD on all four, each failure mode individually visible and independently
actionable).

**Red flag:** Proposes a single blended "conversation quality score"
combining all four signals into one number, losing the visibility into
WHICH specific failure mode -- fabrication, non-responsiveness, cross-turn
contradiction, or unaccomplished task -- is actually driving a bad outcome.

**Follow-up:** "A team wants to ship because three of four checks are
'close to passing.' What do you say?" (Answer: 'close' on any one of these
four floors specifically means a real, named failure mode -- fabrication,
irrelevance, incoherence, or an unfinished task -- is still present at a
material rate; the gate exists precisely so a near-miss doesn't get
rounded up to a pass by the team that most wants to ship, the same
discipline this course's every prior task-type gate has modeled.)

**What this proves:** Can design a composable, per-failure-mode launch
gate for the full generation/RAG/multi-turn task family rather than
reducing it to one number, and treats a HOLD verdict as informative rather
than a nuisance to argue past.

## 8. (Architect) How would you extend this chapter's faithfulness scorer from a lexical-overlap heuristic toward something closer to production-grade, and what would you NOT change?

**Strong answer:** Replace the lexical-overlap `claim_supported()` check
with a real NLI (natural-language-inference) model or an LLM-judge call
that reasons about entailment -- this directly fixes both disclosed
failure directions from this chapter (negation blindness marking a
contradicted claim as "supported"; paraphrase sensitivity marking a
substantively true claim as "unsupported"). What should NOT change is the
overall three-step shape RAGAS itself defines: claim decomposition first,
then per-claim verification, then an aggregate score as the fraction
supported -- because the per-claim visibility is what makes a fabrication
findable at all, independent of which verification mechanism sits inside
step two. A production system would also keep the cheap lexical version as
a fast first-pass filter (per this chapter's own live-call disclosure) and
route only borderline or failing items to the more expensive NLI/LLM-judge
second pass, rather than running the expensive check on every single item.

**Red flag:** Proposes replacing the entire pipeline with a single
end-to-end LLM-judge call on the whole answer, discarding claim
decomposition -- this reintroduces exactly the "one holistic judgment"
problem the decomposition step was built to avoid, even if the underlying
verification model is more capable.

**Follow-up:** "What's the cost tradeoff of running an NLI model or
LLM-judge on every claim in every answer, at production scale, and how did
this chapter's own hint at a fix address it?" (Answer: real latency and
compute cost per claim, multiplied across every answer in a high-volume
system; this chapter's own live-testing disclosure suggests using the cheap
lexical check as a first-pass filter and only escalating borderline/failing
items to the more expensive check, rather than running the expensive check
universally.)

**What this proves:** Can reason about which part of an evaluation
pipeline's architecture is load-bearing (claim decomposition) versus which
part is a swappable, cost/accuracy tradeoff (the verification mechanism),
and designs for production cost constraints rather than assuming unlimited
compute per evaluated item.

## Strategy Tips

- Ground every answer in this chapter's own numbers: StackFinder's 4.75/5
  relevance-only mean vs. 0.800 mean faithfulness; the
  <code>passport_photos</code> (relevance 0.588, faithfulness 0.000) and
  <code>checkout_limit</code> (faithfulness 1.000, relevance 0.000)
  divergence pair; the negation-blindness result (<code>programs_
  registration</code>, 0.643 overlap, wrongly scored 1.000 faithful); the
  live Ollama call's paraphrase-driven false-fabrication-flag (0.44 and
  0.20 overlap on a substantively correct answer); Conversation A's
  coherence score (0.667, a real cross-turn contradiction); Conversation
  C's goal completion score (0.000, despite a friendly final turn); and
  the combined gate's HOLD verdict (all four checks failed).
- Always separate "sounds like a good answer" (relevance) from "is
  actually grounded in the source" (faithfulness) -- interviewers probe
  for whether you reflexively ask what's hiding behind a fluent, on-topic-
  sounding response, not just whether you can define either term.
- For senior/architect questions, be ready to name the concrete mechanism
  (claim decomposition, a lexical-overlap or NLI verification step,
  slot-consistency checking across turns, a full-transcript goal
  checklist) rather than just the vocabulary term -- that shows applied
  judgment, not memorized definitions.
