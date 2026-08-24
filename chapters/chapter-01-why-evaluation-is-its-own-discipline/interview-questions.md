# Chapter 1 Interview Questions: Why Evaluation Is Its Own Discipline

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) What's the difference between a metric being "reliable" and a metric being "valid"?

**Strong answer:** Reliable means the metric gives the same score on the
same input every time — it's consistent and repeatable. Valid means the
score actually tracks the quality a human would recognize. A metric can
be perfectly reliable and almost entirely invalid at once — exact-match
scoring on an open-ended generation task returns the same low score
every time, consistently, while telling you almost nothing about
whether the output is actually good.

**Red flag:** Treats "the script runs the same way every time" as proof
the score means something.

**Follow-up:** "Give an example of a metric that's valid but not
reliable — noisy but roughly on-target."

**What this proves:** Understands this course's central distinction
between two genuinely different properties that both get called
"accuracy" casually.

---

### 2. (Beginner) In the lesson's hook, why did ClaimBrief's outputs score 0% even though most of them were genuinely good summaries?

**Strong answer:** The team scored the outputs with exact string
matching against a single human-written reference summary, but a
summarization task doesn't have one correct string — a faithful
paraphrase is just as correct as the reference wording. Exact match
demanded character-for-character identity, which almost never happens
even between two equally good summaries, so the metric returned near-
total failure regardless of actual quality.

**Red flag:** Assumes the 0% score means the model was actually broken,
without questioning whether the metric fit the task.

**Follow-up:** "What would you check before trusting any evaluation
score, even one that looks dramatic?"

**What this proves:** Separates "the number is bad" from "the metric
measuring that number is wrong for this task" — the exact distinction
this chapter's checklist is built around.

---

### 3. (Intermediate) Walk through why a word-overlap metric like a ROUGE-style F1 score is an improvement over exact match, but still isn't enough on its own.

**Strong answer:** Word-overlap scoring gives partial credit for shared
vocabulary instead of demanding an identical string, so it produces
real, graded signal instead of exact match's near-total, meaningless
failure — a genuine improvement. But it still measures shared words, not
shared meaning: this chapter's own live example showed a claim with a
fabricated hospital-visit detail scoring 0.61, statistically
indistinguishable from several genuinely faithful claims in the same
0.59-0.80 range, because the fabricated sentence reused enough ordinary
words from the reference to look unremarkable.

**Red flag:** Treats a higher, more "reasonable-looking" average score
as proof the metric is now valid, without checking whether it can
actually catch a real error.

**Follow-up:** "What would you add to the evaluation dataset to actually
test whether a metric catches a fabrication?"

**What this proves:** Understands that "better than the last metric" and
"actually valid for the task" are different claims — improvement isn't
the same as sufficiency.

---

### 4. (Intermediate) A teammate says "we switched from exact match to an LLM judge, so our evaluation is solid now." What's the gap in that reasoning?

**Strong answer:** An LLM judge is a real improvement over a purely
mechanical metric, but it isn't automatically trustworthy just because
it "understands" language better. This chapter's own live judge run
scored a claim with a fabricated hospital-visit detail 4 out of 5, and
its stated reason never mentioned the actual fabrication at all — a real
miss from a model given a one-line rubric and no calibration against
human labels. Switching metrics without validating the new one against
real human judgment just trades one kind of unverified trust for
another, more convincing-looking one.

**Red flag:** Treats "we use an LLM now" as inherently more trustworthy
than a simpler metric, without asking whether it was ever checked
against human judgment.

**Follow-up:** "What's the minimum you'd want to see before trusting an
LLM judge with a rollout decision?"

**What this proves:** Understands that judge design and validation
(Module 3) is its own discipline, not an automatic upgrade from
switching tools.

---

### 5. (Senior) A team reports "our evaluation metric agreed with human reviewers on 89% of examples" and wants to ship based on that number. How do you respond?

**Strong answer:** Ask whether that 89% is raw agreement or a
chance-corrected statistic like Cohen's kappa — they are not the same
thing, and this chapter's own live example showed exactly why: 89% raw
agreement between a judge and a human reviewer produced a kappa of
0.00, because the judge almost never varied its verdict, so it matched
the human's mostly-one-sided distribution by default rather than by
actually tracking judgment on the cases that mattered. Raw agreement can
look strong precisely when a metric has failed to catch the rare, high-
stakes disagreement a rollout decision most needs it to catch.

**Red flag:** Accepts a raw agreement percentage at face value as
sufficient evidence to ship.

**Follow-up:** "If kappa came back near zero despite high raw agreement,
what would you do next before shipping?"

**What this proves:** Can apply real statistical skepticism to a
seemingly strong number, not just repeat back "89% sounds good."

---

### 6. (Senior) How would you explain to a skeptical engineering manager why "we have an evaluation harness now" doesn't automatically mean a team's evaluation is trustworthy?

**Strong answer:** A harness makes evaluation repeatable and automated,
but repeatable and automated aren't the same as valid. A harness can
run the exact same broken metric a thousand times a day, producing a
clean-looking dashboard full of confidently wrong numbers. What actually
makes evaluation trustworthy is whether someone checked, on purpose,
that the metric computes what they actually care about, tested it
against cases designed to break it, and measured — not assumed — its
agreement with real human judgment. A harness is necessary
infrastructure; it isn't a substitute for that validation work.

**Red flag:** Argues that having any automated evaluation process is
sufficient, without naming validity as a separate concern.

**Follow-up:** "Give a concrete example of a well-built harness running
an invalid metric, and what that would look like in production."

**What this proves:** Can communicate the real, structural difference
between evaluation infrastructure and evaluation validity to a
non-specialist stakeholder.

---

### 7. (Architect) Design an org-wide "metric readiness" gate that any team's evaluation metric must pass before it's trusted for a rollout decision. What does it check, and why?

**Strong answer:** Frame the gate around the Metric Validity Checklist
as concrete, checkable criteria: (1) a written statement of what quality
property the metric is meant to measure; (2) a written, precise
definition of what the metric actually computes; (3) an explicit
comparison showing (1) and (2) are the same property, not just
similarly named; (4) evidence the metric was run against a dataset
containing cases specifically designed to break it (fabrications,
edge cases, adversarial paraphrases), with results reviewed; (5) a
computed, chance-corrected agreement statistic (Cohen's kappa or
equivalent) against a real human-labeled sample, with a minimum
threshold. Make it a checklist a team self-attests against with
evidence (a link to the breaking-case results, the kappa computation),
not a subjective sign-off, with a documented exception process for
genuinely low-stakes uses.

**Red flag:** Proposes a vague "review board" with no concrete,
checkable criteria, or a gate so heavy every team needs an exception.

**Follow-up:** "How would this gate differ for a low-stakes internal
tool versus a customer-facing rollout decision?"

**What this proves:** Architect-level judgment — turns a mental model
into an enforceable, proportionate organizational process.

---

### 8. (Architect) A leadership team asks: "we already have a working evaluation harness from `ai-engineering-for-everyone`'s playbook — isn't our evaluation handled?" How do you explain what that doesn't cover?

**Strong answer:** That playbook (Module 3: golden set, LLM-as-judge,
regression gate) teaches enough evaluation discipline to ship one
pipeline safely — a real, necessary foundation. It doesn't teach the
statistical rigor for knowing whether a score delta is real or noise,
a developed taxonomy of judge bias and mitigation beyond a first-pass
warning, golden-set sampling and sizing methodology, inter-annotator
agreement statistics for the human labels a judge gets calibrated
against, or task-type-specific methodology for classification, RAG,
multi-turn, or agentic evaluation. This chapter's own comparison would
have passed a basic harness-exists check — a real dataset, a real
script, a real judge — while still missing a fabricated detail and
resting on an agreement number that fell apart the moment it was
computed properly. Neither gap shows up unless someone specifically
checks for it.

**Red flag:** Claims a working harness from the production-engineering
playbook already covers statistical rigor, judge validation depth, or
task-type-specific methodology.

**Follow-up:** "Where in your org's existing evaluation process would
you insert a metric-validity check, and who owns re-validating it as the
underlying model or prompt changes?"

**What this proves:** Can position this course's discipline correctly
relative to its closest neighbor without conflating "a harness exists"
with "the harness's own metrics are valid."

## Strategy Tips

- Ground every answer in a specific, checkable mechanism (a computed
  kappa, a named breaking case), not just the word "validation."
- For senior/architect questions, always name a concrete trade-off or
  a specific number from this chapter's own live results — interviewers
  probe past the label.
- If you're new to engineering interviews: it's fine to think out loud
  by naming what the metric actually computes first, then asking
  whether that matches the real goal — the exact reasoning this
  chapter's walkthrough modeled.
