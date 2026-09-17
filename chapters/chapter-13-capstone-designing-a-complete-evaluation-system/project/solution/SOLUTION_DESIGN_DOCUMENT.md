# CarePath Evaluation System Design Document

**Author:** Reference solution
**System:** CarePath, a fictional patient-facing product run by Corranmoor
Health Network, spanning two components:

- **CarePath Answers** — a RAG surface. Patients ask care-navigation
  questions ("Does my plan cover a specialist visit without a referral?")
  and CarePath Answers retrieves from the network's benefits/policy
  knowledge base and drafts an answer.
- **CarePath Scheduler** — an agent/tool-use surface. Based on the
  conversation, CarePath Scheduler calls internal tools to book a
  specialist referral, reschedule an existing appointment, or escalate to
  a human care coordinator when the request is ambiguous or high-risk.

---

## 1. CarePath Answers (RAG component)

### 1.1 Task-type decomposition

CarePath Answers retrieves from a benefits/policy knowledge base before
drafting an answer — the structural signal (`retrieves_context: True`,
`calls_tools: False`) that places it in Chapter 10's generation/RAG
methodology, not a closed-label classifier and not an agent surface. This
matters concretely: its failure mode is a claim not traceable to retrieved
text (fabrication), not a wrong-tool call.

### 1.2 Golden-set design

Stratify against real question categories from CarePath Answers' own
traffic: routine coverage lookups (highest volume), plan-comparison
questions (a patient with a plan change mid-year), prior-authorization
nuance, and a dedicated ambiguous/out-of-scope stratum (a question the
system should decline to answer directly and route to a human). Apply a
minimum floor per stratum (e.g. floor=6 on a 60-item set, following this
chapter's own worked example) rather than proportional-only sampling, so
the low-volume-but-high-risk prior-authorization stratum isn't starved.

### 1.3 Metric validity

Groundedness (per-claim support against retrieved context) is the correct
metric FAMILY for this task shape — not a generic 1-5 "helpfulness" score,
which this chapter's own ai-paired critique showed cannot reliably catch a
fabricated claim. Validate it against real human ratings (Chapter 5's own
Pearson-r step) before trusting it, and check for gameability: could an
answer that merely reuses vocabulary from the retrieved context, without
being substantively accurate, score artificially high (Chapter 2's own
Goodhart's-Law lesson).

### 1.4 Human baseline

A written rubric with concrete anchors ("5 = every claim traces to
retrieved text with no invented detail; 1 = the answer contradicts or
invents facts not in the context"), a calibration session before
independent rating, and Cohen's kappa (not raw agreement — Chapter 1's own
kappa-paradox finding) computed on a shared reference set of at least 20
items before trusting the raters as ground truth for Step 1.5.

### 1.5 Judge validation and bias mitigation

Correlate a groundedness-rubric judge against the calibrated human ratings
above (Pearson r); this chapter's own worked example found r = 0.929 for
an analogous surface, a strong result. Before trusting it in production,
run all four of Chapter 6's bias checks: a position-swap check (randomize
which context/answer pairing order the judge sees), a length-penalty probe
(does a longer, still-grounded answer score differently than a shorter
equally-grounded one), a self-preference check (the judge model differs
from the generation model), and a leniency-drift re-check on a fixed
cadence, not just once at launch.

### 1.6 Statistical rigor

Size the pilot batch against the minimum-detectable-gap formula (Chapter
7) rather than an arbitrary round number, and report every mean score
alongside a t-based 95% confidence interval, not a bare number. Before
preferring one prompt or retrieval-configuration candidate over another,
run Chapter 8's paired permutation test rather than shipping on a raw
score gap alone.

### 1.7 Task-type metric

Groundedness score: for each answer, the fraction of individual claims
that are directly supported by the retrieved context, computed per-claim
(not per-item as a whole), exactly this chapter's own `groundedness_score()`
function. An answer making two claims where only one is supported scores
0.50, precisely capturing partial fabrication rather than collapsing it
into a pass/fail judgment.

### 1.8 Infrastructure

Content-hash every golden-set item into one version fingerprint (Chapter
12) so a hand-edited rate figure or policy wording change is immediately
visible as a diff, not a silent shift in what's being measured. Log every
eval run into an append-only registry, and run a Population Stability
Index check on the score distribution on a recurring cadence (not only
when someone happens to notice a problem), flagging PSI > 0.2 as "highly
advised: re-baseline" per Fiddler AI's own threshold.

### 1.9 Readiness checks

```python
checks = {
    "golden_set_stratified": True,
    "metric_validated_vs_human": True,
    "human_or_bias_mitigations_applied": False,
    "statistical_rigor_passed": True,
    "task_type_metric_passed": False,
    "drift_monitored": True,
}
```

Honest state: the golden set, metric, human baseline, and infrastructure
are in place, but bias mitigations are only 2 of 4 applied (matching this
chapter's own worked KnowledgeReply example), and a real fabricated claim
was found in pilot data (the task-type metric gate itself fails on that
evidence) — both genuine, disclosed gaps, not assumed clean.

### 1.10 Declared verdict

```python
verdict = "HOLD"
```

---

## 2. CarePath Scheduler (agent component)

### 2.1 Task-type decomposition

CarePath Scheduler calls internal tools (book referral, reschedule
appointment, escalate to human coordinator) rather than retrieving
context or picking from a closed label set — the structural signal
(`calls_tools: True`) that places it in Chapter 11's agent/tool-use
methodology. Its failure mode is calling the wrong tool or the right tool
with wrong arguments, not a grounding failure.

### 2.2 Golden-set design

Stratify against real action categories: single-action-clean bookings
(highest volume), multi-step actions (reschedule-then-confirm), ambiguous-
authorization cases (a caller who isn't clearly the patient of record),
and a dedicated should-refuse stratum (a request the agent should escalate
to a human rather than act on autonomously) — this last stratum matters
more here than any CarePath Answers stratum, because an agent taking an
action it should have refused is a categorically worse failure than an
unhelpful RAG answer.

### 2.3 Metric validity

Trajectory match (did the agent call the right tool, with the right
arguments, in the right order) is the correct metric family — a text-
similarity or generic-helpfulness score has no vocabulary to describe
"called reschedule_appointment when the request required
escalate_to_coordinator." Validate against human-rated transcripts and
check for gameability: could an agent game a tool-selection-only metric by
calling the right tool with silently wrong arguments (Chapter 2's own
lesson that a plausible-looking metric can still be gamed).

### 2.4 Human baseline

Two calibrated raters score a shared set of transcripts pass/fail on
"correct action taken," with a written rubric distinguishing acceptable
argument variation from a genuine error, and Cohen's kappa computed rather
than trusted on raw agreement alone — this chapter's own worked example
found kappa = 0.667 ("substantial") on an analogous 12-item set.

### 2.5 Judge validation and bias mitigation

Where a judge is used to pre-screen transcripts before human review
(not to replace it for should-refuse cases), validate its trajectory-
classification accuracy against the human-rated set, and specifically
probe for a bias this task type creates that a text-quality judge doesn't
face: does the judge over-trust a fluent, confident-sounding tool-call
justification even when the actual tool called was wrong (an agent-
specific analogue of self-preference/verbosity bias, worth a dedicated
probe rather than assuming Chapter 6's four checks transfer unmodified).

### 2.6 Statistical rigor

Before preferring one CarePath Scheduler prompt or tool-routing logic
candidate over another, run a paired significance test on paired-item
tool_selection_accuracy scores — this chapter's own worked example found a
15-point raw gap between two candidates that was NOT significant
(p = 0.3615), a direct warning against shipping on the raw number alone
here too.

### 2.7 Task-type metric

Tool-selection accuracy and full-trajectory accuracy: the fraction of
steps where the agent called the correct tool (tool-selection), and
separately the fraction where the full call (tool name AND arguments)
matched expected, exactly this chapter's own `trajectory_match()`/
`tool_selection_accuracy()` functions. Reporting both separately matters —
a run can get every tool right while still getting arguments wrong.

### 2.8 Infrastructure

Version the golden set the same way as CarePath Answers, and run drift
detection on the score distribution — this chapter's own worked example
found PSI = 0.362 ("highly advised: re-baseline") on an analogous agent
surface over an 8-week window, a real, material drift finding infrastructure
alone made visible.

### 2.9 Readiness checks

```python
checks = {
    "golden_set_stratified": True,
    "metric_validated_vs_human": True,
    "human_or_bias_mitigations_applied": True,
    "statistical_rigor_passed": False,
    "task_type_metric_passed": True,
    "drift_monitored": True,
}
```

Honest state: the golden set, metric, human baseline, bias probe, and
infrastructure are in place, but the current prompt-candidate comparison
has not cleared a significance test (matching this chapter's own worked
ActionAgent example, p = 0.3615) — a real, disclosed gap.

### 2.10 Declared verdict

```python
verdict = "HOLD"
```

---

## 3. Cross-component synthesis

### 3.1 Why these two components need different task-type metrics

CarePath Answers' failure mode is a claim that doesn't trace to retrieved
text; CarePath Scheduler's failure mode is a wrong tool call or wrong
arguments. Neither metric family has any mechanism to catch the other's
failure: a groundedness check has no concept of a "tool," and a
trajectory-match check has no concept of "retrieved context." Forcing one
shared metric (e.g., a generic 1-5 quality score) across both, as this
chapter's own ai-paired exercise showed with SymptomAssist, would let a
fabricated benefits claim on CarePath Answers or a wrong-specialty referral
on CarePath Scheduler both slip through as "sounds reasonable" — precisely
the failure this course's Metric Validity discipline (Chapters 1-2) was
built to catch.

### 3.2 What would change each component's evaluation design

If CarePath Scheduler adds a new tool (e.g., `cancel_referral`), its
golden-set stratification would need a new stratum for that action type,
its trajectory-match function would need to correctly score partial-credit
cases involving the new tool, and its should-refuse stratum would need new
items covering cancellation requests that should route to a human instead
(e.g., cancelling a referral tied to an active prior authorization). This
is a structural change to Steps 2 and 2.7, not just "add more test
data" — the taxonomy itself changes.

### 3.3 Shared risk from one team evaluating both components

The same small Corranmoor evaluation team owning both components risks
exactly Chapter 12's own DispatchNotes failure mode, but compounded: if
ownership, alert thresholds, and re-baseline cadence are recorded once "for
CarePath" rather than once per component, a real regression on one
component (say, CarePath Scheduler's tool-routing logic after an upstream
scheduling-system API change) can hide behind CarePath Answers' own
healthy numbers in a single blended team dashboard — the same diagnostic-
value argument this chapter's own combined System Readiness Gate makes for
keeping per-surface verdicts separate rather than reporting one number for
"CarePath" as a whole.
