# Discovery Notes — LLM Evaluation for Everyone

LAST_REVIEWED: 2026-08-24
Status: Discovery complete for this session. This document is a
documented, reasoned decision, not a confirmed-by-human one — flag any
disagreement and redirect before Chapters 2-13 are built.

## 1. Course vision — what "LLM Evaluation" means here, and why it's a
   distinct discipline from every existing TechNaom course

The highest-risk overlap for this course is not a sibling course that
sounds similar in name — it's `ai-engineering-for-everyone`, which
already ships a working evaluation harness as part of its production
discipline (Module 3, Chapters 5-7). If "LLM Evaluation for Everyone"
re-taught "build a golden set, use LLM-as-judge, gate merges on a
regression threshold" at the same depth, it would be redundant
scaffolding wearing a new title. The discovery task here was to read
that module's actual chapters (not just titles) and find the real,
non-overlapping territory — evaluation as its *own* discipline, with the
statistical and methodological depth a single chapter embedded in a
broader production-engineering course cannot afford to go into.

**What this course actually owns:** the discipline of measuring whether
an LLM system's *outputs* are actually good, at a depth beyond "build one
harness for one pipeline and gate merges on it." Concretely:

- **Metric theory and validity** — not just picking exact-match, F1, or
  a semantic-similarity score, but understanding what each metric
  actually measures, when it diverges from what a human would judge as
  quality (Goodhart's-Law-style metric gaming), and how to validate a
  metric against human judgment before trusting it.
- **Eval dataset / golden-set construction methodology** — taxonomy
  design, stratified sampling across categories and difficulty, edge-case
  and adversarial coverage, dataset sizing, and dataset staleness/drift
  over time as the system and its inputs change.
- **Human evaluation methodology** — rater guidelines, rater calibration,
  inter-annotator agreement (Cohen's kappa, Krippendorff's alpha),
  disagreement resolution, and the trade-offs between expert panels and
  crowdsourced raters.
- **LLM-as-judge in depth** — not just "write a rubric and check it
  against some human labels" (`ai-engineering-for-everyone` Chapter 6's
  level), but judge ensembles and multi-judge consensus, a taxonomy of
  judge failure modes (position bias, verbosity bias, self-preference
  bias, length bias) with mitigation strategies for each, and monitoring
  judge drift over time as models and prompts change underneath it.
- **Statistical rigor** — sample size determination (how many eval
  examples is actually enough to trust a score), confidence intervals
  around a score, variance in human and judge scoring, and significance
  testing for comparing two prompts or models (paired tests,
  bootstrapping, avoiding p-hacking against a fixed eval set, statistical
  power) — the exact gap `ai-engineering-for-everyone` Chapter 7 names
  but does not fill (see 1.1 below).
- **Evaluation by task type** — classification/extraction (precision,
  recall, F1, confusion matrices, threshold selection), generation and
  RAG-output quality (faithfulness, groundedness, relevance — evaluated
  *after* the model produces an answer, a different axis from context
  quality checked before the model ever sees the prompt), multi-turn
  dialogue (coherence and goal completion across turns), and agents/
  tool-use (task completion rate, trajectory/step-level evaluation, tool-
  call correctness).
- **Evaluation infrastructure** — moving from one harness embedded in one
  pipeline's CI to reusable eval infrastructure that serves many prompts,
  models, and systems: eval-dataset versioning, dashboards, and treating
  the eval set itself as an artifact that goes stale and needs
  maintenance.

### 1.1 Checked directly against `ai-engineering-for-everyone`, Module 3
   (Chapters 5-7) — the highest-risk overlap

All three chapters were read in full this session, not just titles.

- **Chapter 5, "Building an Evaluation Harness"** teaches: the shift from
  a one-off spot check to a repeatable harness, what makes a good golden
  set (at an introductory level — a handful of criteria, not a sampling
  methodology), deterministic vs. non-deterministic scoring, running the
  harness repeatably, and tracking results over time. It does not teach:
  stratified sampling design, edge-case/adversarial coverage
  methodology, dataset sizing math, or inter-annotator agreement for
  building the golden set itself.
- **Chapter 6, "LLM-as-Judge and Human-in-the-Loop Evaluation"** teaches:
  designing a judge rubric, choosing a judge model, a first-pass survey
  of judge failure modes (bias and drift, named but not developed into a
  mitigation playbook per failure mode), calibrating a judge against
  human labels (a single calibration pass, not an ongoing validation
  methodology), and three automation levels with escalation triggers.
  It does not teach: judge ensembles/multi-judge consensus, a developed
  taxonomy of bias types with mitigation strategies for each, or
  quantifying inter-annotator agreement among the human labels the judge
  is calibrated against.
- **Chapter 7, "Regression Testing LLM Pipelines"** teaches: what
  "regression" means for a nondeterministic system, per-category
  thresholds instead of one global threshold, treating a judge's score
  as a proxy rather than a fact, routing the gate's own uncertain cases,
  and keeping a baseline honest over time. Its own text explicitly
  raises the statistical question and stops short of answering it: a
  score moving from 0.81 to 0.78 is treated as a proxy needing human
  judgment about whether it matters, not as a question with a
  statistical answer (is this delta distinguishable from sampling noise
  at this eval-set size?). It does not teach sample size determination,
  confidence intervals, paired significance tests, bootstrapping, or
  statistical power — that gap is exactly this course's Chapter 7-8
  territory (Module 4, "Statistical Rigor for Evaluation").

**The one-sentence differentiator:** `ai-engineering-for-everyone`
Module 3 teaches enough evaluation discipline to ship one pipeline
safely, as one layer of a six-layer production stack; this course
teaches evaluation as its own full discipline — the metric theory,
dataset-construction methodology, judge-bias taxonomy, statistical
rigor, task-type-specific methodology, and reusable infrastructure that
a three-chapter module inside a broader course does not have room to go
into. This course assumes a learner already knows *that* they should
build a golden set and use an LLM judge (`ai-engineering-for-everyone`
Chapter 5-6's territory) and teaches them to do each of those things
*rigorously* — with the sampling theory, agreement statistics,
significance testing, and bias mitigation a one-pipeline harness never
required.

### 1.2 Checked directly against `context-engineering-for-everyone`
   Chapter 12, "Evaluating Context Quality"

Read in full this session. That chapter evaluates whether the *context
assembled for the model* — the retrieved documents, tool output,
conversation history, and system instructions bundled into the prompt —
is complete, relevant, and well-ordered, checked **before it ever
reaches the model**. Its own chapter header states this directly: "What
This Chapter Owns, and What It Doesn't." It is explicitly an input-side
check: is the raw material the model was given good, independent of
what the model does with it.

This course's subject is the opposite side of the same request: is the
model's *output*, given whatever context it received, actually good.
The two checks can diverge in either direction — a system can assemble
excellent, complete context and still generate a wrong, poorly-reasoned,
or unfaithful answer (a context-engineering pass, an evaluation
failure), or assemble incomplete, poorly-ordered context and still
produce an answer that happens to be correct (a context-engineering
failure that this course's evaluation would not catch, because it is not
this course's job to catch it). This course assumes context quality is
either already good (via that course's Chapter 12 discipline) or out of
scope, and evaluates only what came out the other end.

### 1.3 Checked directly against `ai-security-for-everyone`

That course's curriculum map shows deep material on red-teaming,
adversarial prompt construction (jailbreaks, injection), and defense
evaluation — but its evaluation question is narrowly "does this system
resist a deliberately adversarial attacker," a security/robustness
question, judged pass/fail against an attack. It does not teach general-
purpose output-quality measurement for benign, non-adversarial use (is
this summary faithful, is this classification correct, is this RAG
answer grounded), does not teach golden-set construction methodology,
metric theory, statistical significance testing, or LLM-as-judge design
for quality (as opposed to attack-success) scoring. This course's eval
datasets may include adversarial-style edge cases as one category among
several (per Chapter 3's stratified-sampling coverage), but the
*purpose* is quality measurement, not security red-teaming, and this
course does not re-teach jailbreak construction or defense evaluation —
that remains `ai-security-for-everyone`'s subject, cross-linked, not
duplicated.

**Positioning statement:** *LLM Evaluation for Everyone* teaches the
discipline of measuring whether an LLM system's outputs are actually
good: metric theory and validity, eval dataset/golden-set construction
methodology, human evaluation and inter-annotator agreement, LLM-as-
judge design and bias mitigation in depth, statistical rigor (sample
size, confidence intervals, significance testing) for comparing prompts
and models, evaluation methodology specific to each major task type
(classification, generation, RAG, multi-turn, agents/tool-use), and
building evaluation as reusable infrastructure rather than a one-off
harness. It is explicitly **not** a re-teaching of
`ai-engineering-for-everyone` Module 3's introductory harness-building
(it assumes that discipline as a given and goes deeper on the theory,
statistics, and task-type methodology that module names but does not
have room to develop), **not** context quality evaluation
(`context-engineering-for-everyone` Chapter 12's input-side subject —
this course evaluates the output side), and **not** adversarial/security
evaluation (`ai-security-for-everyone`'s subject).

## 2. Personas

- **`ai-engineering-for-everyone` graduate whose one harness doesn't
  scale** — has a working golden-set-plus-judge harness for one
  pipeline (Module 3 level), but now owns five LLM features, doesn't
  know if 30 eval examples is enough to trust a score, can't tell if a
  0.81-to-0.78 regression is real or noise, and has no shared
  infrastructure across features.
- **Data scientist moving into LLM-specific evaluation** — comfortable
  with classical ML evaluation (train/test splits, precision/recall,
  cross-validation) but has not built evaluation for nondeterministic,
  open-ended generation, where there often is no single correct answer
  to compare against.
- **ML/product engineer choosing between two prompts or two models** —
  has two candidate versions and a handful of eval scores, and needs a
  defensible answer to "is B actually better than A" rather than eyeball
  comparison of two numbers.
- **Team lead building an evaluation practice, not just a script** —
  needs rater guidelines, agreement statistics, judge governance, and
  eval-dataset versioning that a team can maintain over time, not a
  single engineer's personal harness.

## 3. Prerequisites

- `python-for-everyone` level Python (or equivalent) — every hands-on
  chapter uses Python.
- `ai-engineering-for-everyone` (soft prerequisite, strongly
  recommended) — this course assumes a learner already understands why
  a harness beats a spot check, what a golden set is, and the basic
  shape of an LLM-as-judge (that course's Module 3), and does not
  re-teach those introductory moves from zero; it goes straight to
  depth.
- Helpful, not required: `context-engineering-for-everyone` (this
  course's evaluation is output-side and assumes context assembly is a
  separate, already-addressed concern).

## 4. Learning outcomes

By the end, a learner can:

1. Explain why evaluation is a distinct engineering discipline, not a
   spot check, and select metrics that are actually valid for a given
   task (not just convenient to compute).
2. Design an eval dataset / golden set using stratified sampling,
   edge-case and adversarial coverage, and a defensible size, and
   recognize when a dataset has gone stale.
3. Run a human evaluation process with clear rater guidelines and
   measure inter-annotator agreement (Cohen's kappa or equivalent).
4. Design and validate an LLM-as-judge: rubric design, judge-model
   choice, calibration against human labels, and a bias-mitigation
   playbook (position, verbosity, self-preference, length bias).
5. Determine an adequate eval sample size, compute a confidence interval
   around a score, and run a significance test to determine whether one
   prompt or model is actually better than another.
6. Evaluate classification/extraction tasks (precision/recall/F1,
   thresholds), generation and RAG outputs (faithfulness, groundedness,
   relevance), multi-turn dialogue (coherence, goal completion), and
   agent/tool-use tasks (task completion, trajectory evaluation) each
   with the right methodology for that task type.
7. Design evaluation infrastructure that serves multiple systems over
   time (dataset versioning, dashboards, drift monitoring) rather than a
   single-pipeline script.
8. Design and defend a complete LLM evaluation system end to end for a
   realistic, multi-task product (the capstone).

## 5. Course size

13 chapters — the ecosystem's established sizing for a focused,
emerging-topic course (matching `mcp-for-everyone`,
`ai-coding-agents-for-everyone`, `ai-security-for-everyone`,
`ai-engineering-for-everyone`, and `context-engineering-for-everyone`).
This course's scope, per the overlap check above, is real and
non-duplicative; 13 is a deliberate consistency choice with the rest of
the ecosystem, not padding and not a squeeze.

## 6. Modules and chapters (see CURRICULUM_MAP.md for full detail)

1. **Module 1 — The Evaluation Mental Model** (Ch. 1-2): why evaluation
   is its own discipline, and metric theory/validity.
2. **Module 2 — Building Eval Datasets** (Ch. 3-4): golden-set
   construction methodology; human evaluation and inter-annotator
   agreement.
3. **Module 3 — LLM-as-Judge in Depth** (Ch. 5-6): designing and
   validating a judge; judge bias and failure modes.
4. **Module 4 — Statistical Rigor for Evaluation** (Ch. 7-8): sample
   size, variance, and confidence intervals; significance testing for
   comparing prompts and models.
5. **Module 5 — Evaluation by Task Type** (Ch. 9-11): classification/
   extraction; generation, RAG, and multi-turn systems; agents and
   tool-use.
6. **Module 6 — Evaluation Infrastructure and Capstone** (Ch. 12-13):
   building an evaluation platform; the capstone, designing a complete
   evaluation system.

Chapter 1 ("Why Evaluation Is Its Own Discipline") is the strong,
standalone reference chapter — it sets the course's unifying mental
model (a metric is only useful if it's valid — if it actually tracks
what a human would call quality — and evaluation is the discipline of
building and trusting that connection deliberately, not assuming it),
positioned explicitly against `ai-engineering-for-everyone` Module 3's
already-taught harness-building basics, the same role Chapter 1 plays in
every sibling course.

## 7. Capstone

Chapter 13 requires the learner to take a realistic, given multi-task
LLM product (e.g., a system with a classification component, a RAG
component, and a multi-turn support-chat component) and produce a
complete evaluation system design: eval datasets per task type with a
defended sampling/sizing methodology, a human evaluation process with
agreement measurement, an LLM-judge design with a bias-mitigation and
calibration plan, a statistical comparison methodology for shipping
prompt/model changes, task-type-appropriate metrics for each component,
and an evaluation-infrastructure plan (versioning, dashboards, drift
monitoring) for maintaining all of it over time. This matches
`ai-engineering-for-everyone`'s and `context-engineering-for-everyone`'s
L4 capstone rigor (business/system brief only, no planted single right
answer, trade-offs documented and defended) applied to evaluation's own
synthesis.

## 8. Differentiators

- **Depth over introduction**: the one sentence that most precisely
  separates this course from `ai-engineering-for-everyone` Module 3 —
  that module teaches enough evaluation to ship one pipeline; this
  course teaches evaluation as a full discipline with the statistical
  and methodological rigor a three-chapter module has no room for.
- **Statistical rigor as a first-class subject**: no sibling course
  teaches sample size determination, confidence intervals, or
  significance testing for comparing LLM outputs — every sibling course
  that touches evaluation treats a score delta as a proxy for human
  judgment, never as a question with a computable statistical answer.
- **Judge bias as a developed taxonomy, not a named risk**: position
  bias, verbosity bias, self-preference bias, and length bias each get
  their own mitigation playbook, not a one-paragraph warning.
- **Task-type-specific methodology**: classification, generation/RAG,
  multi-turn, and agent/tool-use evaluation each require genuinely
  different methodology, taught explicitly rather than assumed to
  generalize from one golden-set pattern.
- **Output quality, not input quality**: cleanly complements
  `context-engineering-for-everyone` Chapter 12 (context quality,
  before the model) by owning the other half of the same request
  (output quality, after the model).

## 9. Cross-course links

- **Builds on**: `python-for-everyone` (baseline Python).
- **Builds on, assumes, and does not re-teach**:
  `ai-engineering-for-everyone` (the LLM engineering stack generally,
  and Module 3's golden-set/LLM-as-judge/regression-gate basics
  specifically — this course assumes that discipline exists and goes
  deeper on theory, statistics, and task-type methodology).
- **Complements, does not duplicate**: `context-engineering-for-everyone`
  Chapter 12 (context/input quality — the other half of the same
  request), `ai-security-for-everyone` (adversarial/security evaluation
  — a narrower, attack-focused question this course does not re-teach).
- **Feeds forward**: a future `Observability for Everyone` (this
  course's drift-monitoring and dashboard material is a narrower slice
  of what a full observability course would cover), an expanded
  `Agentic AI for Everyone` (this course's Chapter 11 stops at
  evaluating agent output/trajectory quality; a future course goes deep
  on agent architecture itself), and `AI Governance for Everyone` (this
  course's human-evaluation and rater-governance material is one
  building block of a fuller governance discipline).

## 10. Cross-course overlap check (explicit, verified this session)

Checked this session by reading each neighbor's own curriculum map, and
— for the two highest-risk neighbors — the actual lesson content, not
just the summary:

- `ai-engineering-for-everyone` Module 3, Chapters 5-7 (read in full
  this session): deep enough on golden-set basics, LLM-as-judge basics,
  and regression-gate design to ship one pipeline. No content found on
  stratified sampling/dataset-sizing methodology, inter-annotator
  agreement statistics, judge ensembles, a developed bias-mitigation
  taxonomy, sample size determination, confidence intervals, or
  significance testing — the chapter's own text (Chapter 7, "A Judge's
  Score Is a Proxy, Not a Fact") explicitly treats the statistical
  question as unresolved, which is this course's Module 4 territory.
- `context-engineering-for-everyone` Chapter 12 (read in full this
  session): evaluates assembled context (completeness, relevance,
  ordering) before the model sees it — an input-side check. No content
  found evaluating model output quality (faithfulness, correctness,
  task completion) independent of context assembly, which is this
  course's entire subject.
- `ai-security-for-everyone` (curriculum map read this session): deep on
  red-teaming, jailbreak/injection construction, and defense evaluation
  — an adversarial, attack-focused evaluation question. No content found
  on general-purpose, non-adversarial output-quality measurement, golden
  set construction for quality (not attack-success), metric theory, or
  statistical comparison methodology.
- `rag-for-everyone`, `mcp-for-everyone`, `ai-coding-agents-for-everyone`:
  each owns an architecture pattern (retrieval, protocol, agent-loop
  respectively) with no dedicated output-evaluation methodology beyond
  what `ai-engineering-for-everyone` already provides at the introductory
  level checked above.

No existing course teaches metric validity theory, eval-dataset
construction methodology, human-evaluation/inter-annotator-agreement
statistics, LLM-as-judge bias taxonomy and mitigation, statistical
significance testing for output comparison, or task-type-specific
evaluation methodology as a dedicated subject. This course's scope is
confirmed non-duplicative.
