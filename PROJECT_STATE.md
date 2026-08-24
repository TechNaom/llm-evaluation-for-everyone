# PROJECT_STATE.md — LLM Evaluation for Everyone

Last updated: 2026-08-24 (Session 1 — Discovery, the curriculum map, the
full repository scaffold, and Chapter 1, "Why Evaluation Is Its Own
Discipline," complete and live, opening Module 1. This session was
interrupted once by a connection error immediately before
PROJECT_STATE.md/AI_HANDOFF.md were written; everything before that
point — Discovery, the curriculum map, the scaffold, and the full
Chapter 1 build — was verified intact on disk before this file was
written, not redone.)

## Course Objective

Teach the discipline of measuring whether an LLM system's *outputs* are
actually good, at a depth beyond "build one harness, gate merges on a
threshold": metric theory and validity, eval dataset/golden-set
construction methodology, human evaluation and inter-annotator
agreement, LLM-as-judge design and bias mitigation in depth, statistical
rigor (sample size, confidence intervals, significance testing) for
comparing prompts and models, evaluation methodology specific to each
major task type (classification/extraction, generation/RAG, multi-turn,
agents/tool-use), and evaluation as reusable infrastructure rather than
a one-off script — following the TechNaom master course-building
philosophy (layered depth, story-first, production-grade,
interview-ready, original content only).

## Architecture Decisions

- **Course size: 13 chapters** (focused-topic sizing, matching every
  other course in the ecosystem — `mcp-for-everyone`,
  `ai-coding-agents-for-everyone`, `ai-security-for-everyone`,
  `ai-engineering-for-everyone`, `context-engineering-for-everyone`).
- **Positioning**: a deliberately narrow, verified gap relative to
  `ai-engineering-for-everyone` Module 3 (Chapters 5-7 — golden-set and
  LLM-as-judge basics enough to ship one pipeline, explicitly not deep
  statistics or bias taxonomy), `context-engineering-for-everyone`
  Chapter 12 (input-side context-quality evaluation — this course owns
  the output-quality side of the same request), and
  `ai-security-for-everyone` (adversarial/attack-focused evaluation —
  this course is quality measurement for benign use, not red-teaming).
  Full reasoning, including a full read of both highest-risk neighbors'
  actual lesson content (not just titles), in `docs/discovery-notes.md`.
- **Repo structure mirrors `python-for-everyone`** — per this session's
  own structural reference decision (the deepest-built course in the
  ecosystem as of this session; earlier courses referenced
  `ai-engineering-for-everyone` or a prior sibling, but
  `python-for-everyone` is now the canonical structural template going
  forward): static site, `chapters/chapter-XX-slug/`,
  `docs/curriculum/`, `templates/`, `assessments/`, `quality-audits/`.
  Shared front-end assets and templates rebranded
  (`LEFE_MODULES`/`LEFEProgress`/`lefe-progress` localStorage key),
  `.gitkeep` added to every not-yet-built chapter directory from day one
  (the bootstrap bug found in prior sibling courses — empty dirs aren't
  tracked by git — is avoided from the start here).
- **Chapter file pattern**: the rich per-chapter structure (README.md in
  exercises/practice/project, `interview-questions.md`+`.html`, project
  `RUBRIC.md`, `ai-paired.html` in exercises/practice) — the ecosystem's
  current default, not a later exception.
- **Model/API policy**: `openai` Python package pointed at Ollama's
  local OpenAI-compatible endpoint (`llama3.2:latest`) by default, zero
  cost/API key. Ollama's `/api/chat` endpoint has shown an
  intermittent-hang pattern in every sibling TechNaom course's own
  sandbox testing; see "Known Issues" below for this session's own
  finding.
- **Static site, no backend** — same as every sibling course: plain
  HTML/CSS/JS pages, `assets/chapters-data.js` as the single source of
  truth for chapter registration, `assets/progress.js` /
  `assets/sidebar.js` / `assets/home.js` / `assets/quiz-engine.js`
  rendering navigation and progress client-side from that data, no
  server-side component anywhere in the course.

## Curriculum Map Summary (see `docs/curriculum/CURRICULUM_MAP.md` for full detail)

6 modules, 13 chapters, 4 numbered projects (L1-L4) plus the L4 capstone:

1. **Module 1 — The Evaluation Mental Model** (Ch. 1-2): why evaluation
   is its own discipline; metric theory and validity. *(Ch. 1 live.)*
2. **Module 2 — Building Eval Datasets** (Ch. 3-4): golden-set
   construction methodology; human evaluation and inter-annotator
   agreement.
3. **Module 3 — LLM-as-Judge in Depth** (Ch. 5-6): designing and
   validating a judge; judge bias and failure modes.
4. **Module 4 — Statistical Rigor for Evaluation** (Ch. 7-8): sample
   size, variance, and confidence intervals; significance testing for
   comparing prompts and models.
5. **Module 5 — Evaluation by Task Type** (Ch. 9-11):
   classification/extraction; generation, RAG, and multi-turn systems;
   agents and tool-use.
6. **Module 6 — Evaluation Infrastructure and Capstone** (Ch. 12-13):
   building an evaluation platform; the capstone, designing a complete
   evaluation system.

Project ladder: **L1 Guided** ships after Ch. 2 (diagnose an invalid
metric, design a better one, mini golden set); **L2 Assisted** ships
after Ch. 4, judge layer added by Ch. 6 (golden set + calibrated judge
for a provided pipeline, partial scaffold); **L3 Independent** ships
after Ch. 8, applied further through Module 5 (statistically rigorous
comparison of two prompt/model candidates across task types, no
scaffold); **L4 Architecture Challenge** is the Ch. 13 capstone (design
and defend a complete evaluation system for a realistic multi-task LLM
product).

## Completed

- [x] **Step 1: Discovery** (`docs/discovery-notes.md`) — course vision,
      4 personas, prerequisites, learning outcomes, 6-module/13-chapter
      structure, project ladder, capstone shape, differentiators, and an
      explicit, verified cross-course overlap check against
      `ai-engineering-for-everyone` (full read of Module 3, Chapters
      5-7), `context-engineering-for-everyone` (full read of Chapter
      12), and `ai-security-for-everyone` (curriculum map read), plus a
      lighter check against `rag-for-everyone`, `mcp-for-everyone`, and
      `ai-coding-agents-for-everyone`. Confirmed non-duplicative scope.
- [x] **Step 2: Curriculum map** (`docs/curriculum/CURRICULUM_MAP.md`
      and `docs/curriculum/index.html`).
- [x] **Step 3: Repository architecture scaffolded** — 13 chapter
      directories under `chapters/` (Chapter 1 fully built; Chapters
      2-13 with `.gitkeep` from the start), `templates/` (10 template
      files: `lesson.template.html`, `quiz.template.html`,
      `interview-questions.template.html`, `project-index.template.html`,
      `practice-index.template.html`, `exercises-index.template.html`,
      `written-exam.template.html`, `thinking-journal.template.md`,
      `diagram-readme.template.md`, `README.md`), shared `assets/`
      (`style.css`, `chapters-data.js` with `window.LEFE_MODULES`,
      `progress.js`, `sidebar.js`, `home.js`, `quiz-engine.js`,
      `images/.gitkeep`), `assessments/` (6 subdirectories —
      `module-assessments`, `answer-keys`, `interview-questions`,
      `written-exams`, `architecture-challenges`, `quizzes` — each with
      `.gitkeep`), root `README.md`, this file, `AI_HANDOFF.md`,
      `CONTRIBUTING.md`, `LICENSE`/`LICENSE-CONTENT`, `.gitignore`,
      `.github/` workflow scaffold, root `index.html`.
- [x] Homepage (`index.html`) and roadmap (`docs/curriculum/index.html`)
      built as part of the initial scaffold, showing Chapter 1 live and
      Chapters 2-13 as planned — not deferred.
- [x] **Ollama checked fresh this session** — see "Known Issues" below
      for the full, honest finding.
- [x] **Chapter 1 built and live — reference chapter**: "Why Evaluation
      Is Its Own Discipline," opening Module 1. Hook: Corvasse Claims
      Group's ClaimBrief, a claims-summarization assistant whose team
      built a real evaluation harness (not a spot check) but chose a
      metric — exact string match against a fixed reference summary —
      that was perfectly *reliable* (100% reproducible) and completely
      *invalid* (it did not track what a human would call quality),
      producing a dramatic, confident 0% score on outputs that were
      mostly faithful. Builds the course's core mental model (a metric
      is only useful if it's *valid* — if it actually tracks what a
      human would call quality — and evaluation is the discipline of
      building and trusting that connection deliberately) plus a
      concrete Metric Validity Checklist, and states the course's
      positioning explicitly by name against `ai-engineering-for-everyone`
      Module 3, `context-engineering-for-everyone` Chapter 12, and
      `ai-security-for-everyone` in its own "Why This Course Exists"
      section. Runs four evaluation methods live, for real, against the
      same nine-claim dataset (exact match, word-overlap F1, a real
      Ollama LLM-as-judge call, and a Cohen's kappa inter-annotator
      agreement computation), including a genuinely surprising,
      not-cherry-picked result disclosed honestly: the LLM judge missed
      a fabricated detail the human reviewer caught, and its 89% raw
      agreement with the human produced a Cohen's kappa of 0.00 (the
      "kappa paradox" under high label imbalance) — verified by running
      the actual math twice. `lesson.html` contains 24 code blocks, each
      one executed for real in the scratchpad this session before being
      copied in, with output matching the actual terminal output
      byte-for-byte (aside from cosmetic column alignment). Grounded in
      5 real, live-verified sources (Zheng et al.'s "Judging LLM-as-a-
      Judge with MT-Bench and Chatbot Arena," arXiv:2306.05685; OpenAI's
      Evals guide, following a live 301 redirect to its current URL;
      scikit-learn's `cohen_kappa_score` documentation, source of the
      kappa-paradox quote; Rudd, Andrews, and Tully's "A Practical Guide
      for Evaluating LLMs and LLM-Reliant Systems," arXiv:2506.13023;
      and Zhang et al.'s "BERTScore," arXiv:1904.09675). 8 exercises, 8
      practice scenarios (across fresh fictional orgs, 13 total this
      session — see the audit for the full list and two collision
      catches/fixes made mid-session), 8 interview questions across all
      4 levels, and a real, gradeable **L1 Guided project** (Talbrook
      Freight Underwriters/RiskNote) with a structural self-check
      harness and a 5-criterion `RUBRIC.md`.
  - Full file list this session built under
    `chapters/chapter-01-why-evaluation-is-its-own-discipline/`:
    `lesson.html` (24 code blocks), `quiz.html`,
    `interview-questions.md`, `interview-questions.html`, `.gitkeep`,
    `project/README.md`, `project/RUBRIC.md`, `project/starter.py`,
    `project/solution.py`, `project/index.html`, `practice/README.md`,
    `practice/starter.py`, `practice/solution.py`, `practice/index.html`,
    `practice/ai-paired.html`, `exercises/README.md`,
    `exercises/starter.py`, `exercises/solution.py`,
    `exercises/index.html`, `exercises/ai-paired.html`.
- [x] **Quality audit** (`quality-audits/chapter-01-audit.md`) — honest
      self-critique (structural-only project grading by necessity, the
      simplified unigram-overlap F1 named explicitly as non-production,
      the deliberately uncalibrated one-line judge rubric flagged as a
      possible misreading risk for future chapters to watch, only
      `llama3.2:latest` tested as judge this session), a fictional-org
      exclusion check (13 orgs, checked against every sibling repo's
      compiled exclusion list — 2 real collisions found and fixed
      mid-session before the audit was finalized: Thornbury→Corvasse,
      Kestrel→Talbrook, Wrenfield→Ashmere, Brindlewood→Millhaven,
      Hollowmere→Frostgate), full source-verification documentation (1
      live redirect, 4 clean fetches), and a fully honest Ollama
      live-testing disclosure.
- [x] **Step 5: Validation (Chapter 1)** — `scripts/local_check.sh`
      confirmed present on disk from the prior part of this session;
      re-run at the end of this resumed session (see "Session Log"
      below) — passed clean.

## Pending / Not Started

- [ ] **Chapter 2 — "Metrics That Measure What You Think They Measure"**
      (Module 1, closing it). Next recommended task — see below.
- [ ] Chapters 3-13 (all of Modules 2-6) — not started, `.gitkeep`'d
      only.
- [ ] **L1 Guided project** — already shipped with Chapter 1 (Talbrook
      Freight Underwriters/RiskNote). No further project work is
      outstanding until Chapter 2 potentially extends it or Chapter 4
      opens the L2 project, per the curriculum map's own ladder.
- [ ] Module assessments (`assessments/module-assessments/`,
      `assessments/written-exams/`, `assessments/architecture-challenges/`,
      `assessments/quizzes/`, `assessments/interview-questions/`,
      `assessments/answer-keys/`) — all directories scaffolded with
      `.gitkeep` only, no content yet. Module 1's own "concept +
      metric-validity exercise" assessment (per the curriculum map)
      should land once Module 1 closes (end of Chapter 2).
- [ ] Chapter 13 capstone (L4 Architecture Challenge) — far downstream,
      not started.
- [ ] GitHub remote / push — **deliberately not done this session**, per
      explicit instruction; this repo stays local-only until a human
      explicitly authorizes a push (matching how every sibling course
      started).
- [ ] GitHub Pages — not applicable until a remote exists.

## Known Issues

- **Ollama `/api/chat` intermittent-hang finding, re-confirmed this
  session**: `curl http://localhost:11434/api/tags` responded normally,
  confirming `llama3.2:latest` installed. A first `POST
  /v1/chat/completions` call (via the `openai` client, all 9 claims in
  one script) did not return within a 2-minute foreground timeout and
  was killed. Re-run in the background with no fixed timeout, the same
  call completed in roughly 90 seconds and produced the real, unedited
  output used in `lesson.html`'s Live Comparison section. This is the
  same slow-first-call / intermittent-hang pattern every sibling
  TechNaom course has independently reported in this sandbox
  environment. Chapter 1's load-bearing live-model dependency (the
  judge scores and the resulting kappa computation) is real, captured
  output, not illustrative — see `lesson.html`'s own "A Note on This
  Chapter's Live Testing" section. Future chapters that need a fresh
  live capture should budget for a background run with a generous
  timeout (2+ minutes) rather than assume a fast response, consistent
  with every sibling course's own finding.
- **Citation caveat (from `quality-audits/chapter-01-audit.md`)**: the
  OpenAI Evals guide URL (`platform.openai.com/docs/guides/evals`)
  301-redirected to `developers.openai.com/api/docs/guides/evals` this
  session; the redirect target was fetched, confirmed live, and is what
  `lesson.html` actually cites. No other source required a redirect.
  Future sessions re-citing any of Chapter 1's five sources should
  re-verify live rather than assume the URL is still current — this is
  the standing ecosystem discipline, not unique to this course.
- **Simplified F1 metric**: Chapter 1's word-overlap F1 implementation
  is a deliberately simplified unigram-set-overlap version for teaching
  purposes, not a full ROUGE-L or BERTScore implementation — named
  explicitly as such in the lesson text, with BERTScore's own paper
  cited as the more rigorous production alternative. Not a defect to
  fix; a scoping choice to preserve if this chapter is ever revised.
- **Structural-only project grading**: Chapter 1's L1 project
  `solution.py` self-check verifies structural completeness (checklist
  questions used, non-trivial field lengths, all required sections
  present), not automated semantic grading of fix quality. This is the
  same necessary limitation every sibling course's own Chapter 1 project
  discloses, not unique to this course — flagged here so a future
  session doesn't treat it as an unnoticed gap.

## Design Standards

- **Density bar: `python-for-everyone`-calibrated code density.** Per
  this session's own structural-reference decision, `python-for-everyone`
  (not `rag-for-everyone` or `mcp-for-everyone`) is the course to check
  against when calibrating how much runnable code density a lesson
  should carry — it is the ecosystem's deepest build to date. Chapter
  1's 24 executed-and-verified code blocks in a single lesson reflects
  this calibration; future chapters should not thin this out to match a
  lighter sibling course.
- **`ai-paired.html` requirement**: every `exercises/` and `practice/`
  directory ships an `ai-paired.html` alongside its `README.md`,
  `starter.py`, `solution.py`, and `index.html` — a worked example of
  pairing with an AI assistant on that chapter's material, following the
  ecosystem's current default (not present in the earliest sibling
  courses' own Chapter 1s, but standard from this course's Chapter 1
  onward).
- **Fictional-org discipline**: every hook, exercise, and practice
  scenario uses a fresh fictional organization, checked against the
  running exclusion list in the most recent `quality-audits/*.md` file
  (which itself extends every prior chapter's list) *and* against every
  sibling TechNaom repo's own compiled exclusion list, before the org
  name is finalized in any file. Chapter 1 found and fixed two real
  collisions mid-session (see "Completed" above) — a reminder that this
  check must be run, not assumed clean by construction.
- **Every hands-on code example run for real before being written into
  a lesson.** Chapter 1's 24 code blocks, all 8 exercises, all 8
  practice scenarios, and the project's `solution.py` were each executed
  in the scratchpad this session, with lesson output blocks matching
  actual terminal output byte-for-byte (aside from cosmetic column
  alignment) — not reconstructed from memory or assumed correct.
  `starter.py` files were also run and confirmed to fail cleanly (0/N,
  no crash) so the scoring harness is confirmed to actually discriminate.
- **One chapter at a time, validated before scaling** — the standing
  ecosystem discipline. Do not mass-build multiple chapters in one
  pass, even when resuming after an interruption like this session's
  own.
- **State positioning explicitly in-lesson**: each new chapter should
  continue Chapter 1's practice of naming, in its own lesson text (not
  just `docs/discovery-notes.md`), what it is *not* re-teaching from the
  nearest overlapping sibling course, wherever its subject sits close to
  one.

## Session Log

- **Session 1** (this session, resumed once after a connection-error
  interruption): built Discovery, the curriculum map, the full
  repository scaffold, and Chapter 1 in full, opening Module 1. The
  interruption occurred immediately before PROJECT_STATE.md and
  AI_HANDOFF.md were written; on resumption, every pre-existing file was
  verified present via `ls`/`find` (not re-read in full, not redone)
  before this file and AI_HANDOFF.md were written, `scripts/local_check.sh`
  was located (already present on disk) and re-run clean, and the
  repository was initialized with `git init` and committed for the
  first time — local-only, no remote created, per explicit instruction.

## Next Recommended Task

**Build Chapter 2 — "Metrics That Measure What You Think They Measure"
— closing Module 1.**

- **Uses Chapter 1's mental model as a lens, not fresh material.**
  Chapter 1 established *that* a metric must be valid, not just
  reliable, and gave a single worked example (exact match) of an invalid
  metric. Chapter 2's own job, per `docs/curriculum/CURRICULUM_MAP.md`'s
  Module 1 outcomes ("select and validate a metric against human
  judgment"), is the actual menu of metrics an evaluator chooses among
  (exact match, F1/word-overlap, semantic-similarity/embedding-based
  scores, BERTScore-style learned metrics) and the concrete methodology
  for validating any candidate metric against human judgment *before*
  trusting it in a harness — not re-deriving "reliability ≠ validity"
  from scratch, which Chapter 1 already owns.
- **Hook**: needs a fresh fictional org (check the exclusion list in
  `quality-audits/chapter-01-audit.md` first — 13 orgs already used this
  session) whose failure is genuinely distinct from Chapter 1's
  ClaimBrief story. Chapter 1's failure was choosing an invalid metric
  with no validation step at all. A strong Chapter 2 hook is a team that
  *did* pick a plausible-looking metric (e.g., embedding cosine
  similarity, or a superficially reasonable F1 variant) and still got
  burned — because the metric was never checked against real human
  judgments before being trusted, so it silently diverged from what
  "good" actually meant for that task. This keeps the two chapters'
  hooks non-redundant: Chapter 1 = no validity thinking at all; Chapter
  2 = validity thinking skipped at the one step that would have caught
  the gap (correlating the metric against human labels).
- **Recipe**: build a concrete "metric selection + validation" recipe
  (a named, numbered sequence analogous to Chapter 1's Metric Validity
  Checklist, but operational rather than diagnostic — Chapter 1 taught
  how to *recognize* an invalid metric after the fact; Chapter 2 should
  teach how to *choose and confirm* a valid one before deploying it).
  Should explicitly cover: matching metric type to task shape (exact
  match only for genuinely closed-answer tasks; F1/overlap for
  extraction-like tasks; semantic-similarity/BERTScore-style for
  open-ended generation where wording legitimately varies); running a
  correlation check between the candidate metric's scores and a small
  set of real human judgments on the same outputs before trusting the
  metric at scale; and naming Goodhart's-Law-style metric gaming
  explicitly (a metric that can be gamed by an optimization loop even
  if it correlates well on a static sample).
- **Live-code requirement**: per the Design Standards above, every code
  example must be run for real (not just F1/exact-match arithmetic —
  Chapter 2 should also attempt a live Ollama semantic-similarity or
  embedding-based scoring example if reasonably in scope, budgeting for
  the intermittent-hang pattern documented in "Known Issues" with a
  generous background-run timeout). If a live capture isn't obtained,
  disclose that honestly in both `lesson.html` and the Chapter 2 quality
  audit, exactly as Chapter 1's own audit models — do not silently drop
  the live-testing section.
- **Structure to build, matching Chapter 1's own pattern exactly**:
  `chapters/chapter-02-metrics-that-measure-what-you-think-they-measure/`
  needs `lesson.html`, `quiz.html`, `interview-questions.md`+`.html`,
  `project/` (`README.md`, `RUBRIC.md`, `starter.py`, `solution.py`,
  `index.html`), `practice/` (`README.md`, `starter.py`, `solution.py`,
  `index.html`, `ai-paired.html`), `exercises/` (`README.md`,
  `starter.py`, `solution.py`, `index.html`, `ai-paired.html`).
- **Project decision to make explicitly, not silently**: the curriculum
  map's own project ladder places the L1 Guided project "after Ch. 2" —
  but Chapter 1 already shipped a real, gradeable L1 project (Talbrook
  Freight Underwriters/RiskNote). Chapter 2's own session needs to
  resolve this the same way `context-engineering-for-everyone` Chapter
  4 resolved its own analogous L1/L2 tension (see that repo's
  `PROJECT_STATE.md` "Open Decisions" section for the precedent): either
  (a) confirm Chapter 1's project *is* the curriculum map's literal L1
  tier (shipped one chapter earlier than the map's own "after Ch. 2"
  phrasing implies, since Chapter 1 already had enough material to
  support a real project) and Chapter 2 ships no second project, closing
  Module 1 with no project of its own, or (b) ship a second,
  module-closing project at Chapter 2 if the metric-validation material
  genuinely needs its own gradeable artifact distinct from Chapter 1's
  diagnostic one. Whichever is chosen, state it explicitly in Chapter
  2's own quality audit (not silently assumed), and treat the decision
  as the running convention for how future modules' project timing gets
  resolved when a chapter within a module could plausibly support a
  project earlier than the map's own literal phrasing.
- **Registration to update in the same session**: `assets/chapters-data.js`
  (Chapter 2's `path`), root `index.html` (hero-stats "2 of 13 chapters
  live" / Module 1 marked complete), `docs/curriculum/index.html`
  (Chapter 2's chapter-card "Live," Module 1's feature card "Complete").
- **Validation**: run `scripts/local_check.sh` clean before committing,
  same as every sibling course's own per-chapter discipline.
- **Fictional-org check**: extend Chapter 1's 13-org exclusion list, not
  restart it, and check against every sibling repo's own compiled list
  before finalizing any new org name.
