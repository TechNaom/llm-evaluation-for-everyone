# PROJECT_STATE.md — LLM Evaluation for Everyone

Last updated: 2026-09-17 (Chapter 13, "Capstone: Designing a Complete LLM
Evaluation System," closing Module 6 — Evaluation Infrastructure and
Capstone — AND THE ENTIRE COURSE. 13 of 13 chapters now live; all 6 of 6
modules complete. See "Chapter 13 — COMPLETE" below for full detail, and
"Course Status: Complete" for the whole-repo course-completion validation
pass.)

Earlier history below, preserved as originally written:

Last updated: 2026-09-17 (Chapter 10, "Evaluating Generation, RAG, and
Multi-Turn Systems," continuing Module 5 — Evaluation by Task Type. 10 of
13 chapters now live; Modules 1-4 complete, Module 5 in progress (2 of 3
chapters). See "Chapter 10 — COMPLETE" below for full detail, and "Next
Recommended Task" for Chapter 11.)

Earlier history below, preserved as originally written:

Last updated: 2026-09-10 (Chapter 9, "Evaluating Classification and
Extraction," opening Module 5 — Evaluation by Task Type. 9 of 13 chapters
now live; Modules 1-4 complete, Module 5 in progress. See "Chapter 9 —
COMPLETE" below for full detail, and "Next Recommended Task" for Chapter
10.)

Earlier history below, preserved as originally written:

Last updated: 2026-08-25 (Session 1, continued — Discovery, the
curriculum map, the full repository scaffold, Chapter 1 ("Why
Evaluation Is Its Own Discipline"), Chapter 2 ("Metrics That Measure
What You Think They Measure", closing Module 1), Chapter 3 ("Designing
Golden Sets and Eval Datasets", opening Module 2), Chapter 4 ("Human
Evaluation and Inter-Annotator Agreement", closing Module 2), and now
Chapter 5 ("Designing and Validating an LLM Judge"), complete and live,
**opening Module 3** on its own fresh scenario, its first genuinely
load-bearing live-Ollama dependency. This session was interrupted FOUR
times by transient infrastructure/account issues (a connection error
before Chapter 1's own handoff files were written, a 403 "unable to
verify organization membership" auth error partway into Chapter 2, an
account session/usage-limit cutoff partway into Chapter 4, and a second
account session/usage-limit cutoff partway into Chapter 5) — all were
infrastructure/account issues, not content problems; everything already
on disk at each resumption was verified intact before continuing, not
redone. Chapter 3 hit a genuine, honestly-disclosed live-Ollama failure;
Chapter 4's own fresh Ollama check succeeded; Chapter 5's own fresh
Ollama check also succeeded, though slower (156s for a smoke test) than
any prior chapter's own finding — see "Known Issues" below for all
three.)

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
   is its own discipline; metric theory and validity. *(Complete —
   Ch. 1-2 live.)*
2. **Module 2 — Building Eval Datasets** (Ch. 3-4): golden-set
   construction methodology; human evaluation and inter-annotator
   agreement. *(Complete — Ch. 3-4 live.)*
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
- [x] **Chapter 2 built and live — "Metrics That Measure What You Think
      They Measure," closing Module 1**. Hook: Vellichor Publishing
      House's BlurbCraft, a blurb-drafting tool whose team moved past
      Chapter 1's obvious mistake (no more brittle exact-string
      matching) and reached for a plausible-sounding replacement —
      cosine similarity over term-frequency vectors — and still got
      burned, because it was never validated against real human
      judgment before being trusted: it scored a genre-inverting,
      plot-inverting blurb (0.62) in the same range as genuinely
      faithful ones (0.65-0.85). Builds the five-step **Metric Selection
      and Validation Recipe** (match metric family to task shape; get
      real human ratings; compute a real correlation; compare candidate
      metrics side by side; check whether the metric can be gamed) as
      the operational complement to Chapter 1's diagnostic Metric
      Validity Checklist. Runs real code for every step against the same
      nine blurbs: exact match on a genuinely closed-answer genre-tagging
      task (89%), F1 on a multi-field extraction task (0.76 mean), the
      cosine-similarity metric's Pearson r vs. human quality (0.50 — weak
      enough it should never have been trusted), a real live Ollama
      LLM-judge call (2+ minutes, real output, r = 0.78 vs. human
      quality — genuinely, honestly higher than the similarity metric on
      this sample, not assumed or engineered), and a real Goodhart's-Law
      gaming demonstration (a revised blurb's score moved from 0.62 to
      0.75 by reusing reference vocabulary without fixing the underlying
      misrepresentation). `lesson.html` contains 8 code-window script
      blocks (17 total `<pre><code>` elements) — see
      `quality-audits/chapter-02-audit.md` for a correction to this
      file's own prior "24 code blocks" claim about Chapter 1 (actual
      count: 5 code-window script blocks, 11 total `<pre><code>`
      elements — Chapter 2 is denser by the comparable metric). Grounded
      in 4 real, live-verified sources (Reimers and Gurevych's
      "Sentence-BERT," arXiv:1908.10084; DeepMind's "Specification
      gaming: the flip side of AI ingenuity," following a live redirect
      to its current URL; SciPy's `scipy.stats.pearsonr` documentation;
      and a re-verified Rudd, Andrews, and Tully, arXiv:2506.13023). 8
      exercises (Talus Peak Search and Rescue/IncidentDraft, scoring
      24/24 on `solution.py`), 8 practice scenarios (8 fresh fictional
      orgs, scoring 8/8 on `solution.py`), plus two `ai-paired.html`
      solo-then-critique pages (Petrel Bay Harbor Authority/BerthLog for
      exercises, Brackenridge Historical Society/ArchiveBrief for
      practice), 8 interview questions across all 4 levels, and a real
      quiz. **No second project shipped this chapter** — see "L1-project-
      timing decision" in `quality-audits/chapter-02-audit.md` for the
      full reasoning: Chapter 1's project already is the curriculum
      map's literal L1 tier, shipped one chapter early once the material
      existed to support it; this chapter's own nine-blurb sample is
      explicitly named in-lesson as too small/convenient to support a
      second gradeable project, with that skill (real golden-set
      construction) reserved for Chapter 3.
  - Full file list this session built under
    `chapters/chapter-02-metrics-that-measure-what-you-think-they-measure/`:
    `lesson.html`, `quiz.html`, `interview-questions.md`,
    `interview-questions.html`, `exercises/README.md`,
    `exercises/starter.py`, `exercises/solution.py`,
    `exercises/index.html`, `exercises/ai-paired.html`,
    `practice/README.md`, `practice/starter.py`, `practice/solution.py`,
    `practice/index.html`, `practice/ai-paired.html`. (`lesson.html`,
    `quiz.html`, `interview-questions.md`/`.html`, `exercises/`, and
    `practice/starter.py` were already complete on disk from before the
    session's auth-error interruption, verified by full read rather than
    assumed; `practice/README.md`, `practice/solution.py`,
    `practice/index.html`, and `practice/ai-paired.html` were built this
    resumed portion of the session.)
- [x] **Chapter 2 quality audit** (`quality-audits/chapter-02-audit.md`)
      — the L1-project-timing decision stated explicitly, a code-density
      figure correction for Chapter 1's own prior claim, an honest
      self-critique, a fictional-org exclusion check (11 new orgs, zero
      collisions found against every sibling repo on disk), full
      source-verification documentation (1 live redirect, 3 clean
      fetches, 1 re-verified prior source), and a fully honest Ollama
      live-testing disclosure (including a direct, fresh check that
      `/api/embeddings` remains unsupported in this sandbox).
- [x] **Step 5: Validation (Chapter 2)** — `scripts/local_check.sh`
      re-run at the end of this session — passed clean.
- [x] **Chapter 3 built and live — "Designing Golden Sets and Eval
      Datasets," opening Module 2**. Hook: Hearthwick Senior Living
      Network's DischargeDraft, a discharge-instruction drafting tool
      whose team did everything Chapters 1-2 taught correctly — a
      task-appropriate LLM-judge metric, real nurse quality ratings, a
      real computed correlation (r = 0.85) — and still shipped a
      safety-relevant regression, because the 12-item golden set that
      correlation was measured against was 100% routine single-medication
      cases with zero coverage of the 30% of real traffic (multi-
      medication, non-English-primary-language, ambiguous-instruction
      cases) the failure actually came from. Builds the five-step
      **Golden Set Construction Recipe** (taxonomize the real input
      distribution; stratify with a floor per stratum, not
      proportional-only; carve out a dedicated edge-case stratum; size
      each stratum defensibly against a minimum-detectable-gap floor, not
      "more is better"; version, check leakage, and watch for staleness)
      as the dataset-construction complement to Chapters 1-2's metric
      theory and validation recipe. Runs 8 real, executed code blocks
      against the same Hearthwick scenario: a composition audit revealing
      the original golden set's 100%/0%/0%/0% coverage split, a
      deterministic (no-LLM) required-safety-phrase checker revealing the
      real incident case's dropped NSAID interaction warning, a reusable
      taxonomy/coverage-gap tool, a stratified sampler with a
      minimum-floor allocation rule, an edge-case coverage gate (found
      one real missing category), a per-stratum sizing calculator (found
      every stratum in the new 30-item set under-sized against a
      computed floor of 13, including the largest), a versioning/
      leakage/staleness script (found 4 real leaked IDs and a 176-day-
      stale taxonomy), and a combined recipe-gate capstone comparing the
      original and new golden sets side by side (both FAIL overall,
      honestly reported — the new set is real, measurable progress, not
      a finished artifact). **A live Ollama call was attempted and did
      not succeed this session** — see "Known Issues" below for the full,
      honest disclosure; the hook's live-code requirement was satisfied
      instead with the deterministic safety-phrase checker, and this
      substitution is disclosed directly in `lesson.html`'s own "A Note
      on This Chapter's Live Testing" section. `lesson.html` contains 8
      code-window script blocks (17 total `<pre><code>` elements),
      matching Chapter 2's own density exactly. Grounded in 4 real,
      live-verified sources (Liang et al.'s "Holistic Evaluation of
      Language Models," arXiv:2211.09110; Sainz et al.'s "NLP Evaluation
      in Trouble: On the Need to Measure LLM Data Contamination for Each
      Benchmark," arXiv:2310.18018; scikit-learn's cross-validation/
      StratifiedKFold documentation; and a re-verified Rudd, Andrews, and
      Tully, arXiv:2506.13023). 8 exercises (Cragmoor Volunteer Fire
      Corps/BurnReport, scoring 24/24 on `solution.py`), 8 practice
      scenarios (8 fresh fictional orgs, scoring 8/8 on `solution.py`),
      plus two `ai-paired.html` solo-then-critique pages (Wrenlow
      Community Health Clinic/IntakeBrief for exercises, Wickford
      Maritime Museum/ArtifactBrief for practice), 8 interview questions
      across all 4 levels, and a real quiz. **No project shipped this
      chapter** — see "Project-timing decision" in
      `quality-audits/chapter-03-audit.md` for the full reasoning: the
      curriculum map's L2 project needs both this chapter's golden-set
      construction AND Chapter 4's human-evaluation/inter-annotator-
      agreement material to be a complete "build a trustworthy golden
      set" story, so it ships after Chapter 4 as the map states, not
      pulled forward.
  - Full file list this session built under
    `chapters/chapter-03-designing-golden-sets-and-eval-datasets/`:
    `lesson.html` (8 code blocks), `quiz.html`, `interview-questions.md`,
    `interview-questions.html`, `exercises/README.md`,
    `exercises/starter.py`, `exercises/solution.py`,
    `exercises/index.html`, `exercises/ai-paired.html`,
    `practice/README.md`, `practice/starter.py`, `practice/solution.py`,
    `practice/index.html`, `practice/ai-paired.html`.
- [x] **Chapter 3 quality audit** (`quality-audits/chapter-03-audit.md`)
      — the project-timing decision stated explicitly (no project this
      chapter, ships after Ch. 4), the live-Ollama failure disclosed
      honestly with the three specific attempts and budgets documented,
      an honest self-critique, a fictional-org exclusion check (12 new
      orgs, zero collisions found against every sibling repo on disk),
      full source-verification documentation (0 redirects, 1 re-verified
      prior source), and a code-density confirmation matching Chapter 2's
      own count exactly (8 code-window blocks, 17 total `<pre><code>`
      elements).
- [x] **Step 5: Validation (Chapter 3)** — `scripts/local_check.sh`
      re-run at the end of this session — passed clean.
- [x] **Chapter 4 built and live — "Human Evaluation and
      Inter-Annotator Agreement," closing Module 2**. Hook: Sedgemoor
      Legal Aid Collective's PlainNotice, a legal-notice-rewriting tool
      whose team applied Chapter 3's recipe correctly (a real taxonomy,
      a stratified 24-item golden set, a dedicated edge-case stratum) but
      whose ground truth came from a single paralegal rating each item
      1-5, with no written rubric beyond a one-line Slack message, no
      second rater, no calibration, and no agreement check ever run.
      Builds the five-step **Human Evaluation Recipe** (write a concrete,
      example-anchored rubric; calibrate raters against a shared
      reference set before independent rating; measure agreement with a
      chance-corrected statistic, not raw percent; route real
      disagreements to a defined adjudication process, not a silent
      average; re-check agreement on a fixed cadence). Runs 8 real,
      executed code blocks against the same Sedgemoor scenario: a rater-
      process audit, a rubric-specificity scorer (0/5 vs. 5/5 required
      categories named), a real calibration session (50% -> 88% exact
      agreement after discussion), a general multiclass Cohen's kappa
      extending Chapter 1's binary version (33% raw agreement, kappa =
      0.150 -- "slight," on real two-rater data), a linear-weighted kappa
      variant (0.405 -- "moderate," same data), an adjudication process
      (6/24 items revised 2+ points, all moving the same direction -- a
      real, systematic bias caught, not random noise), a bias-correlation
      diagnostic (one rater's scores tracking tone at r=0.892 more
      tightly than the rubric's own accuracy target at r=0.427), and a
      combined recipe-gate capstone honestly reported as still FAILING
      (no re-calibration cadence scheduled) even after real,
      measurable improvement -- the same "real progress, not a finished
      ending" discipline Chapter 3 modeled. **A live Ollama call was
      checked fresh this session and succeeded** (13.4s round trip, a
      real "OK" response) -- this genuinely contradicts the two-failed-
      attempt result the interrupted prior part of this session had
      already recorded in `lesson.html`; the lesson's own live-testing
      note was corrected to report the fresh, successful finding
      honestly rather than let the earlier failed-attempt text stand
      uncorrected. See "Known Issues" below for the full disclosure.
      `lesson.html` contains 8 code-window script blocks (17 total
      `<pre><code>` elements), matching Chapters 2-3's own density
      exactly. Grounded in 4 real, live-verified sources (McHugh's
      "Interrater Reliability: The Kappa Statistic"; Pavlick and
      Kwiatkowski's "Inherent Disagreements in Human Textual Inferences,"
      aclanthology.org/Q19-1043; James's "Counting on Consensus,"
      arXiv:2603.06865; and Davani, Díaz, and Prabhakaran's "Dealing with
      Disagreements," arXiv:2110.05719). 8 exercises (Cresthaven Transit
      Authority/RiderReply, scoring 25/25 on `solution.py` after a
      genuine scoring-harness bug found and fixed this session -- see
      below), 8 practice scenarios (8 fresh fictional orgs, scoring 8/8
      on `solution.py`), plus two `ai-paired.html` solo-then-critique
      pages (Nethergate Public Library Consortium/OverdueDraft for
      exercises, Elmscroft Wildlife Rescue/IncidentDraft for practice), 8
      interview questions across all 4 levels, a real quiz, and **the
      L2 Assisted project's golden-set-and-ratings half** (Yewbridge
      Regional Health Network/CarePlanDraft, a partial scaffold combining
      Chapter 3's composition-audit discipline with this chapter's
      kappa/adjudication discipline against one shared, real 18-item
      two-rater dataset, scoring 10/10 on `solution.py`) -- see
      `quality-audits/chapter-04-audit.md`'s "Project-timing decision"
      for the full scoping reasoning; Chapter 6 adds the LLM-judge-
      calibration half on top of this scaffold later.
  - A genuine bug from the interrupted prior part of this session was
    found and fixed: `exercises/starter.py`'s `score_exercise_4()`
    checked for the wrong answer letter on the weighted-vs-unweighted
    kappa reasoning question (verified against a standalone numerical
    test on synthetic confusion matrices this session). Also, the
    exercises' pre-existing "Farrow Creek Transit Authority" org (also
    from before the interruption) was found to share its root word with
    two unrelated sibling-repo orgs and was renamed to "Cresthaven
    Transit Authority" across every file that referenced it -- see
    `quality-audits/chapter-04-audit.md` for both fixes' full detail.
  - Full file list this session built/completed under
    `chapters/chapter-04-human-evaluation-and-inter-annotator-agreement/`:
    `lesson.html` (8 code blocks, live-testing section corrected),
    `quiz.html`, `interview-questions.md`, `interview-questions.html`,
    `exercises/README.md`, `exercises/starter.py` (bug-fixed, renamed),
    `exercises/solution.py`, `exercises/index.html`,
    `exercises/ai-paired.html`, `practice/README.md`,
    `practice/starter.py`, `practice/solution.py`, `practice/index.html`,
    `practice/ai-paired.html`, `project/README.md`, `project/RUBRIC.md`,
    `project/starter.py`, `project/solution.py`, `project/index.html`.
    (`lesson.html`, `quiz.html`, `exercises/starter.py`, and
    `exercises/README.md` were already on disk from before this
    session's account-limit interruption, verified by full read and
    execution rather than assumed correct; everything else was built or
    corrected this resumed portion of the session.)
- [x] **Chapter 4 quality audit** (`quality-audits/chapter-04-audit.md`)
      — the project-timing decision stated explicitly (L2 project ships
      here, partial scaffold), the fresh-and-successful Ollama finding
      disclosed honestly alongside the correction it required to
      `lesson.html`'s own prior text, an honest self-critique, a
      fictional-org exclusion check (13 new orgs, one real collision
      found and fixed mid-session -- "Farrow" -> "Cresthaven" -- against
      every sibling repo on disk), full source-verification
      documentation, a code-density confirmation matching Chapters 2-3's
      own count exactly (8 code-window blocks, 17 total `<pre><code>`
      elements), and documentation of the exercise-4 scoring-harness bug
      found and fixed.
- [x] **Step 5: Validation (Chapter 4)** — `scripts/local_check.sh`
      re-run at the end of this session, including the new `project/`'s
      own `solution.py` — passed clean.
- [x] **Chapter 5 built and live — "Designing and Validating an LLM
      Judge," opening Module 3**. Hook: Pikeshire Regional Utilities
      Board's BillReply, a billing-dispute-response drafter whose team
      built BOTH a real golden set (Chapter 3's discipline) AND real
      calibrated human ratings (Chapter 4's discipline) correctly, then
      wired an LLM judge in front of the review queue using a one-sentence
      vague prompt and never once checked its scores against the human
      gold labels sitting right next to it. Builds the five-step **Judge
      Validation Recipe** (translate the rubric into a judge prompt with
      concrete scoring anchors; choose and justify the judge model;
      validate against real human gold labels with a computed agreement
      statistic; check the judge's own self-consistency across repeated
      calls; flag known bias patterns early as a preview, not the full
      Chapter 6 treatment). Runs 8 real, executed code blocks, 33 real
      live Ollama calls total: a deployed-judge audit (5/10 exact
      agreement with human gold, all 4 process steps missing), a rubric
      specificity check (0/2 required criteria named in the deployed
      prompt vs. 2/2 in the rebuilt one), a judge-model smoke test, a
      10-item live rubric-grounded judge run, a judge-vs-human validation
      step computing Pearson r and both kappa variants for the deployed
      AND rebuilt judges side by side (r: 0.156 -> 0.593, a real,
      substantial correlation gain; exact agreement: 5/10 -> 4/10, which
      did NOT improve by the same margin — reported honestly as two
      different, only partially overlapping signals, not smoothed into
      one tidy number), a 12-call self-consistency check (2/4 sampled
      items flagged inconsistent, including one item whose 3-run drift
      landed closest to the correct human score only on its LAST run), an
      early verbosity-bias preview (the deployed judge was the only one
      of three raters whose score-vs-length correlation moved in the
      direction real verbosity bias predicts, on data where length should
      have been punished), and a combined recipe gate honestly reported as
      still FAILING even after real, measured improvement (J5 flagged but
      not mitigated — Chapter 6's job). **This is the course's first
      chapter with a genuinely load-bearing live-Ollama dependency** — see
      "Known Issues" below for the full disclosure, including this
      session's own independent arithmetic re-verification of the
      lesson's central Step J3 numbers. Grounded in 4 real, live-verified
      sources (Arize AI's "How to Measure Human-LLM Judge Alignment";
      an anonymous "Reliability without Validity" LLM-judge study,
      arxiv.org/html/2606.19544v1; an anonymous "Judging the Judges" bias
      study, arxiv.org/html/2604.23178; and an anonymous "Self-Preference
      Bias in LLM-as-a-Judge," arxiv.org/abs/2410.21819). 8 exercises
      (Halden University Financial Aid Office/AppealDraft, scoring 25/25
      on `solution.py` after two genuine unfilled TODOs left over from
      the interrupted prior session were completed this session), 8
      practice scenarios (8 fresh fictional orgs, scoring 8/8 on
      `solution.py`), plus two `ai-paired.html` solo-then-critique pages
      (Thorncliff Regional Housing Trust/NoticeReview for exercises,
      Foxglen Community Mental Health Center/IntakeNoteReview for
      practice), 8 interview questions across all 4 levels, and a real
      quiz. **No project shipped this chapter** — see
      `quality-audits/chapter-05-audit.md`'s "Project-timing decision":
      the L2 Assisted project's golden-set-and-ratings half already
      shipped with Chapter 4 (Yewbridge Regional Health Network/
      CarePlanDraft); the judge-calibration half is Chapter 6's job,
      applied back onto that exact scaffold, per the curriculum map's own
      project ladder — not a new, separate project here.
  - Full file list this session built/completed under
    `chapters/chapter-05-designing-and-validating-an-llm-judge/`:
    `lesson.html` (8 code blocks, from before the interruption, verified
    and independently re-checked arithmetically rather than redone),
    `quiz.html`, `interview-questions.md`, `interview-questions.html`,
    `exercises/README.md` and `exercises/starter.py` (from before the
    interruption, verified unchanged), `exercises/solution.py` (from
    before the interruption, two genuine unfilled TODOs completed this
    session), `exercises/index.html`, `exercises/ai-paired.html`,
    `practice/README.md`, `practice/starter.py`, `practice/solution.py`,
    `practice/index.html`, `practice/ai-paired.html`.
- [x] **Chapter 5 quality audit** (`quality-audits/chapter-05-audit.md`)
      — the project-timing decision stated explicitly (no project this
      chapter), the fresh-and-successful-but-slower Ollama finding
      disclosed honestly, an independent arithmetic re-verification of
      `lesson.html`'s own Step J3 numbers (all 6 matched exactly), an
      honest self-critique, a fictional-org exclusion check (12 new orgs,
      four real candidate collisions found and struck before use —
      Ridgemont, Harrowgate, Fernwood, Pinecrest — against every sibling
      repo on disk), full source-verification documentation, a code-
      density confirmation matching Chapters 2-4's own count exactly (8
      code-window blocks), and documentation of the two genuine unfilled
      `exercises/solution.py` TODOs found and fixed.
- [x] **Step 5: Validation (Chapter 5)** — `scripts/local_check.sh`
      re-run at the end of this session — passed clean.

## Pending / Not Started

- [x] **Chapter 6 — "Judge Bias and Failure Modes"** (closing Module 3,
      LLM-as-Judge in Depth) — **built and live.** Continues Chapter 5's
      Pikeshire/BillReply judge into the full bias taxonomy (position,
      verbosity, self-preference, leniency-drift) and mitigation playbook.
      `lesson.html` (915 lines), `quiz.html`, `interview-questions.md`/`.html`
      built; the L2 project's judge-calibration half shipped as the
      sibling-directory extension `chapters/chapter-04-.../project/chapter6-extension/`
      (README, RUBRIC, starter.py, solution.py, index.html). Live Ollama
      bias probes were run for real against `llama3.2:latest` (position:
      10 calls/167s; verbosity: 16 calls/255s; self-preference: 9 calls;
      leniency: 64s) — **most probes returned null/weak signals on this
      small model (verbosity +0.00, self-preference +0.00, leniency drifted
      stricter not more lenient), disclosed honestly in-lesson rather than
      fabricated** — see `quality-audits/chapter-06-audit.md`. Verified:
      exercises 22/22, practice 8/8, ch4 project 10/10, extension 10/10;
      all starters fail cleanly; `scripts/local_check.sh` clean (note: its
      glob does not descend into the nested `chapter6-extension/` — that
      solution.py was verified manually at 10/10). Module 3 now complete.
- [x] **Chapter 7 — "Sample Size, Variance, and Confidence Intervals,"
      opening Module 4.** Shifts the course from "is this judge
      trustworthy?" (Module 3) to "is this measured NUMBER trustworthy?"
      Hook: Emberdale Logistics Group (fictional regional freight/parcel
      carrier), whose eval team pulls a 25-item golden-set pilot batch for
      its DelayReplyDraft tool, gets an 88% pass rate against an 80%
      launch bar, and ships a prompt change the same day with no variance,
      confidence interval, or sample-size check — a `STATS_CHECKLIST`
      audit shows all 4 statistical steps skipped. The chapter builds:
      variance and standard error of a mean score (SE = std/sqrt(n));
      a t-based 95% CI for the mean ([4.063, 4.737] on the pilot data,
      using a small hardcoded t-table rather than z, an honest upgrade
      over Chapter 3's z-only simplification); Wald vs. Wilson confidence
      intervals for a proportion (Wald produced an impossible 1.007 upper
      bound; Wilson correctly stayed in [0,1] at [0.700, 0.958], with its
      lower bound already below the 80% bar); a population-recheck reveal
      (a simulated, fixed-seed n=400 batch finding a true rate of 75.25%,
      entirely below the bar — closing the hook's loop honestly); the
      minimum-detectable-effect/sample-size formula, verified this
      chapter to be algebraically IDENTICAL to Chapter 3's own
      `recommended_min_n` heuristic and to NIST's textbook formula
      (confirmed at multiple delta values); and a percentile bootstrap CI
      (5000 resamples, matching the t-based CI for the mean at [4.040,
      4.680] but pinning to 1.000 for the pass rate near a boundary — a
      real, disclosed bootstrap weakness, not hidden). A reusable
      `eval_confidence_report()` gate bundles all of it into one ship/hold
      verdict. **No live Ollama call this chapter — a deliberate choice,
      not a failure**: Ollama was checked fresh (`/api/tags` responded
      immediately, `llama3.2:latest` confirmed installed) but a live
      capture was judged not worth the session risk for a statistics
      chapter that teaches equally well on disclosed, fixed-seed simulated
      data; see `quality-audits/chapter-07-audit.md` for the full
      reasoning. All 8 code-window blocks were independently re-extracted
      from the final `lesson.html` and re-run cumulatively this session,
      matching pasted output byte-for-byte. Four real sources verified
      live (NIST's sample-size, Wilson-interval, and bootstrap handbook
      pages; an arxiv paper on LLM benchmark score uncertainty), no
      redirects. Six real sibling-repo/own-course org-name collisions were
      found and struck before use (Millhaven, Thistledown, Aldermarsh,
      Corrigan, Halloway, and an intermediate Fenbrook attempt), replaced
      with 12 clean names, all re-verified. Exercises (Briarcombe
      Telecom/OutageReplyDraft) scored 25/25; practice bank (8 fresh orgs)
      scored 8/8; both starters fail cleanly at 0. Project-timing decision
      (see the chapter's own audit): **no standalone project this
      chapter** — the L3 Independent project ships after Chapter 8 per
      the curriculum map, since it requires a significance test (Chapter
      8's own subject) alongside sample size and confidence intervals.
      Registration updated (`assets/chapters-data.js`, root `index.html`
      hero-stats "7 of 13," `docs/curriculum/index.html` Chapter 7 card
      "Live," Module 4 feature card "In Progress"); `scripts/local_check.sh`
      re-run clean before this file was updated for handoff to Chapter 8.
- [ ] Chapters 8-13 (the rest of Modules 4-6) — not started, `.gitkeep`'d
      only.
- [ ] **L1 Guided project** — already shipped with Chapter 1 (Talbrook
      Freight Underwriters/RiskNote); Chapters 2-3 explicitly resolved
      not to ship a second project (see each chapter's own quality
      audit's project-timing decision). **L2 Assisted project** — the
      golden-set-and-ratings half shipped with Chapter 4 (Yewbridge
      Regional Health Network/CarePlanDraft, partial scaffold); Chapter 5
      explicitly did NOT extend it (see its own audit's project-timing
      decision — a fresh scenario was used instead so the Judge
      Validation Recipe could be taught in full before being applied back
      onto Yewbridge); the judge-calibration half is now Chapter 6's job,
      on top of that exact scaffold, not a separate project.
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
- **Ollama live-call failure, Chapter 3's own session**: a worse
  instance of the intermittent-hang pattern above. Three separate,
  well-budgeted attempts to complete a live `llama3.2:latest` chat
  completion all failed to return a response: an 18-item script (10+
  minutes, backgrounded, no fixed timeout, killed after showing
  essentially zero accumulated CPU time — a genuine hang, not slow
  computation); a single-message diagnostic via the `openai` client
  (270-second request timeout inside a 280-second wrapper, zero output);
  and a direct `ollama run llama3.2 "Say OK"` CLI call (150-second
  timeout) during which the underlying `llama-server` subprocess was
  confirmed via `ps` to be actively consuming 100% CPU the whole time —
  ruling out an idle hang for that specific attempt — and still did not
  return. `curl .../api/tags` succeeded throughout in every attempt,
  confirming the model was installed and the server reachable; the
  failure is specific to completing inference, not server availability.
  Chapter 3 proceeded without a live model call (explicitly permitted
  for that chapter — see its own quality audit's "Live-testing outcome"
  section for the full disclosure and the deterministic substitute used
  instead). This is a stronger signal than prior chapters' "slow but
  eventually successful" pattern; a future chapter with a load-bearing
  live-call requirement (Chapter 5 onward) should re-check Ollama fresh
  at the start of that session rather than assume either this session's
  failure or an earlier session's success generalizes, and should budget
  real contingency time for the possibility that live calls may not
  complete at all in a given session.
- **Ollama live-call SUCCESS, Chapter 4's own session (resumed portion)**:
  the interrupted prior portion of this same session had recorded two
  failed live-call attempts in `lesson.html`'s own draft text before the
  account-limit interruption. On resumption, a fresh check was run
  rather than trusting that stale text: `curl .../api/tags` responded
  immediately, and a single `curl -m 170` call to `/api/chat` ("Say OK")
  returned a real response -- `{"content": "OK"}` -- in 13.4 seconds
  total (about 12.1s one-time model load, under 200ms actual
  generation), exit code 0. This directly contradicts the two-failure
  result recorded earlier in the SAME session, which is itself the
  clearest evidence yet that this sandbox's Ollama reliability is
  genuinely intermittent within a session, not a stable state that
  degrades or recovers permanently. `lesson.html`'s own live-testing
  section was corrected to report this fresh finding rather than leave
  the stale failed-attempt text uncorrected. A future chapter with a
  load-bearing live-call requirement (Chapter 5 onward) should not
  assume either a fail or a success from any prior chapter (including
  this one) generalizes -- re-check fresh every session, and if a
  session itself spans an interruption/resumption, re-check again on
  resumption rather than trusting draft text written before the gap.
- **Ollama live-call SUCCESS but SLOWER, Chapter 5's own session (resumed
  portion)**: `curl .../api/tags` responded immediately, confirming the
  server reachable. A single `curl -m 170` call to `/api/chat` ("Say OK")
  returned a real response in **156.1 seconds** (`real 2m36.069s`) — the
  slowest smoke-test latency any chapter in this course has recorded so
  far (compare Chapter 4: 13.4s; this chapter's own pre-interruption
  `lesson.html` text: 78.8s and a second cold-load at 77.1s). Ollama's own
  reported timing fields showed ~150.7s was `load_duration` (one-time
  model load) against only 2 generated tokens — consistent with the
  established "slow load, fast generation" pattern, not a new hang
  signature, but a reminder that "slow" has no stable floor in this
  sandbox: budget 170s+ for a single smoke-test call, not just 120s, and
  expect real session-to-session (and even within-session) variance.
  Because this chapter's own load-bearing live content (33 model calls)
  was already captured in `lesson.html` from the pre-interruption portion
  of this same session, this session's fresh check served to confirm
  Ollama is still genuinely functional (not to re-capture new output) —
  see `quality-audits/chapter-05-audit.md`'s "Independent verification of
  `lesson.html`'s own numbers" for how the lesson's own statistics were
  confirmed correct without re-running all 33 calls. A future chapter
  with its own fresh load-bearing live-call requirement (none currently
  planned before Chapter 9-11's task-type evaluation chapters) should
  still re-check fresh rather than assume this session's 156s finding, or
  any prior chapter's finding, generalizes.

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

- **Session 1** (interrupted twice, resumed both times): built
  Discovery, the curriculum map, the full repository scaffold, and
  Chapter 1 in full, opening Module 1. The first interruption (a
  connection error) occurred immediately before PROJECT_STATE.md and
  AI_HANDOFF.md were written; on resumption, every pre-existing file was
  verified present via `ls`/`find` before those files were written,
  `scripts/local_check.sh` was located and re-run clean, and the
  repository was initialized with `git init` and committed for the first
  time (`a2c75fe`) — local-only, no remote created. The second
  interruption (a transient 403 "unable to verify organization
  membership" API auth error) occurred partway into building Chapter 2;
  on resumption, `lesson.html`, `quiz.html`,
  `interview-questions.md`/`.html`, and the full `exercises/` directory
  were verified complete and correct by full read (not just presence),
  `practice/starter.py` was found already on disk and verified correct,
  and the remaining `practice/` files (`README.md`, `solution.py`,
  `index.html`, `ai-paired.html`) were built to close out the chapter.
  Chapter 2 was completed in full, closing Module 1, registration was
  updated in `assets/chapters-data.js`/`index.html`/
  `docs/curriculum/index.html`, the L1-project-timing question was
  resolved explicitly (no second project this chapter — see
  `quality-audits/chapter-02-audit.md`), and `scripts/local_check.sh`
  was re-run clean before this file was updated for handoff to
  Chapter 3. Continuing the same session, Chapter 3 ("Designing Golden
  Sets and Eval Datasets") was built in full, opening Module 2. A live
  Ollama call was attempted for the chapter's hook and genuinely failed
  after three separate, well-budgeted attempts (see "Known Issues"
  above); rather than fabricate model output, the hook was rebuilt
  around a deterministic, no-LLM required-safety-phrase checker that
  makes the same point, disclosed honestly in both `lesson.html` and
  `quality-audits/chapter-03-audit.md`. All 8 of the chapter's other code
  blocks were executed for real and independently re-verified twice this
  session (standalone per-block and cumulatively in lesson order). The
  project-timing question was resolved explicitly a second time (no
  project this chapter either, for a different reason than Chapter 2's —
  see `quality-audits/chapter-03-audit.md`), registration was updated in
  `assets/chapters-data.js`/`index.html`/`docs/curriculum/index.html`,
  and `scripts/local_check.sh` was re-run clean before this file was
  updated for handoff to Chapter 4. Continuing the same session, Chapter
  4 ("Human Evaluation and Inter-Annotator Agreement") was started — a
  full `lesson.html`, `quiz.html`, `exercises/starter.py`, and
  `exercises/README.md` were built before this session hit an account
  session/usage-limit cutoff (the third interruption of this overall
  session, an infrastructure/account condition, not a content problem).
  On resumption, every pre-existing file was verified by full read (not
  just presence) before continuing: `lesson.html` was read in full and
  found complete and coherent (8 code-window blocks, matching Chapters
  2-3's own density bar exactly), all 8 were independently re-extracted
  and re-run (3 standalone, 5 cumulatively in lesson order) with output
  matching byte-for-byte. A fresh Ollama check was run per this course's
  own standing discipline and succeeded (13.4s round trip, real "OK"
  response) — this contradicted the two-failed-attempt text the
  interrupted prior portion had already written into `lesson.html`, so
  that section was corrected to report the fresh, honest finding rather
  than left stale (see "Known Issues" above). `exercises/solution.py`,
  `exercises/index.html`, and `exercises/ai-paired.html` were built to
  close out exercises; a genuine scoring-harness bug
  (`score_exercise_4()` checking the wrong answer letter) was found via
  independent numerical verification and fixed in both `starter.py` and
  the newly-built `solution.py`. The full `practice/` directory
  (`README.md`, `starter.py`, `solution.py`, `index.html`,
  `ai-paired.html`), `interview-questions.md`/`.html`, and the full
  `project/` directory (`README.md`, `RUBRIC.md`, `starter.py`,
  `solution.py`, `index.html` — the L2 Assisted project's golden-set-
  and-ratings half) were built new this resumed portion. A real
  sibling-repo org collision ("Farrow Creek Transit Authority," already
  on disk from before the interruption, sharing its root word with two
  unrelated sibling-repo orgs) was found and fixed via a repo-wide
  rename to "Cresthaven Transit Authority," re-verified clean, with
  affected scoring harnesses re-run to confirm the rename didn't break
  anything. The project-timing question was resolved explicitly (the
  L2 project's golden-set-and-ratings half ships here, a partial
  scaffold, per the curriculum map's own ladder — see
  `quality-audits/chapter-04-audit.md`), registration was updated in
  `assets/chapters-data.js`/`index.html`/`docs/curriculum/index.html`
  (Chapter 4 live, Module 2 marked complete), and
  `scripts/local_check.sh` was re-run clean, including the new
  `project/solution.py`, before this file was updated for handoff to
  Chapter 5. Continuing the same session, Chapter 5 ("Designing and
  Validating an LLM Judge") was started — a full `lesson.html` (8 code
  blocks, 33 planned live Ollama calls) and a partial `exercises/`
  directory (`starter.py`, `solution.py`, `README.md`) were built before
  this session hit a SECOND account session/usage-limit cutoff (the
  fourth interruption of this overall session). On resumption, every
  pre-existing file was verified by full read before continuing:
  `lesson.html` was read in full and found complete, coherent, and
  internally consistent with the density bar (8 code-window blocks,
  matching Chapters 2-4 exactly); rather than trust its Step J3 numbers
  at face value, this session independently reconstructed the judge and
  human-gold score dictionaries from the lesson's own printed output and
  re-ran the exact `pearson_r()`/`cohens_kappa()` functions standalone,
  confirming all 6 reported statistics matched exactly (see
  `quality-audits/chapter-05-audit.md`). A fresh Ollama check was run per
  this course's own standing discipline and succeeded, though slower than
  any prior chapter (156.1s for a smoke-test call, `load_duration`
  accounting for ~150.7s of it) — disclosed honestly rather than smoothed
  over (see "Known Issues" above). `exercises/solution.py` had two
  genuine unfilled TODOs left over from the interruption (Exercise 7's
  re-validation sentence, Exercise 8's completeness set), found by
  actually running the file rather than assuming a "solution" file was
  complete, and fixed this session. The full `practice/` directory
  (`README.md`, `starter.py`, `solution.py`, `index.html`,
  `ai-paired.html`), `exercises/index.html`, `exercises/ai-paired.html`,
  `quiz.html`, and `interview-questions.md`/`.html` were built new this
  resumed portion. Four real sibling-repo org-name collisions were found
  and struck before use (Ridgemont, Harrowgate, Fernwood, Pinecrest),
  replaced with clean names. The project-timing question was resolved
  explicitly (no project this chapter — the L2 project's judge-
  calibration half is Chapter 6's job, applied to the existing Yewbridge
  scaffold, per the pre-interruption plan already on record in this
  file), registration was updated in `assets/chapters-data.js`/
  `index.html`/`docs/curriculum/index.html` (Chapter 5 live, Module 3
  marked in progress), and `scripts/local_check.sh` was re-run clean
  before this file was updated for handoff to Chapter 6.
- **Session 2** (interrupted once, resumed): built Chapter 7 ("Sample
  Size, Variance, and Confidence Intervals"), opening Module 4. All
  required reading was done first (this file's prior "Next Recommended
  Task," Chapter 6's `lesson.html` for density/format calibration,
  Chapters 1 and 3 for the code-window pattern, `CURRICULUM_MAP.md` for
  the Chapter 7/8 scope split, `quality-audits/chapter-06-audit.md` for
  the running org-exclusion list, and Chapter 3's own "minimum-detectable-
  gap floor" section to ground this chapter's rigor tie-back). Ollama was
  checked fresh (`/api/tags` responded immediately, `llama3.2:latest`
  confirmed installed) but, per this chapter's own explicit permission
  and a deliberate judgment call disclosed honestly in-lesson and in
  `quality-audits/chapter-07-audit.md`, no live call was made — this
  chapter's statistics content teaches equally well on disclosed,
  fixed-seed simulated data, and a live capture would have added session
  risk for no teaching benefit. `lesson.html` was built with 8
  code-window blocks (variance/SE, t-based mean CI, Wald-vs-Wilson
  proportion CI, a population-recheck reveal, the sample-size formula
  verified identical to both Chapter 3's own heuristic and a live-fetched
  NIST source, a percentile bootstrap CI, and a reusable
  `eval_confidence_report()` gate) around a new hook org, Emberdale
  Logistics Group/DelayReplyDraft, whose 25-item pilot's 88% pass rate
  turned out to have a 95% CI already reaching below its own 80% launch
  bar — confirmed by a simulated 400-item recheck. All 8 blocks were
  independently re-extracted from the final `lesson.html` and re-run
  cumulatively this session, matching byte-for-byte. This session hit one
  interruption (an account session/usage-limit cutoff) partway through,
  immediately after `exercises/README.md`, `starter.py`, `solution.py`,
  and `index.html` were built; on resumption, every pre-existing chapter
  file was verified present via `find` before continuing (nothing was
  lost or redone), and `exercises/ai-paired.html`, the full `practice/`
  directory (`README.md`, `starter.py`, `solution.py`, `index.html`,
  `ai-paired.html`), `interview-questions.md`/`.html`,
  `quality-audits/chapter-07-audit.md`, and this file's own updates were
  built new this resumed portion. Six real org-name collisions were found
  and struck before use across both portions of the session (Millhaven,
  Thistledown, Aldermarsh, Corrigan, Halloway, and an intermediate
  Fenbrook attempt), replaced with 12 clean names spanning the lesson
  hook, exercises, and practice bank, all re-verified against every
  sibling `*-for-everyone` repo and this course's own Chapters 1-6 with a
  single consolidated grep pass. Exercises (Briarcombe Telecom) scored
  25/25, practice (8 fresh orgs) scored 8/8, both starters failed
  cleanly at 0. The project-timing question was resolved explicitly (no
  project this chapter — the L3 Independent project ships after Chapter
  8, since it needs a significance test alongside sample size and
  confidence intervals — see `quality-audits/chapter-07-audit.md`),
  registration was updated in `assets/chapters-data.js`/`index.html`/
  `docs/curriculum/index.html` (Chapter 7 live, Module 4 marked in
  progress, not complete), and `scripts/local_check.sh` was re-run clean
  before this file was updated for handoff to Chapter 8.

## Chapter 8 — COMPLETE (closes Module 4)

Chapter 8 ("Significance Testing for Model and Prompt Comparison") is
built, validated, registered, audited, and committed. All chapter files
exist and are real content: `lesson.html` (8 code-window blocks, 17 total
`<pre><code>` — matching the Ch. 1-7 density bar), `quiz.html`,
`interview-questions.md`+`.html`, `exercises/` and `practice/` (each with
`README.md`, `starter.py`, `solution.py`, `index.html`, `ai-paired.html`).
The chapter self-implements the paired permutation test, paired t-test,
and McNemar's test with Python stdlib only (`math`/`random`, no
`scipy.stats`), on disclosed fixed-seed simulated paired score data — no
live Ollama capture, by deliberate choice, disclosed in-lesson and in
`quality-audits/chapter-08-audit.md`. Registration updated:
`assets/chapters-data.js` (Ch. 8 now has a `path`, so it renders live),
`index.html` hero ("8 of 13 chapters live", "4 of 6 modules complete"),
`docs/curriculum/index.html` (Ch. 8 card "Live", Module 4 feature card
"Complete"). `scripts/local_check.sh` passes clean; exercises `solution.py`
scores 25/25, practice `solution.py` 8/8, both starters fail cleanly.
Fictional-org check found zero collisions across all sibling repos and
Chapters 1-7 for the 12 new orgs (Calderwood, Brackfield, Loxbury,
Fairwick, Amberfield, Duskfield, Cresthill, Fallowmere, Hartsbrook,
Winterbrook, Dunridge, Pallisworth). **Project-timing decision (recorded
in the Ch. 8 audit): the L3 Independent project is DEFERRED to a dedicated
follow-up session; `chapters/chapter-08-.../project/` is intentionally
empty (`.gitkeep` only). The L3 project is now fully unblocked.**

**Local-only**: still no remote/push until a human explicitly authorizes it.

## Chapter 9 — COMPLETE (opens Module 5, Evaluation by Task Type)

Chapter 9 ("Evaluating Classification and Extraction") is built, validated,
registered, audited, and committed. Module 5 shifts the course from
task-agnostic machinery (Modules 1-4) to per-task-type methodology,
starting with the task shape that shows up in almost every production LLM
pipeline somewhere: routing to a category, and pulling a field out of
unstructured text. Hook: **Vosswick Home Insurance's ClaimRoute**, a
ticket-classification-and-extraction tool whose team reported "90%
accuracy" and considered removing the human-in-the-loop review step,
without noticing that its rarest class (`cancellation`, 4% of traffic) had
a recall of exactly 0.000 — the same "one true aggregate number hides a
real per-segment failure" pattern Chapter 1 built for metric validity,
now applied to classification. Builds: confusion matrices; per-class
precision/recall/F1; macro vs. micro vs. weighted averaging (macro F1
0.727 exposed the collapse that weighted F1 0.884 and micro F1/accuracy
0.900 both hid); multi-label evaluation (subset accuracy vs. Hamming loss
vs. per-label F1); extraction's exact-match trap (0.400 exact-match vs.
0.787 mean token-level F1 on the same 10-item sample); span-level
exact-vs-partial (IoU-thresholded) matching; the precision-recall tradeoff
as real swept-threshold numbers; threshold selection against a stated
business constraint (0.70 selected threshold, precision=0.800,
recall=0.500); calibration via a self-implemented reliability diagram and
Expected Calibration Error (ECE=0.108, worst gap 0.204 in the [0.6, 0.8)
bucket, revealing the threshold's own precision claim rested on an
unchecked assumption); and a combined Task-Type Evaluation Recipe gate,
honestly reported as **HOLD** (2 of 3 checks failed) rather than
engineered toward a tidy ending.

`lesson.html` contains **12 code-window blocks (24 total `<pre><code>`
elements) — denser than every prior chapter's 8-block/17-element
convention**, a deliberate increase per this session's own density brief;
every block was actually executed in the scratchpad this session, with
pasted output matching real execution byte-for-byte. All metric code is
self-implemented in Python's standard library only (no `scikit-learn`,
`numpy`, or other third-party package). **Ollama was checked fresh and
genuinely used**: a first live classification call (170s timeout) failed
and was killed (exit code 28, a worse instance of this sandbox's
documented intermittent-hang pattern); a 280-second retry succeeded
(134.9s total, 132.0s of which was model load) and correctly classified a
live test message as `cancellation`, matching the chapter's own ground
truth — disclosed as an illustrative spot-check, not a substitute for the
chapter's own fixed, fully-reproducible 50-item dataset. Grounded in 4
real, live-verified sources (scikit-learn's confusion-matrix and
`precision_recall_fscore_support` docs; Rajpurkar et al.'s SQuAD paper,
arXiv:1606.05250; Guo et al.'s "On Calibration of Modern Neural Networks,"
arXiv:1706.04599; scikit-learn's probability-calibration guide).

8 exercises (Nettlebridge Credit Union/DisputeSort, 29/29 on
`solution.py`), 8 practice scenarios (8 fresh orgs, 8/8 on `solution.py`),
two `ai-paired.html` pages (Quarrymont Municipal Utilities/
ServiceRequestRoute for exercises, Alderpass Regional Hospital Network/
IntakeCategorize for practice), 8 interview questions across all 4 levels,
a real quiz, and **this chapter's own Module 5 applied-lab project**
(Ravensmoor Regional Water Authority's MeterDisputeSort — per the
curriculum map's own Module 5 lab description, "build a classification
eval with threshold selection," a single-chapter deliverable distinct from
the course's numbered L1-L4 ladder projects; `solution.py` scores a
perfect 27/27, combining 6 deterministic checks with a structurally-graded
open-ended launch decision memo). Fictional-org check found zero
collisions across all sibling repos and this course's own Chapters 1-8 for
13 new orgs (Vosswick, Nettlebridge, Quarrymont, Alderpass, Copperlane,
Brackendale, Harrowmere, Silverquill, Marlowick, Cindergate, Thistlebrook,
Oakenfield, Ravensmoor) — two candidate names (Fennimore, Coldharbor) were
caught colliding with sibling/own-course content and struck before use.
Registration updated: `assets/chapters-data.js` (Ch. 9 now has a `path`),
`index.html` hero ("9 of 13 chapters live"), `docs/curriculum/index.html`
(Ch. 9 card "Live", Module 5 feature card "In Progress").
`scripts/local_check.sh` passes clean; all three `solution.py` files
(exercises 29/29, practice 8/8, project 27/27) run clean, all three
starters fail cleanly (low score, no crash) with every TODO unfilled. See
`quality-audits/chapter-09-audit.md` for full detail.

**Local-only**: still no remote/push until a human explicitly authorizes it.

## Chapter 10 — COMPLETE (Module 5, middle chapter)

Chapter 10 ("Evaluating Generation, RAG, and Multi-Turn Systems") is built,
validated, registered, audited, and committed. It continues Module 5
(Evaluation by Task Type) with faithfulness/groundedness for generated and
RAG output (does the output actually reflect the retrieved/source content,
without fabrication), relevance (does the output answer what was asked),
and multi-turn-specific evaluation (coherence across turns, goal completion
across a whole conversation). Hook: **Mossvale Regional Library Network's
StackFinder**, a RAG patron-support assistant whose team's ONLY check was
an LLM-judge relevance rating (4.75/5 mean) — while StackFinder confidently
fabricated a $0.25/day late-fee schedule the library doesn't charge (the
real policy is fine-free) and invented a $12 passport-photo service the
retrieved passage never mentioned. Builds: claim decomposition (following
RAGAS's own three-step faithfulness definition); a self-implemented
lexical-overlap faithfulness scorer (0.000 on the fabricated `late_fee`
item, mean 0.800 across a 10-item batch); a self-implemented relevance
scorer (harmonic mean of question-term coverage and answer focus, mean
0.511); a faithfulness/relevance divergence demonstration
(`passport_photos`: relevance 0.588/faithfulness 0.000 vs.
`checkout_limit`: faithfulness 1.000/relevance 0.000 — two opposite,
differently-dangerous failure modes a blended score would erase); an
honestly-disclosed negation-blindness limitation (`programs_registration`
scored 1.000 "faithful" despite directly contradicting its context, because
"registration" and "required" overlap on both sides of a negation flip); a
faithfulness-threshold sensitivity sweep; a reusable per-item RAG quality
report (FABRICATION/OFF_TOPIC/NEEDS_REVIEW/OK flags); multi-turn
slot-consistency coherence scoring (a real cross-turn contradiction caught
at coherence 0.667); full-transcript goal-completion checklist scoring (a
friendly-but-unresolved conversation correctly scored 0.000 despite a
warm final turn); a real live model call scored against the same
faithfulness/relevance functions; and a combined RAG-faithfulness-and-
multi-turn eval gate, honestly reported as **HOLD** (all four checks
failed: faithfulness 0.800 vs. 0.90 floor, relevance 0.511 vs. 0.70 floor,
coherence 0.833 vs. 0.90 floor, goal completion 0.500 vs. 0.80 floor).

`lesson.html` contains **13 code-window blocks (26 total `<pre><code>`
elements) — denser than Chapter 9's own 12-block/24-element convention**,
per this chapter's own brief to match or exceed that bar; every block was
actually executed in the scratchpad this session, with pasted output
matching real execution byte-for-byte. All metric code is self-implemented
in Python's standard library only (no `scikit-learn`, `numpy`, `ragas`, or
other third-party package). **Ollama was checked fresh and genuinely used,
twice**: an exploratory smoke-test call (103.0s total, 89.9s model load)
and the featured live call in-lesson (141.0s total), both completing
successfully within a single 280-second timeout each — no retry needed,
unlike Chapter 9's own first-attempt failure. The featured call's real,
disclosed result is a genuinely mixed one: the model's actual answer was
substantively correct but paraphrased heavily enough that lexical overlap
with its source context dropped below the 0.5 threshold on both of its
claims, producing a faithfulness score of 0.000 on a claim that was not
actually a fabrication — the honest mirror-image of the negation-blindness
limitation, disclosed directly rather than cherry-picked into a cleaner
story. Grounded in 4 real, live-verified sources (RAGAS's own faithfulness
metric docs, quoting the exact three-step process and formula; RAGAS's own
answer-relevancy metric docs; Renze and Goodrich et al.'s "MultiChallenge,"
arXiv:2501.17399, on multi-turn conversational coherence; Manakul, Liusie,
and Gales's "SelfCheckGPT," arXiv:2303.08896, on hallucination detection).

8 exercises (Larkhaven Community College/CourseAdvisor, 32/32 on
`solution.py`), 8 practice scenarios (8 fresh orgs, 8/8 on `solution.py`),
two `ai-paired.html` pages (Duskharbor Maritime Authority/PortBrief for
exercises, Elderglen Senior Care Network/CareChat for practice), 8
interview questions across all 4 levels, a real quiz, and **this chapter's
own Module 5 applied-lab project** (Redmere Home Appliance Company's
ManualAssist — per the curriculum map's own Module 5 lab description,
"build a RAG-answer faithfulness/groundedness eval," a single-chapter
deliverable distinct from the course's numbered L1-L4 ladder projects;
`solution.py` scores a perfect 38/38, combining 4 deterministic checks with
a structurally-graded open-ended launch decision memo). Fictional-org check
found zero collisions across all sibling repos and this course's own
Chapters 1-9 for 13 new orgs (Mossvale, Larkhaven, Duskharbor, Elderglen,
Foxhollow, Cragmere, Wintermere, Stonebridge, Hollybrook, Thornwick,
Wrenmoor, Ashenfield, Redmere) — nine candidate names (Fernbridge,
Briarhollow, Marrowgate, Cobblestone, Nightshade, Ferngate, Oakmere,
Bramblewick, Hazelcombe) were caught colliding with sibling/own-course
content and struck before use. Registration updated: `assets/chapters-data.js`
(Ch. 10 now has a `path`), `index.html` hero ("10 of 13 chapters live"),
`docs/curriculum/index.html` (Ch. 10 card "Live"; Module 5 feature card
left "In Progress" since Chapter 11 still closes the module).
`scripts/local_check.sh` passes clean; all three `solution.py` files
(exercises 32/32, practice 8/8, project 38/38) run clean, all three
starters fail cleanly (low score, no crash) with every TODO unfilled. See
`quality-audits/chapter-10-audit.md` for full detail.

**Local-only**: still no remote/push until a human explicitly authorizes it.

## Chapter 11 — COMPLETE (closes Module 5, Evaluation by Task Type)

Chapter 11 ("Evaluating Agents and Tool-Use") is built, validated,
registered, audited, and committed. It closes Module 5 (Evaluation by Task
Type — Chapters 9-11 all live) with task completion rate, step-level
trajectory evaluation, and tool-call correctness (right tool, right
arguments, right order) for agentic systems — explicitly output-quality
evaluation of a trajectory an agent already produced, not agent
architecture or orchestration design, per the curriculum map's own scope.
Hook: **Stormridge Outdoor Gear Co.'s OrderPilot**, a customer-support
agent whose team's only check was whether SOME resolving tool call
(a refund or address update) appeared anywhere in a trajectory — 87.5%
(7/8) of pilot tickets scored "resolved" under that proxy, while the real
task completion rate, checked against each ticket's actual correct
outcome, was only 50% (4/8). Builds: a self-implemented longest-common-
subsequence (LCS) trajectory alignment by tool name; per-key exact-match
argument scoring; a combined per-step classifier (CORRECT/WRONG_ARGS/
WRONG_TOOL/MISSING_STEP/EXTRA_STEP); an independent dependency/order-
violation checker (2 real violations found: a refund issued with no
return-status check at all, and a refund issued one step before its
required return-status check); ground-truth task completion vs. the naive
proxy; a completion-vs.-trajectory-quality divergence demonstration
(Ticket 6 reached the correct outcome while violating a hard dependency
rule); tool-call precision/recall (15/21 = 0.714 precision, 15/24 = 0.625
recall); an argument-matching threshold sensitivity sweep; a live
tool-calling model call scored against its own gold trajectory; and a
combined Agent-Trajectory Eval gate, honestly reported as **HOLD** (all
three checks failed: task completion 0.500 vs. 0.80 floor, tool-call
precision 0.714 vs. 0.90 floor, 2 order violations vs. a 0 floor). **A
real, disclosed limitation was found by actually running this chapter's
own code**: the step classifier's 1-for-1 substitution heuristic
mislabeled a pure ordering problem (Ticket 6) as a `WRONG_TOOL`
substitution, because its LCS alignment left two IDENTICALLY-NAMED
`check_return_status` steps unmatched at swapped positions — caught only
because the independent `order_violations()` check, which never consults
the alignment, correctly flagged the same ticket as an order violation
regardless. Named explicitly in-lesson (its own dedicated section) as a
worked demonstration of this course's own standing discipline: an eval
harness deserves the same skepticism as the system it evaluates.

`lesson.html` contains **14 code-window blocks (28 total `<pre><code>`
elements)**, exceeding Chapter 10's own 13/26. Every block was
independently re-extracted from the final `lesson.html` and re-run
cumulatively this session (skipping only the one live-network block),
matching pasted output byte-for-byte after one real formatting bug (a
missing header-spacing gap) was found and fixed by that same verification
pass. Grounded in 3 real, live-verified sources (an anonymous
"TRAJECT-Bench" paper, arXiv:2510.04550, whose own three-dimension
breakdown — tool selection correctness, argument correctness, dependency/
order satisfaction — is the direct structural source for this chapter's
own framing; the Berkeley Function Calling Leaderboard's project page; and
its own AST-evaluation methodology blog post, quoted directly for its
"right function name / correct required parameters / no extraneous
parameters / correct parameter values" correctness criteria). **Ollama was
checked fresh and genuinely used for one live tool-calling call**, via the
`openai` package's `tools` parameter against a 4-tool schema — it
succeeded but took **432.7 seconds**, the slowest single live-call latency
recorded by any chapter in this course to date, and returned a
syntactically perfect `escalate_to_human` call that nonetheless skipped
both verification steps its own system prompt required — a genuine,
disclosed finding about tool-call SELECTION reliability at 3B scale,
distinct from (and better than) JSON-syntax reliability. Given that
latency, only one live call was made; the rest of the chapter's teaching
data is fixed, disclosed, hand-constructed trajectories, the same
deterministic-substitute precedent Chapter 3 established. A second,
unplanned re-execution of the same live call during this session's own
code-verification pass (an off-by-one block-index slip) returned much
faster and produced a DIFFERENT tool call (`check_return_status`) — real,
disclosed evidence of genuine sampling non-determinism, noted in the audit
but not used in `lesson.html`, which reports only the original captured
call.

8 exercises (Millstone Regional Hospital Network/ApptPilot, 33/33 on
`solution.py`), 8 practice scenarios (8 fresh orgs, 8/8 on `solution.py`),
two `ai-paired.html` pages (Wrenfall Public Transit Authority/RouteAssist
for exercises, Duskvale Event Planning Collective/VendorBot for practice),
8 interview questions across all 4 levels, a real quiz, and **this
chapter's own Module 5 applied-lab project** (Wickfield IT Services'
HelpDeskPilot — per the curriculum map's own Module 5 lab description,
"build an agent-trajectory eval," a single-chapter deliverable distinct
from the course's numbered L1-L4 ladder projects; `solution.py` scores a
perfect 40/40, combining per-step trajectory classification, an
order-violation checker enforcing "identity must be verified before any
password reset or access grant" as a real security requirement, ground-
truth task completion, a combined gate, and a structurally-graded launch
decision memo — HOLD verdict, task completion 0.700, tool-call precision
0.750, 2 order violations, both security-relevant). Fictional-org check
found zero collisions across all sibling repos and this course's own
Chapters 1-10 for 13 new orgs (Stormridge, Millstone, Wrenfall, Duskvale,
Cragfield, Alderwick, Foxmere, Harrowdale, Brackenford, Oldmarsh,
Ravensworth, Hallowick, Wickfield) — several candidate names (Thistlewood,
Grovemont, Ashcombe, Fenwick, Coldwater, Pinehaven, Larkspur, Nettlewood,
Rushbrook) were caught colliding with sibling/own-course content and
struck before use. Registration updated: `assets/chapters-data.js` (Ch. 11
now has a `path`), `index.html` hero ("11 of 13 chapters live", "5 of 6
modules complete"), `docs/curriculum/index.html` (Ch. 11 card "Live";
Module 5 feature card updated from "In Progress" to "Complete", matching
how Chapter 8 closed Module 4 and Chapter 6 closed Module 3).
`scripts/local_check.sh` passes clean (verified via `bash -x` trace to
pick up and execute all three of Chapter 11's own `solution.py` files);
all three `solution.py` files (exercises 33/33, practice 8/8, project
40/40) run clean, all three starters fail cleanly (low score, no crash)
with every TODO unfilled. See `quality-audits/chapter-11-audit.md` for
full detail, including the running fictional-org exclusion list now at
**134 orgs across Chapters 1-11**.

**Local-only**: still no remote/push until a human explicitly authorizes it.

## Chapter 12 — COMPLETE (opens Module 6, Evaluation Infrastructure and Capstone)

Chapter 12 ("Building an Evaluation Platform") is built, validated,
registered, audited, and committed. It opens Module 6, a genuine shift in
kind from Chapters 9-11: not a new metric family, but the infrastructure
that turns one-off, correctly-built eval scripts (Chapters 1-11's own
discipline) into a shared, versioned, monitored system serving multiple
products over time. Hook: **Thornquist Home Services Group**, a fictional
holding company running three LLM products (QuoteDraft, DispatchNotes,
ClaimReplyDraft) each with its own correctly-built launch-time eval and
zero shared infrastructure across them — an undocumented model swap on
DispatchNotes went undetected for 21 days until a customer complaint
forced a manual re-run, by which point nobody could say exactly when the
regression started. Builds four pieces of infrastructure: **dataset
versioning** (content-hash snapshots, a diff naming exactly which items
silently changed); **a run registry** (every eval run as an immutable,
timestamped record, not a single overwritten "latest score"); **drift
detection** (a self-implemented Population Stability Index, with a real,
disclosed limitation found by actually running the code — PSI's own
verdict changed depending on bin count on a 30-item-per-run sample,
confirming a noisy early "moderate drift" reading at 5 bins was pure
noise once checked at 3 bins); and **a regression gate** (reusing Chapter
8's own paired permutation test as a black box, not re-derived, correctly
pinpointing the exact day of the real model swap with zero lag, unlike
PSI's noisier early signal). A combined CI-style gate, a multi-product
dashboard, and a governance/ownership audit tie the four pieces together;
a counterfactual closing calculation shows the platform's own regression
gate would have caught DispatchNotes' regression the same day it
happened (0 days undetected) versus the actual 21-day gap. Final combined
Evaluation Platform Recipe report: 2 of 3 products PASS, DispatchNotes
still FAILS — an honest result, not engineered toward a tidy ending
(building the platform made the regression visible and attributable, not
fixed).

`lesson.html` contains **14 code-window blocks (28 total `<pre><code>`
elements)**, matching Chapter 11's own 14/28 exactly rather than
regressing below it. All logic is self-implemented in Python's standard
library only (`hashlib`, `json`, `math`, `random`, `statistics`,
`urllib.request`) — no `scikit-learn`, `numpy`, or third-party MLOps/
eval-platform package (MLflow, Braintrust, and LangSmith are cited as
real-world context, not dependencies). **No load-bearing live-Ollama call
this chapter — a deliberate, disclosed judgment call**: drift and
regression detection are inherently about change OVER TIME, which a
single-session live call cannot manufacture, so the core 10-run
DispatchNotes history is disclosed, fixed-seed simulated data
(`random.seed(1201)`), the same precedent Chapters 7-8 established. Ollama
was checked fresh (`/api/tags` responded immediately; a smoke-test call
completed in 68.7 seconds) and, since it was healthy, ONE additional
illustrative (not load-bearing) live call was made — a real dispatch-note
summary scored against a self-implemented required-facts checker (5/5
facts present) and logged into the same run registry, returning in 16.0
seconds. Grounded in 4 real, live-verified sources (Fiddler AI's PSI
formula/threshold reference; MLflow's own "Regression Testing and CI/CD"
docs; Braintrust's own "Datasets" docs; and an anonymous "Evaluation-
Driven Development of LLM Agents," arXiv:2411.13768, whose own framing of
evaluation as "a continuous, governing function rather than a terminal
checkpoint" closes the chapter and previews Chapter 13). A genuine
structural bug was found and fixed by this session's own cumulative
re-execution pass: the run-registry code block as first drafted only
logged DispatchNotes' own history, while later sections iterate over all
three products, raising an `IndexError` — fixed by extending that block
to log all three products' histories, disclosed directly in the audit
rather than silently patched.

8 exercises (Maplecrest Municipal Transit Authority/RiderReplyBot, 38/38
on `solution.py`), 8 practice scenarios (8 fresh orgs, 8/8 on
`solution.py`), two `ai-paired.html` pages (Larchfield Community Bank/
LoanNoteDraft for exercises, Wexbourne Regional Airport Authority/
GateAssist for practice), 8 interview questions across all 4 levels, a
real quiz, and **this chapter's own Module 6 applied-lab project**
(Ashenmoor Telehealth Network's VisitNoteDraft — per the curriculum map's
own Module 6 assessment, "infrastructure-design exercise," a
single-chapter deliverable distinct from the course's numbered L1-L4
ladder projects, none of which land in Module 6; `solution.py` scores a
perfect 46/46, combining dataset-version diffing, a self-implemented PSI,
a regression gate built on a given significance test, a combined gate,
and a structurally-graded platform-hardening memo — FAIL verdict, PSI
1.91689 significant drift, regression diff -0.1191 at p=0.0, 2 silently
changed dataset items, no ownership on file). Fictional-org check found
zero collisions across all sibling repos and this course's own Chapters
1-11 for 13 new orgs (Thornquist, Maplecrest, Larchfield, Wexbourne,
Hollowfen, Marrowick, Cairnhollow, Cloverfen, Ravenglass, Wickmere,
Faldstone, Grimsdale, Ashenmoor) — 17 candidate root words (Hartwell,
Emberlynn, Vantage, Fennwick, Ironvale, Sable, Corrigan, Pemberton,
Brindlewood, Solmere, Ashford, Rookwood, Quillmark, Grantham, Windmere,
Emberglass, Sootmarsh) were caught colliding with sibling/own-course
content and struck before use. Registration updated:
`assets/chapters-data.js` (Ch. 12 now has a `path`), `index.html` hero
("12 of 13 chapters live"), `docs/curriculum/index.html` (Ch. 12 card
"Live"; Module 6 feature card updated to "In Progress," since Chapter 13's
capstone still closes the module). `scripts/local_check.sh` passes clean
(verified via `bash -x` trace to confirm it picks up and executes all
three of Chapter 12's own `solution.py` files); exercises 38/38, practice
8/8, project 46/46; all three starters fail cleanly (low/no score, no
crash) with every TODO unfilled. See `quality-audits/chapter-12-audit.md`
for full detail, including the running fictional-org exclusion list now at
**147 orgs across Chapters 1-12**.

**Local-only**: still no remote/push until a human explicitly authorizes it.

## Chapter 13 — COMPLETE (closes Module 6, and the course)

Chapter 13 ("Capstone: Designing a Complete LLM Evaluation System") is
built, validated, registered, audited, and committed — **this is the
course's FINAL chapter.** It closes Module 6 (Evaluation Infrastructure
and Capstone) and, with it, the entire 13-chapter course. It is a
synthesis chapter, not a new-discipline chapter: it composes every one of
Chapters 1-12's own disciplines — metric validity (Ch. 1-2), golden-set
construction (Ch. 3), human evaluation and agreement (Ch. 4), LLM-judge
design and bias mitigation (Ch. 5-6), statistical rigor (Ch. 7-8),
task-type methodology (Ch. 9-11), and evaluation infrastructure (Ch. 12)
— into one **Evaluation System Design Recipe** (8 steps), applied end to
end.

Hook: **Corvane Digital Bank**, a fictional online-only retail bank
running **CorvaneAssist**, a two-surface product: **KnowledgeReply** (a
RAG surface answering policy questions by retrieving from a knowledge
base) and **ActionAgent** (an agent/tool-use surface performing real
account actions). Each surface was built by a different team applying a
different partial slice of this course's own discipline, and neither had
ever been evaluated as one coherent system. The chapter runs all 8 recipe
steps as real, executed code against this scenario: task-type
decomposition (confirming KnowledgeReply is Ch. 10's methodology,
ActionAgent is Ch. 11's); a per-surface stratified golden-set plan (Ch. 3);
a metric-validity check (Ch. 1-2, both surfaces 1/4 — right metric family,
not yet validated); a human baseline (Ch. 4, kappa = 0.667, "substantial");
judge validation and bias mitigation (Ch. 5-6, r = 0.929 but 2 of 4 bias
mitigations still open); statistical rigor (Ch. 7-8, a t-based CI and a
paired permutation test finding a 15-point raw gap was NOT significant,
p = 0.3615); each surface's own task-type metric (Ch. 10's groundedness
catching a fabricated claim at 0.50; Ch. 11's trajectory match catching a
wrong-tool call); and infrastructure (Ch. 12's content-hash versioning and
PSI, finding real drift at 0.362). One illustrative (not load-bearing)
live Ollama judge call scored a real KnowledgeReply answer 3/5, honestly
catching a subtle framing mismatch, not cherry-picked. A final combined
**System Readiness Gate** honestly reports **HOLD on both surfaces** — a
real result, not engineered toward a tidy ending, matching every prior
chapter's own discipline.

`lesson.html` contains **14 code-window blocks (28 total `<pre><code>`
elements)**, matching Chapter 12's own 14/28 exactly. All logic is
self-implemented in Python's standard library only, reusing each Chapter
1-12 implementation directly rather than re-deriving new machinery — a
deliberate synthesis choice, stated explicitly in-lesson. Grounded in 2
new real, live-verified sources (FutureAGI's 2026 evaluation-architecture
guide — "heuristics on every span, distilled judges on a sample, humans on
the gold-set"; Arize AI's LLM/agent evaluation guide — "agents fail along
a path, not only in a final answer") plus a re-verified Fiddler AI PSI
citation from Chapter 12.

8 exercises (Thistlewick Regional Utilities/UtilityAssist, 33/33 on
`solution.py`), 8 practice scenarios (8 fresh orgs, 8/8 on `solution.py`),
two `ai-paired.html` pages (Fenbright Telehealth Network/SymptomAssist for
exercises, Hallowcrest Logistics Group/RouteAssist for practice), 8
interview questions across all 4 levels, a real quiz, and **the L4
Architecture Challenge project** — Corranmoor Health Network's CarePath (a
two-component product: CarePath Answers, RAG; CarePath Scheduler,
agent/tool-use). Per `ai-engineering-for-everyone`'s own Chapter 13
precedent, the project uses a written design-document artifact
(`DESIGN_DOCUMENT_TEMPLATE.md`, no fixture-data scaffold), with
`self_check.py` mechanically verifying section-presence and
`checks`-to-`verdict` arithmetic (reusing this chapter's own
`system_readiness_gate()` logic directly), a 6-criterion `RUBRIC.md`
(24/30 passing bar), and `solution/SOLUTION_DESIGN_DOCUMENT.md` — an
honest reference response, both components landing at HOLD, not an
engineered-clean PASS.

Fictional-org check found zero collisions across all sibling repos and
this course's own Chapters 1-12 for 13 new orgs (Corvane, Thistlewick,
Fenbright, Hallowcrest, Wrenhollow, Duskharrow, Palegrove, Marrowvale,
Brindlefen, Grayfen, Ashveil, Vespera, Corranmoor) — 12 candidate root
words (Oakspire, Sablewood, Wintermere, Millrace, Cindergate, Larkspur,
Nettlebrook, Foxhollow, Quenby, Rindlewood, and two malformed candidates)
were caught colliding or discarded before use. **Final exclusion list: 160
orgs across Chapters 1-13, closed for the course.**

Registration updated: `assets/chapters-data.js` (Ch. 13 now has a `path`),
`index.html` hero ("13 of 13 chapters live" / "6 of 6 modules complete"),
`docs/curriculum/index.html` (Ch. 13 card "Live"; Module 6 feature card
updated to "Complete"). `scripts/local_check.sh` passes clean across the
whole repo; exercises 33/33, practice 8/8, project's own structural
self-check PASS; all three starters fail cleanly. See
`quality-audits/chapter-13-audit.md` for full detail, including its Part 2
whole-repo course-completion validation pass (every registration surface
re-verified for all 13 chapters together, all 6 modules and all 4 project
tiers confirmed against `docs/curriculum/CURRICULUM_MAP.md`).

**Local-only**: still no remote/push until a human explicitly authorizes
it — this remains true even now that the course is complete.

## Course Status: Complete

**All 13 of 13 chapters and all 6 of 6 modules are built, registered, and
passing every local check.** This replaces the "Next Recommended Task"
section every prior session's update carried — there is no Chapter 14, and
this course does not grow beyond the 13-chapter, 6-module scope
`docs/curriculum/CURRICULUM_MAP.md` always specified.

Chapter 13, "Capstone: Designing a Complete LLM Evaluation System," closed
Module 6 (Evaluation Infrastructure and Capstone) and the course itself as
its own L4 Architecture Challenge project — see "Chapter 13 — COMPLETE"
above for the full build record and `quality-audits/chapter-13-audit.md`
for the complete audit, including its Part 2 whole-repo
course-completion validation pass.

**Whole-repo validation, run in the same session Chapter 13 shipped:**

- Every registration-staleness location checked for EVERY chapter 1-13
  together, not just Chapter 13: `assets/chapters-data.js` has a `path`
  for all 13 chapters (confirmed via `grep -c "path:"` returning 13);
  `index.html`'s hero stats read "13 of 13 chapters live" / "6 of 6
  modules complete"; `docs/curriculum/index.html` has all 13 chapter cards
  reading "Live" (confirmed via `grep -c "— Live</span>"` returning 13,
  zero "Planned"/"In Progress" strings remaining) and all 6 module feature
  cards independently re-confirmed reading "Complete" — Modules 1-5 were
  already "Complete" from prior sessions, re-read directly this session
  rather than assumed; Module 6 was updated from "In Progress" to
  "Complete" this session specifically.
- `scripts/local_check.sh` passes clean across the entire repo: folder
  structure, placeholder-text scan, Python syntax check, every
  `exercises/solution.py`/`project/solution.py`/`practice/solution.py`
  across all 13 chapters (including Chapter 13's own three files and
  Chapter 6's nested `chapter6-extension/` solution, verified manually
  per that chapter's own audit note), JS syntax/chapter-path validation,
  and a secrets scan.
- All 4 project tiers (L1-L4) confirmed genuinely present and consistent
  with `docs/curriculum/CURRICULUM_MAP.md`'s own promises: **L1 Guided**
  (Chapter 1, Talbrook Freight Underwriters/RiskNote); **L2 Assisted**
  (Chapter 4's golden-set-and-ratings half plus Chapter 6's
  judge-calibration extension, Yewbridge Regional Health Network/
  CarePlanDraft); **L3 Independent** (shipped after Chapter 8, applied
  further through Module 5 per each intervening chapter's own
  project-timing decision); **L4 Architecture Challenge** (Chapter 13,
  Corranmoor Health Network/CarePath — a business-problem-only, no-scaffold
  design document, the same artifact shape `ai-engineering-for-everyone`'s
  own Chapter 13 used for its own L4 project).
- All 6 modules confirmed complete against `docs/curriculum/
  CURRICULUM_MAP.md`'s own 6-module structure, each with its
  curriculum-map-promised assessment shape present: Module 1 (Ch. 1-2),
  Module 2 (Ch. 3-4), Module 3 (Ch. 5-6), Module 4 (Ch. 7-8), Module 5
  (Ch. 9-11), Module 6 (Ch. 12-13).
- `AI_HANDOFF.md`'s own completion record updated to state the course is
  fully built, mirroring `ai-engineering-for-everyone`'s own "the course is
  complete" framing.
- This section itself replaces the prior "Next Recommended Task" section,
  per the plan laid out in the now-superseded section below.

**What remains, honestly**, per `quality-audits/chapter-13-audit.md`'s
Part 2 section:

- GitHub remote/push — **not done, deliberately.** This repo stays
  local-only until a human explicitly authorizes a push, matching
  `ai-engineering-for-everyone`'s own policy of staying local-only pending
  the user's review even after course completion. Do not add a remote or
  push without explicit human authorization, even now that the course is
  finished.
- GitHub Pages — not applicable until a remote exists.
- Everything else — all 13 chapters' lessons, quizzes, exercises, practice
  banks, interview questions, projects, and quality audits; all 6 modules'
  own assessments; all 4 project tiers; every registration surface; and a
  clean `scripts/local_check.sh` run across the whole repo — is genuinely
  done.

## Superseded: prior "Next Recommended Task" and completion plan for Chapter 13 (preserved for history)

**Build Chapter 13, "Capstone: Designing a Complete LLM Evaluation
System"** — **this is the course's FINAL chapter.** Chapter 12 ("Building
an Evaluation Platform") is complete and live, opening Module 6 — all of
Modules 1-5 are complete and Module 6 is "in progress" with only Chapter
13 left. Once Chapter 13 ships, all 13 of 13 chapters and all 6 of 6
modules are complete and this course is FULLY BUILT — whoever builds this
chapter must also handle course-completion wrap-up, not just Chapter 13's
own files. (This plan was carried out in full; see "Chapter 13 — COMPLETE"
and "Course Status: Complete" above for the actual result.)

**Scope per `docs/curriculum/CURRICULUM_MAP.md`**: Module 6's assessment
for Chapter 13 is "capstone rubric (Ch. 13, architecture challenge, Level
4)" — this IS the course's **L4 Architecture Challenge** project tier
("design and defend a complete evaluation system for a realistic
multi-task LLM product; business/system problem only, no scaffold" — a
genuine escalation from L1 (mini golden set, guided), L2 (partial
scaffold), and L3 (no scaffold but single comparison, applied across task
types) that came before it). Chapter 13 should compose EVERY discipline
this course has built, explicitly and by name: metric validity (Ch. 1-2),
golden-set construction (Ch. 3), human evaluation and agreement (Ch. 4),
LLM-judge design and bias mitigation (Ch. 5-6), statistical rigor (Ch.
7-8), task-type-specific methodology (Ch. 9-11), and evaluation
infrastructure (Ch. 12) — into one coherent, defensible evaluation-system
design for a realistic multi-task LLM product (a product that itself
spans more than one task type, e.g. a system with both a RAG/generation
surface and an agentic/tool-use surface, so the design genuinely has to
reach across Chapters 9-11's separate methodologies, not just pick one).
Per `ai-engineering-for-everyone`'s own capstone precedent (its Chapter 13
closed that course's Module 6 the same way), a capstone chapter is
legitimately allowed to be primarily a design-and-defend exercise with no
new runnable mechanism of its own if that's genuinely the right shape —
don't force an artificial new metric or algorithm in just to hit a
code-density bar that may not apply the same way here. That said, if the
capstone scenario supports real, executable self-check code (e.g., a
structural completeness gate over the student's own design document, or a
worked example applying several chapters' own already-built functions
together against one small fixed dataset to demonstrate composition), lean
into it — this course's own standing "run real code, don't just describe
it" discipline should bend as little as the capstone's actual shape
allows, not be abandoned by default.

**Same file-pattern conventions as Ch. 1-12** apply where they make sense
for a capstone shape: `lesson.html`, `quiz.html`,
`interview-questions.md`+`.html`, `exercises/`, `practice/` (fresh
scenarios applying the composed toolkit), and a `project/` that IS the L4
Architecture Challenge itself (this is the one case where the "applied
lab" and the "numbered ladder project" are the same deliverable, since
Module 6's own project tier lands here) — `README.md`+`RUBRIC.md` at
minimum, `starter.py`/`solution.py`/`index.html` if the design format
supports a checkable structural artifact, prose-based (e.g. a markdown
design-document template plus a detailed grading rubric) if it doesn't.
Judge the right shape from the scenario itself rather than forcing every
file type in regardless of fit.

**Fictional-org exclusion list was 147 orgs across Chapters 1-12** at the
start of this task (the 134 from Chapter 11's audit plus Chapter 12's 13
new names). Reuse none of these; grep every sibling `*-for-everyone` repo
AND this repo's own Chapters 1-12 before finalizing any new org name —
that check caught real collisions in every chapter so far. (Result: 13
new orgs used, zero collisions, final list now 160 across Chapters 1-13 —
see `quality-audits/chapter-13-audit.md`.)

**Live Ollama was a genuine, fresh judgment call for Chapter 13
specifically.** (Result: Ollama was healthy; one illustrative, not
load-bearing, live judge call was made — see `quality-audits/
chapter-13-audit.md`'s live-Ollama disclosure section for the full
detail.)

**Before registering Chapter 13, independently check all registration
surfaces.** (Result: done — see "Course Status: Complete" above.)

**What "course complete" should mean once Chapter 13 ships**: run a
genuine whole-repo "course complete" validation pass, not just validate
Chapter 13's own files in isolation — every registration-staleness
location checked for EVERY chapter 1-13 together; `scripts/local_check.sh`
passing clean across the entire repo; `index.html`'s hero stats reading
"13 of 13 chapters live" / "6 of 6 modules complete";
`docs/curriculum/index.html`'s Module 6 feature card reading "Complete,"
with every other module feature card independently re-confirmed; a final,
honest pass confirming all 6 modules and all 4 project tiers (L1-L4) are
genuinely complete; `AI_HANDOFF.md`'s own completion record updated; this
file's own "Next Recommended Task" section replaced with a "Course
Status: Complete" section. (Result: all of the above carried out in full
— see "Course Status: Complete" above.)

## Superseded: prior "Next Recommended Task" for Chapter 12 (preserved for history)

**Build Chapter 12 ("Building an Evaluation Platform"), opening Module 6
(Evaluation Infrastructure and Capstone).** Chapter 11 ("Evaluating Agents
and Tool-Use") is complete and live, closing Module 5 — all of Modules 1-5
are now complete (Chapters 1-11 live), leaving only Module 6 (Chapters 12-
13) before this course is fully built. Chapter 12's scope per
`docs/curriculum/CURRICULUM_MAP.md`: moving from one harness embedded in
one pipeline to reusable evaluation infrastructure that serves MULTIPLE
systems over time — eval-dataset versioning, dashboards, drift monitoring,
and the organizational/governance question of who owns an eval suite as
systems and models change under it. This is explicitly an
infrastructure/systems-design chapter, not a new metric-family chapter
like Chapters 9-11 — the shift in kind should be stated explicitly
in-lesson the same way each task-type chapter named its own boundary.
Module 6's own assessment is "infrastructure-design exercise (Ch. 12) +
capstone rubric (Ch. 13)" — no numbered L1-L4 ladder project lands in
Module 6 either (the L4 Architecture Challenge is the Ch. 13 capstone
itself, not a Ch. 12 deliverable), so Chapter 12 should follow Chapters
9-11's own precedent of shipping a single-chapter Module 6 applied lab
(a versioned eval-suite / drift-monitoring design-and-implementation
exercise) rather than a numbered ladder project.

Same build conventions as Ch. 1-11: `python-for-everyone` file pattern per
chapter (`lesson.html`, `quiz.html`, `interview-questions.md`+`.html`,
`exercises/`, `practice/`, and this chapter's own applied-lab `project/`
per the curriculum map's own Module 6 lab structure, each with
`README.md`+`starter.py`+`solution.py`+`index.html`, `RUBRIC.md` in
`project/`, `ai-paired.html` in exercises/practice), stdlib-only
self-implemented code (no `scikit-learn`, `numpy`, or other third-party
package — self-implement any versioning/drift-detection logic the same way
Chapters 9-11 self-implemented every metric), real live-fetched sources
cited in-lesson (strong candidates: an eval-infrastructure/MLOps-for-
evaluation blog post or paper from a company running evaluation at scale,
a dataset-versioning or data-drift-detection paper or tool doc such as
Evidently AI or a similar drift-monitoring reference, and/or a paper on
statistical drift-detection tests such as population stability index or
KL-divergence-based monitoring — verify all live via `WebFetch`/
`WebSearch`, do not cite from training-data memory), a fresh fictional
hook org, and **push the code-window density bar at least as high as
Chapter 11's own 14-block/28-`<pre><code>`-element count — Chapter 9 set
12/24, Chapter 10 raised it to 13/26, and Chapter 11 raised it again to
14/28; this should not regress back down.**

**Fictional-org exclusion list is now 134 orgs across Chapters 1-11** (the
121 from Chapter 10's audit plus Chapter 11's 13 new names: Stormridge,
Millstone, Wrenfall, Duskvale, Cragfield, Alderwick, Foxmere, Harrowdale,
Brackenford, Oldmarsh, Ravensworth, Hallowick, Wickfield — see
`quality-audits/chapter-11-audit.md`). Reuse none of these 134; grep every
sibling `*-for-everyone` repo AND this repo's own Chapters 1-11 before
finalizing any new org name — that check has caught real collisions in
every chapter so far (Chapter 11's own build caught nine candidate names
colliding before use: Thistlewood, Grovemont, Ashcombe, Fenwick,
Coldwater, Pinehaven, Larkspur, Nettlewood, Rushbrook).

Live Ollama is a genuine, fresh judgment call for Chapter 12 specifically.
An evaluation-infrastructure chapter (dataset versioning, dashboards, drift
monitoring) plausibly does NOT need a load-bearing live model call the way
Chapters 9-11's own task-type metrics did — Chapters 7-8's own precedent
(statistics content teaches equally well on disclosed, fixed-seed
simulated data) may generalize better here than Chapters 9-11's own
live-call precedent, since this chapter's subject is monitoring
INFRASTRUCTURE around eval runs rather than scoring a specific model
output. Still, check `curl .../api/tags` first, then make a fresh,
independent judgment call based on this chapter's own actual content shape
rather than assuming either precedent generalizes — and budget generously
(Chapter 11's own single live call took 432.7 seconds, the worst latency
recorded by any chapter to date; this sandbox's intermittent-hang pattern
shows no sign of resolving and should be assumed to persist, not improve,
in any future session).

Follow this course's established handoff pattern: one self-contained
background agent (Sonnet, not Opus, per the user's standing quota
guidance), given full context pulled from this section; main session
verifies the commit landed on disk before chaining onward; that finishing
unit writes the next "Next Recommended Task" here (Chapter 13, the
capstone, "Designing a Complete LLM Evaluation System").

## Superseded: prior "Next Recommended Task" for Chapter 11 (preserved for history)

**Build Chapter 11 ("Evaluating Agents and Tool-Use"), closing Module 5
(Evaluation by Task Type).** Chapter 10 ("Evaluating Generation, RAG, and
Multi-Turn Systems") is complete and live, covering faithfulness/
groundedness, relevance, and multi-turn coherence/goal-completion. Chapter
11 is Module 5's closing chapter, per `docs/curriculum/CURRICULUM_MAP.md`'s
own scope: evaluating agent/tool-use tasks — task completion rate,
trajectory/step-level evaluation (not just the final answer, but whether
each intermediate tool call and reasoning step was correct), and tool-call
correctness (right tool, right arguments, right order) — output quality
for an agentic system, explicitly NOT agent architecture or orchestration
design. The curriculum map's own Module 5 lab for this chapter: "build an
agent-trajectory eval." This closes Module 5 — after Chapter 11, update
`docs/curriculum/index.html`'s Module 5 feature card from "In Progress" to
"Complete" (Chapters 9-11 all live), matching how Chapter 8 closed Module 4
and Chapter 6 closed Module 3.

Same build conventions as Ch. 1-10: `python-for-everyone` file pattern per
chapter (`lesson.html`, `quiz.html`, `interview-questions.md`+`.html`,
`exercises/`, `practice/`, and this chapter's own applied-lab `project/`
per the curriculum map's own Module 5 lab structure, each with
`README.md`+`starter.py`+`solution.py`+`index.html`, `ai-paired.html` in
exercises/practice), stdlib-only self-implemented code (no `scikit-learn`,
`numpy`, or other third-party metrics/agent-framework package —
self-implement any trajectory-scoring/tool-call-matching logic the same
way Chapters 9-10 self-implemented every classification/extraction and
generation/RAG metric), real live-fetched sources cited in-lesson (strong
candidates: a tool-use/function-calling benchmark paper such as
ToolBench/API-Bank/Berkeley Function-Calling Leaderboard, an agent-
trajectory-evaluation paper, and/or a task-completion-rate benchmark for
agentic systems — verify all live via `WebFetch`/`WebSearch`, do not cite
from training-data memory), a fresh fictional hook org, and **push the
code-window density bar at least as high as Chapter 10's own 13-block/
26-`<pre><code>`-element count — Chapter 9 raised the bar to 12/24 and
Chapter 10 raised it again to 13/26; this should not regress back down.**

**Fictional-org exclusion list is now 121 orgs across Chapters 1-10** (the
108 from Chapter 9's audit plus Chapter 10's 13 new names: Mossvale,
Larkhaven, Duskharbor, Elderglen, Foxhollow, Cragmere, Wintermere,
Stonebridge, Hollybrook, Thornwick, Wrenmoor, Ashenfield, Redmere — see
`quality-audits/chapter-10-audit.md`). Reuse none of these 121; grep every
sibling `*-for-everyone` repo AND this repo's own Chapters 1-10 before
finalizing any new org name — that check has caught real collisions in
every chapter so far (Chapter 10's own build caught nine candidate names
colliding before use: Fernbridge, Briarhollow, Marrowgate, Cobblestone,
Nightshade, Ferngate, Oakmere, Bramblewick, Hazelcombe).

Live Ollama is a genuine, fresh judgment call for Chapter 11 specifically:
an agent-trajectory eval plausibly benefits from at least one real agentic
call (a tool-call/function-calling request) to check step-level
correctness against, but budget for this sandbox's documented
intermittent-hang pattern (Chapter 10's own two live calls both succeeded
within a single 280-second timeout each, 103.0s and 141.0s respectively —
no retry needed this time, but do not assume that generalizes) — check
`curl .../api/tags` first, then a generously-timed smoke test, and decide
based on that fresh result rather than assuming any prior chapter's
live-call outcome generalizes here. Note that `llama3.2:latest`'s own
tool-calling reliability at 3B scale is itself an open question worth
checking directly rather than assuming — if tool-call generation itself
proves unreliable, a deterministic, disclosed substitute (hand-constructed
trajectories, as Chapter 3 used for its own hook) remains a fully
legitimate fallback, per this course's standing honesty discipline.

Follow this course's established handoff pattern: one self-contained
background agent (Sonnet, not Opus, per the user's standing quota
guidance), given full context pulled from this section; main session
verifies the commit landed on disk before chaining onward; that finishing
unit writes the next "Next Recommended Task" here (Chapter 12, "Building
an Evaluation Platform," opening Module 6).
