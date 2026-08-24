# Chapter 3 Interview Questions: Designing Golden Sets and Eval Datasets

Grouped by level — beginner, intermediate, senior, architect. Each includes
a strong answer, a red flag, a follow-up, and what the question actually
proves. This is the plain-text companion to `interview-questions.html`.

---

### 1. (Beginner) A teammate says "our metric correlated at r = 0.85 with human ratings, so our evaluation is solid." What question would you ask first?

**Strong answer:** What was that correlation computed against? This
chapter's own example showed a real, honestly-computed r = 0.85 that
still missed a real, safety-relevant regression, because the golden set
behind that number was 12/12 routine cases with zero representation of
three real case types making up 30% of production traffic. A strong
correlation only describes how well a metric tracks human judgment on
the specific items it was measured against — it says nothing about the
cases that were never included.

**Red flag:** Treats a correlation number as sufficient evidence on its
own, without asking what dataset produced it.

**Follow-up:** "How would you check whether that golden set actually
represents your real task distribution?"

**What this proves:** Separates "the metric is valid" (Chapters 1-2) from
"the dataset it was validated against is representative" (this
chapter's own distinction).

---

### 2. (Beginner) Why isn't "we have 30 examples now instead of 12" enough to call a golden set fixed?

**Strong answer:** Total size alone says nothing about composition. This
chapter's own 30-item stratified set passed its composition check (every
real stratum represented) but still failed its edge-case-coverage check
(one required category still had zero examples) and its per-stratum
sizing check (every individual stratum, including the largest, was still
under a defensible minimum-n floor). More examples only help if they're
distributed across what the task actually needs covered.

**Red flag:** Equates "more examples" with "better golden set" without
checking composition, edge-case coverage, or per-stratum sizing.

**Follow-up:** "What would you check besides total count before calling
a golden set ready?"

**What this proves:** Understands that dataset quality is
multi-dimensional (composition, edge cases, sizing, versioning), not a
single number.

---

### 3. (Intermediate) Walk through how you'd build a golden set for a new LLM feature from scratch.

**Strong answer:** Start by taxonomizing the task's real input
distribution from actual production data (or, pre-launch, the best
available proxy) — categories and their real or expected shares, not
convenience or assumption. Then stratify sampling across that taxonomy
with a minimum floor per stratum so rare-but-real categories don't round
to zero. Separately, build a required edge-case/adversarial checklist
and confirm real coverage of each category. Size each stratum against a
defensible minimum-n floor for the smallest quality difference you want
to be able to detect. Finally, version the set, check it for overlap
with any training data, and set a re-reconciliation cadence so the
taxonomy doesn't silently drift out of date.

**Red flag:** Describes "collect a bunch of good examples" without
naming taxonomy, stratification, edge cases, sizing, or versioning as
distinct steps.

**Follow-up:** "Which of those steps would you prioritize first if you
only had budget for two?"

**What this proves:** Can operationalize "build a golden set" into a
concrete, ordered, repeatable procedure.

---

### 4. (Intermediate) A stratified sample allocated proportionally to production traffic still let a rare category round to zero examples. What went wrong, and how do you fix it?

**Strong answer:** Pure proportional allocation at a small total size
mathematically rounds small shares toward zero — this chapter's own
example showed a 5% share rounding to roughly one item at a 20-item
total, and could round to zero at a smaller total or with a different
rounding rule. The fix is a minimum floor per stratum: allocate a fixed
minimum number of examples to every required stratum first, THEN
distribute whatever budget remains proportionally to production share.

**Red flag:** Proposes simply increasing the total sample size without
addressing the allocation rule itself, which would still round the
rarest categories down disproportionately.

**Follow-up:** "How would you decide what the minimum floor should be
for a given stratum?"

**What this proves:** Understands stratified sampling as a two-part
decision (allocation rule, not just total size) rather than a single
number.

---

### 5. (Senior) Your team's golden set passes every check you've built except one edge-case category is still missing. Ship now, or wait?

**Strong answer:** It depends on what that specific edge case represents
and what it costs to source a real example versus the cost of shipping
with a known, documented gap for a time-boxed period. This chapter's own
example treated a missing edge case as a concrete, named gap on a punch
list — not a blocker automatically, but not something to silently drop
from consideration either. The wrong answer is either extreme:
automatically blocking on any incomplete checklist item regardless of
stakes, or silently shipping without documenting exactly what's still
unverified and why. Report the gap explicitly, make the trade-off a
visible decision, and set a deadline for closing it.

**Red flag:** Treats "ship" and "wait" as the only two options, without
considering documenting a time-boxed, explicit gap as a real third path.

**Follow-up:** "How would your answer change if the missing edge case
were the exact failure mode that caused a prior incident?"

**What this proves:** Balances coverage completeness against real
shipping pressure without pretending either one doesn't matter.

---

### 6. (Senior) How would you explain to a skeptical engineering lead why a fine-tuning/eval leakage check matters, in one clear example?

**Strong answer:** If an example lives in both your fine-tuning training
set and your evaluation golden set, a model tuned on that example can
perform artificially well on it during evaluation — not because it
generalizes well, but because it has effectively already seen the
answer. This chapter's own versioning script found four real ID
collisions between a 30-item golden set and a fine-tuning batch; left
unchecked, any score computed on that golden set would be inflated by
exactly those four items, and nobody reviewing the score would know
which fraction of it was real generalization versus memorized overlap.

**Red flag:** Treats leakage as a theoretical concern rather than a
concrete, checkable structural property (ID overlap) worth verifying
directly.

**Follow-up:** "What would you do if you found leakage in a golden set
that's already been used to make three past ship/no-ship decisions?"

**What this proves:** Can translate an abstract methodology concern
("data contamination") into a specific, structural, checkable
mechanism.

---

### 7. (Architect) Design a golden-set governance standard for an organization maintaining a dozen different LLM features, each with its own golden set.

**Strong answer:** Require, per feature: (1) a documented taxonomy of
the task's real input distribution, derived from production data and
re-derived on a fixed cadence (this chapter used 90 days); (2) a
stratified sampling policy with an explicit minimum floor per stratum,
not proportional-only allocation; (3) a required edge-case/adversarial
checklist specific to that feature, with a pass/fail gate confirming
real coverage; (4) a documented per-stratum sizing floor tied to the
smallest quality difference the team needs to detect, with any
under-sized stratum tracked as a known, prioritized gap rather than
silently accepted; (5) a version stamp on every golden-set revision, a
mandatory leakage check against any training data before that data is
used, and an automatic staleness flag once the taxonomy's last
reconciliation exceeds the cadence. Make the standard self-attested with
evidence attached (the coverage report, the sizing report, the leakage
check), with a lighter-weight path for genuinely low-stakes features.

**Red flag:** Proposes a single fixed golden-set size as an org-wide
default regardless of task complexity or stratum count, or a standard
with no re-reconciliation cadence.

**Follow-up:** "How would this standard change for a feature where a
single missed edge case has caused a real incident before, versus one
that hasn't?"

**What this proves:** Architect-level judgment — turns the recipe into
an enforceable, proportionate, org-wide process rather than a single
project's habit.

---

### 8. (Architect) A stakeholder says "our golden set passed every check the last time we reviewed it, six months ago — we're covered." What's the gap?

**Strong answer:** A golden set's composition is only as current as the
production distribution it was built to represent. If the real
distribution of inputs has shifted since then (a new user segment, a
seasonal pattern, a product change introducing a new case type
entirely), the taxonomy's target shares — and therefore the whole
stratified sample built against them — can silently drift out of sync
with reality, even though nothing about the golden set's own files
changed and every check that ran six months ago would still report
"pass" if re-run naively. This chapter's own Step 5 staleness check
exists precisely to catch this: a fixed re-reconciliation cadence
against fresh production logs, independent of whether anyone remembers
to ask the question. "Passed once" answers whether the golden set was
representative then; it doesn't answer whether it still is.

**Red flag:** Treats a past passing review as a permanent guarantee with
no re-reconciliation trigger tied to real distribution drift.

**Follow-up:** "What signal in your production traffic would tell you a
golden set needs re-reconciliation right now, before the next scheduled
check?"

**What this proves:** Understands golden-set representativeness as
time-bound evidence, not a one-time certificate — sets up this course's
Module 6 infrastructure/drift-monitoring material.

## Strategy Tips

- Ground every answer in a specific, computed number from this chapter's
  own results (the 30% coverage gap, the sizing floor of 13, the 4-item
  leakage collision, the 176-day staleness), not just the word
  "representative."
- For senior/architect questions, always distinguish "passed a check
  once" from "still representative right now" — interviewers probe for
  whether you treat golden-set maintenance as ongoing or as a one-time
  gate.
- If you're new to engineering interviews: it's fine to start by naming
  the taxonomy first, then asking whether the sample actually covers
  it — the same order this chapter's recipe uses.
