/*
  Single source of truth for the LLM Evaluation for Everyone chapter
  roster. Mirrors the ai-engineering-for-everyone / context-engineering-
  for-everyone pattern: sidebar.js and home.js render navigation from
  this file. A chapter is "live" iff it has a `path` -- omit `path` for
  chapters that don't exist yet, do not set a placeholder path, or
  sidebar/home will link to a 404. The same rule applies to a module's
  `examPath`: set it to null until that module's written exam actually
  exists in assessments/written-exams/.

  Chapters 1-7 (Modules 1-3 complete, Module 4 in progress) are live as
  of this build -- see PROJECT_STATE.md for status. Chapters 8-13 are
  planned, `.gitkeep`'d, not yet built.
*/

window.LEFE_MODULES = [
  {
    title: "Module 1 — The Evaluation Mental Model",
    summary: "Why evaluation is its own discipline, and how to pick a metric that's actually valid for the task.",
    examPath: null,
    chapters: [
      {
        id: "chapter-01",
        num: 1,
        title: "Why Evaluation Is Its Own Discipline",
        description: "A metric is only useful if it tracks what a human would call quality -- the mental model the rest of this course deepens.",
        path: "chapters/chapter-01-why-evaluation-is-its-own-discipline/lesson.html"
      },
      {
        id: "chapter-02",
        num: 2,
        title: "Metrics That Measure What You Think They Measure",
        description: "Exact-match, F1, semantic similarity, and why a metric can be gamed -- validating a metric against human judgment before trusting it.",
        path: "chapters/chapter-02-metrics-that-measure-what-you-think-they-measure/lesson.html"
      }
    ]
  },
  {
    title: "Module 2 — Building Eval Datasets",
    summary: "Golden-set construction methodology and human evaluation rigor.",
    examPath: null,
    chapters: [
      {
        id: "chapter-03",
        num: 3,
        title: "Designing Golden Sets and Eval Datasets",
        description: "Taxonomy design, stratified sampling, edge-case and adversarial coverage, and defensible dataset sizing.",
        path: "chapters/chapter-03-designing-golden-sets-and-eval-datasets/lesson.html"
      },
      {
        id: "chapter-04",
        num: 4,
        title: "Human Evaluation and Inter-Annotator Agreement",
        description: "Rater guidelines, rater calibration, and measuring agreement (Cohen's kappa) instead of trusting a single labeler.",
        path: "chapters/chapter-04-human-evaluation-and-inter-annotator-agreement/lesson.html"
      }
    ]
  },
  {
    title: "Module 3 — LLM-as-Judge in Depth",
    summary: "Designing a judge that is actually trustworthy, and knowing exactly how and why it can fail.",
    examPath: null,
    chapters: [
      {
        id: "chapter-05",
        num: 5,
        title: "Designing and Validating an LLM Judge",
        description: "Rubric design, judge-model choice, and validating a judge against human gold labels with real correlation, not a spot check.",
        path: "chapters/chapter-05-designing-and-validating-an-llm-judge/lesson.html"
      },
      {
        id: "chapter-06",
        num: 6,
        title: "Judge Bias and Failure Modes",
        description: "Position bias, verbosity bias, self-preference bias, and length bias -- a mitigation playbook for each, plus drift monitoring.",
        path: "chapters/chapter-06-judge-bias-and-failure-modes/lesson.html"
      }
    ]
  },
  {
    title: "Module 4 — Statistical Rigor for Evaluation",
    summary: "Answering \"is this actually better\" with statistics, not eyeballing two numbers.",
    examPath: null,
    chapters: [
      {
        id: "chapter-07",
        num: 7,
        title: "Sample Size, Variance, and Confidence Intervals",
        description: "How many eval examples is actually enough to trust a score, and computing a confidence interval around it.",
        path: "chapters/chapter-07-sample-size-variance-and-confidence-intervals/lesson.html"
      },
      {
        id: "chapter-08",
        num: 8,
        title: "Significance Testing for Model and Prompt Comparison",
        description: "Paired tests, bootstrapping, and avoiding p-hacking against a fixed eval set when comparing two candidates.",
        path: "chapters/chapter-08-significance-testing-for-model-and-prompt-comparison/lesson.html"
      }
    ]
  },
  {
    title: "Module 5 — Evaluation by Task Type",
    summary: "Classification, generation/RAG, multi-turn, and agent tasks each need different evaluation methodology.",
    examPath: null,
    chapters: [
      {
        id: "chapter-09",
        num: 9,
        title: "Evaluating Classification and Extraction",
        description: "Precision, recall, F1, confusion matrices, calibration curves, and threshold selection.",
        path: "chapters/chapter-09-evaluating-classification-and-extraction/lesson.html"
      },
      {
        id: "chapter-10",
        num: 10,
        title: "Evaluating Generation, RAG, and Multi-Turn Systems",
        description: "Faithfulness, groundedness, and relevance for generated and RAG output, plus coherence and goal completion across turns.",
        path: "chapters/chapter-10-evaluating-generation-rag-and-multi-turn-systems/lesson.html"
      },
      {
        id: "chapter-11",
        num: 11,
        title: "Evaluating Agents and Tool-Use",
        description: "Task completion rate, trajectory/step-level evaluation, and tool-call correctness -- output quality, not agent architecture.",
        path: "chapters/chapter-11-evaluating-agents-and-tool-use/lesson.html"
      }
    ]
  },
  {
    title: "Module 6 — Evaluation Infrastructure and Capstone",
    summary: "Eval as reusable infrastructure, and architect-level synthesis.",
    examPath: null,
    chapters: [
      {
        id: "chapter-12",
        num: 12,
        title: "Building an Evaluation Platform",
        description: "Moving from one harness embedded in one pipeline to reusable eval infrastructure: dataset versioning, dashboards, drift monitoring.",
        path: "chapters/chapter-12-building-an-evaluation-platform/lesson.html"
      },
      {
        id: "chapter-13",
        num: 13,
        title: "Capstone: Designing a Complete LLM Evaluation System",
        description: "A Level 4 architecture challenge composing datasets, human eval, judges, statistics, and task-type methodology into one system.",
        path: "chapters/chapter-13-capstone-designing-a-complete-evaluation-system/lesson.html"
      }
    ]
  }
];
