# Chapter 2 Interview Questions: Metrics That Measure What You Think They Measure

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) A teammate says "we're using cosine similarity now instead of exact match, so our metric is valid." What's wrong with that reasoning?

**Strong answer:** Moving from exact match to a similarity-based metric is
a real step forward for open-ended tasks, but "more sophisticated
technique" and "validated metric" are different claims. This chapter's
own live example showed a cosine-similarity metric scoring a
completely genre-inverted book blurb (0.62) inside the same range as
several genuinely faithful blurbs (0.65-0.85) — the metric sounded like
the validated choice and had never actually been checked against real
human judgment.

**Red flag:** Treats "we switched to a smarter-sounding metric" as
equivalent to "we validated our metric."

**Follow-up:** "What would you need to see before trusting that cosine
similarity score with a rollout decision?"

**What this proves:** Separates a metric's apparent sophistication from
whether it was actually validated — this chapter's central distinction.

---

### 2. (Beginner) Why was exact match actually the *right* metric for BlurbCraft's genre-tagging task, even though it was the wrong metric for ClaimBrief's summaries in Chapter 1?

**Strong answer:** Genre tagging is a genuinely closed-answer task — each
book has one correct genre label from a fixed taxonomy, so demanding an
exact match is appropriate. ClaimBrief's summaries had no single correct
string; a faithful paraphrase is just as correct as the reference
wording. Exact match isn't a bad metric in general — it's the right tool
for closed-answer tasks and the wrong tool for open-ended generation.

**Red flag:** Concludes "exact match is bad" or "exact match is good" as
a blanket rule instead of asking what shape the task actually has.

**Follow-up:** "What's the task-shape tell that a metric needs to give
partial credit instead of a strict pass/fail?"

**What this proves:** Understands that metric validity is task-relative,
not a property of the metric alone.

---

### 3. (Intermediate) Walk through how you would validate a candidate metric against human judgment before trusting it for a new task.

**Strong answer:** Collect a small set of real outputs, get real human
quality ratings on each one (not a spot check — a recorded number per
item), then compute a real correlation statistic (Pearson r or
equivalent) between the candidate metric's scores and those human
ratings on the same items. This chapter's own cosine-similarity metric
correlated at only 0.50 with human ratings — a real, computed number
that should have blocked a rollout, not a percentage eyeballed off a
dashboard.

**Red flag:** Describes "checking a few examples look reasonable" as
validation, without naming an actual statistic.

**Follow-up:** "What correlation strength would you consider strong
enough to trust a metric unsupervised, and why?"

**What this proves:** Can operationalize "validate the metric" into a
concrete, repeatable procedure, not just a phrase.

---

### 4. (Intermediate) Your team has two candidate metrics for the same task. How do you decide which one to use?

**Strong answer:** Compute both candidates' correlations against the same
set of real human judgments and compare the numbers directly — don't
assume the newer, more expensive, or more "AI-sounding" one automatically
wins. This chapter's own comparison found a targeted LLM judge
correlating at 0.78 against human quality ratings, notably stronger than
a general-purpose cosine-similarity metric at 0.50 on the same nine
items — not because judges are inherently superior, but because the
judge's rubric named the specific failure mode (plot/genre
misrepresentation) that mattered for this task.

**Red flag:** Picks a metric based on which one sounds more advanced or
was harder to build, without comparing measured correlations.

**Follow-up:** "What would make you distrust even a metric that
correlated well on your validation sample?"

**What this proves:** Applies the recipe's step 4 (compare candidates
honestly) rather than defaulting to intuition about sophistication.

---

### 5. (Senior) A metric correlates at 0.85 with human judgment on your validation sample. Is it now safe to ship? What else would you check?

**Strong answer:** A strong correlation on a static validation sample is
necessary but not sufficient. Check whether the metric can be gamed —
whether an optimization loop or a motivated author could increase the
score without actually improving quality. This chapter's own
demonstration showed a metric's score moving from 0.62 to 0.75 just by
reusing more of a reference's exact vocabulary, with the actual
misrepresentation never corrected — a real instance of Goodhart's Law
(specification gaming), where a proxy metric is satisfied without the
intended outcome being achieved. A metric that's valid today can still
be gamed once people or systems start optimizing against it, which is
why re-validation has to be ongoing, not a one-time gate.

**Red flag:** Treats a single strong correlation number as a permanent,
one-time clearance.

**Follow-up:** "How would you design a monitoring process to catch a
metric drifting into gameable territory over time?"

**What this proves:** Understands validation as an ongoing discipline,
not a one-time checkbox — the gap between "validated once" and
"trustworthy in production."

---

### 6. (Senior) How would you explain to a skeptical PM why "our evaluation metric uses embeddings now" doesn't automatically mean it catches every kind of failure?

**Strong answer:** Embedding-based and similarity-based metrics
fundamentally measure topical/semantic closeness — how much two pieces
of text are "about" the same thing. That is a different property from
factual correctness or genre/tone accuracy. This chapter's own example
showed a blurb that inverted a book's entire genre and premise (embezzlement
reframed as a heartwarming reconciliation) still scoring inside the
faithful range on a similarity metric, because both texts stayed
topically close — same characters, same setting, same general subject
matter. A metric built to detect "different topic" structurally
struggles to catch "same topic, opposite claim." Naming that limitation
explicitly, rather than trusting the metric's name to imply it catches
everything, is the point.

**Red flag:** Argues "embeddings understand meaning" as if that settles
whether the metric catches a specific class of failure, without
naming what kind of similarity the metric actually measures.

**Follow-up:** "What kind of failure would you expect a similarity-based
metric to miss even after it's properly validated?"

**What this proves:** Can explain a metric's structural blind spot to a
non-specialist without either overselling or dismissing the technique.

---

### 7. (Architect) Design a metric-selection standard for an organization with a dozen different LLM-powered features, each with a different task shape. What does it require, and why?

**Strong answer:** Require, per feature: (1) an explicit task-shape
classification (closed-answer, extraction, or open-ended generation)
with the metric family matched to it, not defaulted to whatever the last
feature used; (2) a documented correlation between the chosen metric and
a real human-labeled validation sample, with a minimum threshold before
production use; (3) for any feature with more than one plausible metric
candidate, a documented side-by-side comparison of correlations, not a
single default choice; (4) a documented attempt to game the chosen
metric before shipping, with the result recorded either way; (5) a
scheduled re-validation cadence, since a metric validated once against a
static sample can still be gamed or drift once real usage and real
optimization pressure hit it. Make the standard self-attested with
evidence attached (the correlation computation, the gaming attempt), not
a subjective sign-off, with a lighter-weight path for genuinely
low-stakes internal features.

**Red flag:** Proposes a single metric family as an org-wide default
regardless of task shape, or a validation process with no re-validation
cadence.

**Follow-up:** "How would this standard change for a feature where the
cost of a metric's blind spot is much higher than usual (e.g. a
customer-facing legal or medical claim)?"

**What this proves:** Architect-level judgment — turns the recipe into
an enforceable, proportionate, org-wide process rather than a single
project's habit.

---

### 8. (Architect) A stakeholder says "we already validated our LLM judge against human labels once, six months ago — we're covered." What's the gap?

**Strong answer:** A validation result is only as current as the
distribution of outputs it was measured against. If the underlying
model, prompt, or user population has changed since that validation
pass, the metric's real-world correlation with human judgment may no
longer match the number from six months ago — and if anyone has been
optimizing prompts or outputs against that metric's score in the
meantime, this chapter's own Goodhart's Law demonstration shows exactly
how a metric can be gamed without anyone deliberately trying to cheat,
just by iterating toward whatever scores well. "Validated once" answers
whether the metric was ever trustworthy; it doesn't answer whether it
still is. The fix is a scheduled re-validation cadence and monitoring
for the metric's own score distribution drifting in ways that suggest
gaming or model change, not a permanent stamp of approval.

**Red flag:** Treats a past validation result as a permanent guarantee
with no re-validation trigger tied to model changes, prompt changes, or
usage drift.

**Follow-up:** "What signal in your production metrics would tell you a
validated metric needs to be re-validated right now, before the next
scheduled check?"

**What this proves:** Understands validation as time-bound evidence, not
a one-time certificate — sets up Module 3's judge-drift material and
Module 6's infrastructure/monitoring chapters.

## Strategy Tips

- Ground every answer in a specific, computed number from this chapter's
  own results (0.50 vs. 0.78, the 0.62-to-0.75 gaming jump), not just
  the word "validation."
- For senior/architect questions, always distinguish "validated once" from
  "trustworthy right now" — interviewers probe for whether you treat
  validation as ongoing or as a one-time gate.
- If you're new to engineering interviews: it's fine to start by naming
  the task's shape first, then asking whether the metric family actually
  fits it — the same order this chapter's recipe uses.
