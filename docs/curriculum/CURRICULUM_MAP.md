# LLM Evaluation for Everyone — Curriculum Map

LAST_REVIEWED: 2026-08-24

## Course Size

Focused emerging topic: 13 chapters, 4 projects (L1-L4), 1 capstone —
same sizing model as `mcp-for-everyone`, `ai-coding-agents-for-everyone`,
`ai-security-for-everyone`, `ai-engineering-for-everyone`, and
`context-engineering-for-everyone`.

## Course Vision

Full reasoning and cross-course overlap check in `../discovery-notes.md`.
In short: this course teaches the discipline of measuring whether an LLM
system's *outputs* are actually good — metric theory and validity, eval
dataset/golden-set construction methodology, human evaluation and
inter-annotator agreement, LLM-as-judge design and bias mitigation in
depth, statistical rigor (sample size, confidence intervals, significance
testing) for comparing prompts and models, evaluation methodology per
major task type (classification, generation/RAG, multi-turn, agents/
tool-use), and building evaluation as reusable infrastructure. It is not
a re-teaching of `ai-engineering-for-everyone` Module 3's introductory
harness-building (assumed as a given, gone deeper here), not context
quality evaluation (`context-engineering-for-everyone` Chapter 12's
input-side subject — this course owns the output side of the same
request), and not adversarial/security evaluation
(`ai-security-for-everyone`'s subject).

## Personas

- **`ai-engineering-for-everyone` graduate whose one harness doesn't
  scale** — has a working golden-set-plus-judge harness for one
  pipeline, now owns several LLM features and can't tell if a score
  delta is real or noise, with no shared infrastructure across features.
- **Data scientist moving into LLM-specific evaluation** — comfortable
  with classical ML evaluation, new to evaluating open-ended generation
  with no single correct answer to compare against.
- **ML/product engineer choosing between two prompts or two models** —
  needs a defensible answer to "is B actually better than A," not
  eyeball comparison of two numbers.
- **Team lead building an evaluation practice, not just a script** —
  needs rater guidelines, agreement statistics, judge governance, and
  eval-dataset versioning a team can maintain over time.

## Prerequisites

- Comfortable with Python (`python-for-everyone` level).
- Soft prerequisite, strongly recommended: `ai-engineering-for-everyone`
  — this course assumes a learner already understands why a harness
  beats a spot check, what a golden set is, and the basic shape of an
  LLM-as-judge (that course's Module 3), and goes straight to depth.
- Helpful, not required: `context-engineering-for-everyone` (this
  course's evaluation is output-side and assumes context assembly is a
  separate, already-addressed concern).

## Learning Outcomes

1. Explain why evaluation is a distinct engineering discipline and
   select metrics that are actually valid for a given task.
2. Design an eval dataset/golden set using stratified sampling,
   edge-case/adversarial coverage, and a defensible size; recognize
   dataset staleness.
3. Run a human evaluation process with clear rater guidelines and
   measure inter-annotator agreement.
4. Design and validate an LLM-as-judge: rubric design, judge-model
   choice, calibration against human labels, and a bias-mitigation
   playbook.
5. Determine an adequate eval sample size, compute a confidence
   interval around a score, and run a significance test comparing two
   prompts or models.
6. Evaluate classification/extraction, generation/RAG, multi-turn
   dialogue, and agent/tool-use tasks each with the right methodology.
7. Design evaluation infrastructure that serves multiple systems over
   time rather than a single-pipeline script.
8. Design and defend a complete LLM evaluation system end to end for a
   realistic, multi-task product (the capstone).

## Module Architecture

### Module 1 — The Evaluation Mental Model
**Purpose:** why evaluation is its own discipline, and how to pick a
metric that's actually valid for the task.
**Outcomes:** explain the "vibes to measurement" shift; select and
validate a metric against human judgment.
**Chapters:** 1, 2
**Labs:** diagnose a system whose metric doesn't measure real quality;
select and validate a better metric
**Assessment:** concept + metric-validity exercise

### Module 2 — Building Eval Datasets
**Purpose:** golden-set construction methodology and human evaluation
rigor.
**Prerequisites:** Module 1
**Outcomes:** design a stratified, sized eval dataset; run a human
evaluation process and measure agreement.
**Chapters:** 3, 4
**Labs:** build a stratified golden set with edge-case coverage; run a
two-rater evaluation and compute Cohen's kappa
**Assessment:** golden-set design + agreement-measurement exam

### Module 3 — LLM-as-Judge in Depth
**Purpose:** designing a judge that is actually trustworthy, and
knowing exactly how and why it can fail.
**Prerequisites:** Module 2
**Outcomes:** design and calibrate an LLM judge; diagnose and mitigate
judge bias.
**Chapters:** 5, 6
**Labs:** build and calibrate a judge against human labels; run a
bias-diagnosis exercise (position/verbosity/self-preference/length) and
apply mitigations
**Assessment:** judge design + bias-mitigation review

### Module 4 — Statistical Rigor for Evaluation
**Purpose:** answering "is this actually better" with statistics, not
eyeballing two numbers.
**Prerequisites:** Module 3
**Outcomes:** determine sample size and compute confidence intervals;
run a significance test comparing two systems.
**Chapters:** 7, 8
**Labs:** compute a confidence interval for a given eval run; run a
paired significance test on two prompt versions' results
**Assessment:** statistical-comparison exercise

### Module 5 — Evaluation by Task Type
**Purpose:** classification, generation/RAG, multi-turn, and agent
tasks each need different evaluation methodology.
**Prerequisites:** Module 4
**Outcomes:** evaluate a classifier with the right metrics and
thresholds; evaluate generation/RAG output and multi-turn dialogue;
evaluate agent/tool-use task completion and trajectories.
**Chapters:** 9, 10, 11
**Labs:** build a classification eval with threshold selection; build a
RAG-answer faithfulness/groundedness eval; build an agent-trajectory
eval
**Assessment:** applied task-type evaluation exercise

### Module 6 — Evaluation Infrastructure and Capstone
**Purpose:** eval as reusable infrastructure, and architect-level
synthesis.
**Prerequisites:** Module 5
**Outcomes:** design eval infrastructure (versioning, dashboards, drift
monitoring) serving multiple systems; design and defend a complete
evaluation system.
**Chapters:** 12, 13
**Assessment:** infrastructure-design exercise (Ch. 12) + capstone
rubric (Ch. 13, architecture challenge, Level 4)

## Chapter Roadmap

| # | Chapter | Module | Difficulty |
|---|---------|--------|------------|
| 1 | Why Evaluation Is Its Own Discipline | 1 | Beginner |
| 2 | Metrics That Measure What You Think They Measure | 1 | Intermediate |
| 3 | Designing Golden Sets and Eval Datasets | 2 | Intermediate |
| 4 | Human Evaluation and Inter-Annotator Agreement | 2 | Intermediate |
| 5 | Designing and Validating an LLM Judge | 3 | Advanced |
| 6 | Judge Bias and Failure Modes | 3 | Advanced |
| 7 | Sample Size, Variance, and Confidence Intervals | 4 | Advanced |
| 8 | Significance Testing for Model and Prompt Comparison | 4 | Advanced |
| 9 | Evaluating Classification and Extraction | 5 | Advanced |
| 10 | Evaluating Generation, RAG, and Multi-Turn Systems | 5 | Advanced |
| 11 | Evaluating Agents and Tool-Use | 5 | Advanced |
| 12 | Building an Evaluation Platform | 6 | Advanced |
| 13 | Capstone: Designing a Complete LLM Evaluation System | 6 | Architect |

## Projects

- **L1 Guided** — Diagnose a given system's invalid/misleading metric
  and design a better one, with a mini golden set (ships after Ch. 2).
- **L2 Assisted** — Build a golden set and a calibrated LLM judge for a
  provided pipeline, partial scaffold (ships after Ch. 4... continued
  through Ch. 6's judge material; project ships after Ch. 4, judge
  layer added by Ch. 6).
- **L3 Independent** — Run a statistically rigorous comparison (sample
  size, confidence interval, significance test) of two prompt/model
  candidates across multiple task types, no scaffold (ships after
  Ch. 8, applied further through Module 5).
- **L4 Architecture Challenge** — Design and defend a complete
  evaluation system for a realistic multi-task LLM product; business/
  system problem only (this is the capstone, Ch. 13).

## Cross-Course Links

- Builds on: `python-for-everyone` (baseline)
- Builds on, assumes, and does not re-teach:
  `ai-engineering-for-everyone` (the LLM engineering stack generally,
  and Module 3's golden-set/LLM-as-judge/regression-gate basics
  specifically)
- Complements, does not duplicate: `context-engineering-for-everyone`
  Chapter 12 (context/input quality — the other half of the same
  request), `ai-security-for-everyone` (adversarial/security evaluation)
- Feeds: future `Observability for Everyone`, an expanded `Agentic AI
  for Everyone`, and `AI Governance for Everyone` — this course is a
  deepening layer on top of `ai-engineering-for-everyone`'s shared
  engineering foundation, evaluated from the output-quality axis.
