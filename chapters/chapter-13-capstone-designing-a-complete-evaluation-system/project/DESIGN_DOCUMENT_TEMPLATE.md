# CarePath Evaluation System Design Document

**Author:** (your name)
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

Fill in every section below for **both** components, then run:

```bash
python3 self_check.py my_design_document.md
```

to confirm every section is present and your declared `checks`/`verdict`
arithmetic is internally consistent. This checks structure and arithmetic
only — see `RUBRIC.md` for how the reasoning itself is graded.

---

## 1. CarePath Answers (RAG component)

### 1.1 Task-type decomposition

TODO: state which of Chapters 9-11's task types this component is, and
name the structural signal that makes it that type (not just an assertion).

### 1.2 Golden-set design

TODO: describe the stratification plan — what real traffic categories
would you stratify against, what's the dedicated edge-case stratum, and
what floor would you apply per stratum (Chapter 3).

### 1.3 Metric validity

TODO: name the metric family you'd use, and how you'd validate it against
human judgment and check it for gameability (Chapters 1-2).

### 1.4 Human baseline

TODO: describe the rubric and calibration process, and which agreement
statistic you'd compute and why (Chapter 4).

### 1.5 Judge validation and bias mitigation

TODO: describe how you'd validate a judge against the human baseline, and
name which of Chapter 6's bias checks you'd run before trusting it.

### 1.6 Statistical rigor

TODO: describe how you'd size your pilot batch and report a confidence
interval, and when you'd run a significance test (Chapters 7-8).

### 1.7 Task-type metric

TODO: name and briefly describe the specific Chapter 10 metric this
component's own task type calls for (not a generic quality score).

### 1.8 Infrastructure

TODO: describe how you'd version this component's golden set and monitor
its score distribution over time (Chapter 12).

### 1.9 Readiness checks

Fill in `checks` below with `True`/`False` for a plausible current state of
this component (not all `True` — an honest capstone names real gaps, the
same way every scenario in this course has):

```python
checks = {
    "golden_set_stratified": None,
    "metric_validated_vs_human": None,
    "human_or_bias_mitigations_applied": None,
    "statistical_rigor_passed": None,
    "task_type_metric_passed": None,
    "drift_monitored": None,
}
```

### 1.10 Declared verdict

Based on the `checks` above (PASS only if every value is `True`):

```python
verdict = None
```

---

## 2. CarePath Scheduler (agent component)

### 2.1 Task-type decomposition

TODO

### 2.2 Golden-set design

TODO

### 2.3 Metric validity

TODO

### 2.4 Human baseline

TODO

### 2.5 Judge validation and bias mitigation

TODO

### 2.6 Statistical rigor

TODO

### 2.7 Task-type metric

TODO: name and briefly describe the specific Chapter 11 metric this
component's own task type calls for.

### 2.8 Infrastructure

TODO

### 2.9 Readiness checks

```python
checks = {
    "golden_set_stratified": None,
    "metric_validated_vs_human": None,
    "human_or_bias_mitigations_applied": None,
    "statistical_rigor_passed": None,
    "task_type_metric_passed": None,
    "drift_monitored": None,
}
```

### 2.10 Declared verdict

```python
verdict = None
```

---

## 3. Cross-component synthesis

### 3.1 Why these two components need different task-type metrics

TODO: explain specifically why CarePath Answers and CarePath Scheduler
cannot share one metric family, referencing each component's own
task-type-appropriate metric named in 1.7 and 2.7.

### 3.2 What would change each component's evaluation design

TODO: name one concrete future change (traffic growth, a new tool added
to CarePath Scheduler, a new benefits category) that would change one of
your two components' golden-set, metric, or infrastructure plan, and say
specifically what would change.

### 3.3 Shared risk from one team evaluating both components

TODO: name one real risk that comes specifically from the same small
evaluation team owning both components (not a generic "resourcing is
hard" statement — name a concrete failure mode, the way Chapter 12's own
DispatchNotes finding named "no owner" as a specific, traceable gap).
