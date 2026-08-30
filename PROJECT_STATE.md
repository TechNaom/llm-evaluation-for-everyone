# PROJECT_STATE.md — LLM Evaluation for Everyone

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

## Next Recommended Task

**Build Chapter 8 — "Significance Testing for Model and Prompt
Comparison" — closing Module 4 (Statistical Rigor for Evaluation).**

- **Module 4's second half: "is this measured difference real?"**
  Chapter 7 built the toolkit for describing the uncertainty in ONE
  measured eval score (variance, standard error, confidence intervals for
  a mean and a proportion, sample-size/minimum-detectable-effect sizing,
  bootstrap CIs). Chapter 8 answers the next question: given two scores —
  Prompt A vs. Prompt B, Model X vs. Model Y — is the difference between
  them statistically significant, or could it plausibly be sampling
  noise? This is the question Chapter 7's own practice-bank `ai-paired.html`
  (Sedgeport Harbor Authority) deliberately left open, naming "overlapping
  CIs don't prove there's no real difference" as a fallacy and pointing
  forward to this exact chapter for the real answer.
- **Concrete scope for Ch. 8**: paired vs. unpaired comparison (paired —
  same golden-set items scored under both candidates — is almost always
  the right design for a prompt/model comparison and has more statistical
  power; explain why); a paired t-test (or a bootstrap-based paired
  comparison) for comparing two mean scores on the SAME items; a test for
  comparing two proportions/pass rates (e.g. McNemar's test for paired
  binary outcomes, since the same golden-set items are scored under both
  candidates — NOT an independent-samples test, which would be the wrong
  tool here and worth naming explicitly as a common mistake); p-values and
  what they do and do not mean (a well-known source of overclaiming —
  handle this section with the same precision Chapter 7 gave confidence
  intervals); statistical vs. practical significance (a tiny, real,
  p<0.05 difference that doesn't matter for the product decision); and
  the multiple-comparisons/p-hacking trap — testing many prompt variants
  against a fixed eval set and cherry-picking the one that "wins" inflates
  the false-positive rate, and the chapter should name at least one
  concrete guard (e.g. a held-out confirmation set, or a Bonferroni-style
  correction) against it. Bootstrap hypothesis testing (resampling the
  PAIRED DIFFERENCES, not each candidate separately) is a natural, honest
  bridge from Chapter 7's own bootstrap section and worth using as the
  chapter's "practical tool when a formula-based test's assumptions don't
  clearly hold," mirroring Chapter 7's own bootstrap-CI framing exactly.
  Teach with real executed code (Python stdlib only — `math`/`random`,
  no `scipy.stats` — matching this course's established zero-dependency
  convention from Chapters 2-7; self-implement the paired t-test and
  McNemar's test the same way Chapter 7 self-implemented Wilson and the
  bootstrap), matching the 8+ code-window density bar of Ch. 1-7.
- **Hook**: a fresh fictional org (checked against the exclusion list
  below) whose team runs Prompt A against Prompt B on the same golden
  set, sees a small point-estimate difference, and either (a) ships B
  because its mean score is numerically higher with no significance
  check, or (b) tests many prompt variants and picks whichever one
  "won" against the fixed eval set without correcting for the number of
  comparisons made — either failure mode sets up the chapter well. Do
  NOT reuse Emberdale Logistics Group, Briarcombe Telecom, Cranmere
  Credit Union, or any of Chapter 7's 8 practice-bank orgs (Wrenholt,
  Rookwood, Bellcastle, Graymoor, Pennlevue, Fennwick, Larkmoor,
  Marrowdale) or Sedgeport Harbor Authority.
- **Live Ollama**: not strictly load-bearing here either, for the same
  reason Chapter 7 gave — this is statistics on eval outputs, teachable
  correctly on disclosed, fixed-seed simulated paired score data. If a
  real capture is attempted, check Ollama fresh first
  (`curl .../api/tags` then a `curl -m 170` smoke test), run any
  load-bearing capture in the BACKGROUND while continuing other work, and
  disclose honestly either way — do not treat Chapter 7's choice not to
  use Ollama as a binding precedent; make a fresh judgment call.
- **Project ladder**: per `docs/curriculum/CURRICULUM_MAP.md`, the L3
  Independent project ("a statistically rigorous comparison of two
  prompt/model candidates across multiple task types") ships AFTER
  Chapter 8 — this is the chapter that finally unlocks it, since it
  needs the significance-testing half alongside Chapter 7's sample-size
  and confidence-interval half. Confirm whether the L3 project should
  ship WITH Chapter 8 itself or in a later session, and state the
  decision explicitly in the Ch. 8 audit either way, as every chapter's
  audit has done for its own project-timing question.
- **Structure to build, matching Ch. 1-7**:
  `chapters/chapter-08-significance-testing-for-model-and-prompt-comparison/`
  needs `lesson.html`, `quiz.html`, `interview-questions.md`+`.html`,
  `practice/` and `exercises/` (each: `README.md`, `starter.py`,
  `solution.py`, `index.html`, `ai-paired.html`), and — if the project
  timing decision above says so — a `project/` directory for the L3
  Independent project.
- **Registration to update same session**: `assets/chapters-data.js`
  (Ch. 8 path), root `index.html` (hero-stats "8 of 13 chapters live"),
  `docs/curriculum/index.html` (Ch. 8 card "Live"; Module 4 feature card
  from "In Progress" to "Complete," since Ch. 8 is Module 4's last
  chapter).
- **Validation**: `scripts/local_check.sh` clean before committing;
  re-run every `solution.py`/`starter.py` manually as well, since this
  course's own glob-coverage gap (noted in Chapter 6's handoff, for the
  nested `chapter-04-.../project/chapter6-extension/` path) is a reminder
  to verify nested project directories manually if Ch. 8 ships one.
- **Fictional-org check**: extend the running exclusion list in
  `quality-audits/chapter-07-audit.md` (84 orgs across Chapters 1-7; do
  not restart it), and grep every sibling `*-for-everyone` repo before
  finalizing any new org name — this check has found a real collision in
  every chapter so far (6 in Chapter 7 alone: Millhaven, Thistledown,
  Aldermarsh, Corrigan, Halloway, and an intermediate Fenbrook attempt).
- **Local-only**: still no remote/push until a human explicitly
  authorizes it.
