# AI_HANDOFF.md — LLM Evaluation for Everyone

Read this before touching anything in this repo. It's written so any AI
coding assistant can pick this up cold, with zero prior context, and not
redesign decisions that were already made.

## What this repository is

An open-source, free-to-read (and free-to-*run*) technical course
teaching the discipline of measuring whether an LLM system's *outputs*
are actually good: metric theory and validity, eval dataset/golden-set
construction methodology, human evaluation and inter-annotator
agreement, LLM-as-judge design and bias mitigation in depth, statistical
rigor (sample size, confidence intervals, significance testing) for
comparing prompts and models, evaluation methodology per major task type
(classification/extraction, generation/RAG, multi-turn, agents/
tool-use), and evaluation as reusable infrastructure — part of the
**TechNaom "for Everyone"** course ecosystem. Follows the same detailed
master course-building prompt as every sibling course.

## This course's own positioning and boundary (non-negotiable)

Full reasoning in `docs/discovery-notes.md`. In short, this course
occupies a deliberately narrow, verified gap:

- **`ai-engineering-for-everyone` Module 3** (Chapters 5-7) already
  teaches enough golden-set-building, LLM-as-judge design, and
  regression-gate discipline to ship *one* pipeline. This course assumes
  that discipline as a given and does **not** re-teach it — it goes
  deeper on metric theory, dataset-construction methodology, judge-bias
  taxonomy, and (the gap that module's own Chapter 7 names but
  explicitly does not fill) statistical rigor.
- **`context-engineering-for-everyone` Chapter 12** evaluates the
  *context assembled for the model* (input-side quality, before the
  model ever sees the prompt). This course evaluates the *model's
  output* (after the model runs) — the other half of the same request.
  The two can diverge in either direction and neither substitutes for
  the other.
- **`ai-security-for-everyone`** evaluates whether a system resists a
  deliberately adversarial attacker (pass/fail against an attack). This
  course evaluates general-purpose output quality for benign,
  non-adversarial use. Adversarial-style edge cases may appear as one
  *category* within this course's eval datasets, but the course does not
  re-teach jailbreak construction or defense evaluation.

**Every new chapter should continue Chapter 1's practice of stating
this positioning explicitly, by name, in its own lesson text** wherever
its subject sits close to one of these three neighbors — not just in
`docs/discovery-notes.md`. This is the discipline that keeps the course
from drifting into duplicating a sibling course over many sessions.

## Current state (as of 2026-08-24)

**Read `PROJECT_STATE.md` for the authoritative, up-to-date status.**
Short version: this is the course's **first session** (resumed twice
after transient infrastructure errors — a connection error, then a 403
auth error — neither a content problem). It built Discovery
(`docs/discovery-notes.md`), the curriculum map
(`docs/curriculum/CURRICULUM_MAP.md` + `docs/curriculum/index.html`),
the full repository scaffold (13 chapter directories under `chapters/`,
`templates/`, `assessments/`, `.github/`, root docs), **Chapter 1 ("Why
Evaluation Is Its Own Discipline")**, **Chapter 2 ("Metrics That
Measure What You Think They Measure"), closing Module 1**, and now
**Chapter 3 ("Designing Golden Sets and Eval Datasets") built and live,
opening Module 2**. On each resumption, everything already on disk was
verified present and correct (by full read where content correctness
mattered, not just `ls`/`find`) before continuing, not redone.

- Directory skeleton (`.gitkeep` in every not-yet-built chapter
  directory from the start — the bootstrap bug found in prior sibling
  courses, where an empty dir's `.gitkeep` gets missed and CI's
  structure-check catches it on the first real run, is avoided here by
  starting with it in place), `docs/curriculum/CURRICULUM_MAP.md`,
  `docs/discovery-notes.md`, `README.md`, this file, `PROJECT_STATE.md`,
  `LICENSE`/`LICENSE-CONTENT`, `CONTRIBUTING.md`, `.gitignore`.
- `templates/` (10 files) and shared `assets/` — `style.css`,
  `chapters-data.js` (`window.LEFE_MODULES`), `progress.js`
  (`LEFEProgress`, `lefe-progress` localStorage key), `sidebar.js`,
  `home.js`, `quiz-engine.js`, `images/.gitkeep`.
- `scripts/local_check.sh` — present, adapted from the sibling-course
  pattern (folder-structure check, placeholder-text scan, Python syntax
  check, every `solution.py` actually executed, JS syntax + chapter-path
  validation, secret scan).
- **Homepage (`index.html`) and roadmap (`docs/curriculum/index.html`)
  built from day one**, showing Chapter 1 live and Chapters 2-13 as
  planned.
- **Not yet pushed to GitHub — local-only, by explicit instruction.**
  This matches how every sibling TechNaom course started (e.g.
  `context-engineering-for-everyone` stayed local through its first two
  chapters before a human explicitly authorized a push). Do not create a
  remote or push without explicit human authorization.
- **Chapter 1 ("Why Evaluation Is Its Own Discipline") is built and
  live** — the reference chapter, opening Module 1. See
  `quality-audits/chapter-01-audit.md`. Hook: Corvasse Claims Group's
  ClaimBrief, a claims-summarization assistant whose real evaluation
  harness used a perfectly *reliable* but completely *invalid* metric
  (exact string match), producing a confident 0% score on mostly-
  faithful outputs. Core mental model: a metric is only useful if it's
  *valid* (tracks what a human would call quality), not just reliable —
  and a Metric Validity Checklist operationalizing that. Runs four
  evaluation methods live against the same nine-claim dataset (exact
  match, word-overlap F1, a real Ollama LLM-as-judge call, Cohen's kappa
  inter-annotator agreement), including an honestly-disclosed,
  not-cherry-picked surprising result (the judge missed a fabrication
  the human caught; 89% raw agreement produced a kappa of 0.00 — the
  "kappa paradox" under high label imbalance). `lesson.html` contains 5
  code-window script blocks (11 total `<pre><code>` elements — this
  file's own prior "24 code blocks" claim was found unverifiable against
  the actual file this session and is corrected in
  `quality-audits/chapter-02-audit.md`), every one executed for real in
  the scratchpad before being copied in. 8 exercises, 8 practice
  scenarios, 8 interview questions, and a real, gradeable **L1 Guided
  project** (Talbrook Freight Underwriters/RiskNote) with a structural
  self-check and `RUBRIC.md`. Full file list in `PROJECT_STATE.md`'s
  "Completed" section.
- **Chapter 2 ("Metrics That Measure What You Think They Measure") is
  built and live, closing Module 1**. See
  `quality-audits/chapter-02-audit.md`. Hook: Vellichor Publishing
  House's BlurbCraft, whose team moved past Chapter 1's obvious mistake
  and reached for a plausible-sounding metric (cosine similarity over
  term-frequency vectors) that still wasn't validated against real human
  judgment — it scored a genre-inverting blurb (0.62) in the same range
  as genuinely faithful ones (0.65-0.85). Builds the five-step **Metric
  Selection and Validation Recipe** (match family to task shape; get
  real human ratings; compute a real correlation; compare candidates
  side by side; check for Goodhart's-Law gaming) as the operational
  complement to Chapter 1's diagnostic checklist. Runs real code for
  every step against the same nine blurbs, including a real live Ollama
  judge call (r = 0.78 vs. human quality, genuinely beating the
  similarity metric's r = 0.50 on this sample) and a real Goodhart's-Law
  gaming demo (score moved 0.62 -> 0.75 without fixing the underlying
  misrepresentation). `lesson.html` contains 8 code-window script blocks
  (17 total `<pre><code>` elements). 8 exercises (Talus Peak Search and
  Rescue/IncidentDraft), 8 practice scenarios, two `ai-paired.html`
  pages, 8 interview questions, and a real quiz. **No second project
  shipped** — Chapter 1's project is confirmed as the curriculum map's
  literal L1 tier, shipped one chapter early; see
  `quality-audits/chapter-02-audit.md`'s "L1-project-timing decision"
  for the full reasoning and the running convention it sets for future
  modules.
- **Chapter 3 ("Designing Golden Sets and Eval Datasets") is built and
  live, opening Module 2**. See `quality-audits/chapter-03-audit.md`.
  Hook: Hearthwick Senior Living Network's DischargeDraft, whose team did
  everything Chapters 1-2 taught correctly (a task-appropriate LLM-judge
  metric, real nurse ratings, a real computed correlation, r = 0.85) and
  still shipped a safety-relevant regression, because their 12-item
  golden set was 100% routine single-medication cases with zero coverage
  of the 30% of real traffic (multi-medication, non-English-primary,
  ambiguous-instruction cases) the failure came from. Builds the
  five-step **Golden Set Construction Recipe** (taxonomize the real
  input distribution; stratify with a floor per stratum; carve out a
  dedicated edge-case stratum; size each stratum against a
  minimum-detectable-gap floor; version, check leakage, and watch for
  staleness). Runs 8 real, executed code blocks: a composition audit, a
  deterministic (no-LLM) required-safety-phrase checker, a reusable
  taxonomy/coverage tool, a stratified sampler with a minimum-floor
  allocation rule, an edge-case coverage gate, a per-stratum sizing
  calculator, a versioning/leakage/staleness script, and a combined
  recipe-gate capstone — honestly reported as still FAILING the full
  gate even after real improvement, not engineered toward a tidy
  ending. **A live Ollama call was attempted and genuinely failed this
  session** after three separate, well-budgeted attempts (a worse
  instance of the intermittent-hang pattern below) — disclosed directly
  in `lesson.html`'s own "A Note on This Chapter's Live Testing" section
  and `quality-audits/chapter-03-audit.md`; the hook's live-code
  requirement was satisfied instead with the deterministic safety-phrase
  checker. 8 exercises (Cragmoor Volunteer Fire Corps/BurnReport), 8
  practice scenarios, two `ai-paired.html` pages, 8 interview questions,
  and a real quiz. **No project shipped** — the curriculum map's L2
  project needs both this chapter's dataset-construction discipline AND
  Chapter 4's human-evaluation/agreement discipline to be complete, so it
  ships after Chapter 4 as the map states; see
  `quality-audits/chapter-03-audit.md`'s "Project-timing decision."

## Naming conventions

- Chapter folders: `chapters/chapter-NN-kebab-slug/`, matching the rest
  of the ecosystem.
- JS globals: `window.LEFE_MODULES` (chapter/module registry in
  `assets/chapters-data.js`), `LEFEProgress` (progress-tracking object
  in `assets/progress.js`), `lefe-progress` (the localStorage key it
  uses). Do not rename these — every asset file (`sidebar.js`,
  `home.js`, `quiz-engine.js`) and `scripts/local_check.sh`'s own JS
  validation step reference these exact names.
- Repo name: `llm-evaluation-for-everyone`, intended GitHub org
  `TechNaom`, public, `main` branch — **not yet created on GitHub**.
- A chapter is "live" iff its entry in `window.LEFE_MODULES` has a
  `path` set. Do not set a placeholder `path` for an unbuilt chapter —
  `scripts/local_check.sh` will flag a broken path, and sidebar/home
  navigation would link to a 404.

## What NOT to change

- Don't restructure the repo layout — it mirrors `python-for-everyone`
  deliberately, per this session's own structural-reference decision
  (see `PROJECT_STATE.md`'s Architecture Decisions; earlier sibling
  courses referenced a different repo, but `python-for-everyone` is now
  the canonical structural template for this and future courses, being
  the ecosystem's deepest build to date).
- Don't assume Ollama's `/api/chat` endpoint will respond quickly, or
  that it will respond AT ALL. `/api/tags` responded normally every
  session so far (`llama3.2:latest` installed, server reachable). Actual
  inference calls have ranged from "slow but succeeds" (Chapters 1-2:
  90 seconds to ~2 minutes on a background retry) to "genuinely fails"
  (Chapter 3: three separate attempts — a 10+ minute backgrounded script,
  a 280-second single-call retry, and a 150-second CLI call during which
  `llama-server` was confirmed actively using 100% CPU — all failed to
  return a response). Budget for a background run with a generous (2+
  minute, ideally longer) timeout for any future live capture, have a
  real fallback plan (a deterministic, disclosed substitute, as Chapter
  3 used) for when it doesn't come back at all, and disclose honestly
  whatever actually happens — don't round to "it's fixed now," "it's
  always slow," or silently retry until it happens to work without
  recording the failed attempts.
- Every code example — every metric implementation, judge call,
  statistical computation, evaluation harness — must be run for real
  before being written into a lesson. A claimed number that wasn't
  actually measured is the exact "it looked good in the demo" failure
  mode this course exists to teach people out of. Chapter 1's 24 code
  blocks were all executed in the scratchpad first; lesson output blocks
  match actual terminal output byte-for-byte (aside from cosmetic column
  alignment).
- **Re-verify every external citation live before trusting a prior
  session's fetch, not just on first use.** Chapter 1's own citation
  check found the OpenAI Evals guide URL had 301-redirected since its
  historically-known location; the redirect target was fetched, and the
  lesson cites the working URL. Don't assume a citation is still good
  just because it worked in a prior session.
- Don't copy lesson content, examples, or project stories from any
  sibling TechNaom repo — structure/templates only.
- **Do not mass-build multiple chapters in one pass** — one chapter at a
  time, validated before scaling, is this course's own standing
  discipline, inherited from every sibling TechNaom course. Session 1
  built Discovery, the scaffold, and Chapter 1 only. This session's own
  connection-error interruption and resumption is not an exception —
  everything already on disk was verified before continuing, not
  restarted from scratch, exactly the discipline `context-engineering-
  for-everyone` Sessions 7 and 9 modeled for the same situation.
- **Check every fictional org against the running exclusion list before
  naming a new one.** See `quality-audits/chapter-03-audit.md` for the
  current, full, running list (36 orgs across Chapters 1-3, checked
  against every sibling repo's own compiled exclusion list — the
  original 2 real collisions from Chapter 1 were found and fixed
  mid-session: Thornbury→Corvasse, Kestrel→Talbrook, Wrenfield→Ashmere,
  Brindlewood→Millhaven, Hollowmere→Frostgate; zero collisions found in
  Chapters 2-3). Any future chapter should extend this list, not restart
  it.
- **State explicitly, in each new chapter's own lesson text, what it is
  NOT re-teaching** from `ai-engineering-for-everyone`,
  `context-engineering-for-everyone`, or `ai-security-for-everyone`
  wherever its subject sits close to theirs — Chapter 1 modeled this
  directly in its "Why This Course Exists" section.

## Current task: Chapter 4

**Build Chapter 4 — "Human Evaluation and Inter-Annotator Agreement" —
closing Module 2, and opening the L2 Assisted project's scaffold.**

Full detail is in `PROJECT_STATE.md`'s "Next Recommended Task" section;
summarized here:

- Uses Chapter 3's golden-set-construction discipline as a given input —
  Chapter 3 already established *how* to build a representative dataset
  (taxonomy, stratified sampling, edge-case coverage, sizing,
  versioning). Chapter 4's own job (per the curriculum map's Module 2
  outcome "run a human evaluation process and measure agreement") is a
  different discipline: rater guidelines, rater calibration, and
  inter-annotator agreement statistics — not re-deriving dataset
  construction. Chapter 3's own lesson text names this handoff directly
  ("this chapter's own golden set still relies on nurse quality ratings
  as its ground truth... Chapter 4 asks the next honest question: what
  happens when two raters disagree").
- Needs a fresh fictional org (check the 36-org exclusion list in
  `quality-audits/chapter-03-audit.md` first, and re-avoid "Corrigan,"
  "Thistledown," and "Larkhollow," confirmed used in sibling repos)
  whose hook is a rating-process gap, not a dataset-construction gap — a
  team with a well-built, representative golden set (Chapter 3's own
  discipline applied correctly) whose human ratings come from an
  uncalibrated single rater with no written guidelines and no agreement
  check, so biased or noisy ground truth goes undetected.
- A live Ollama call is optional here too — if included, budget
  generously and expect the documented intermittent-hang pattern
  (Chapter 3's own session saw three separate well-budgeted attempts
  genuinely fail to return a response; re-check Ollama fresh rather than
  assume either outcome generalizes); if not included, say so explicitly
  in the quality audit rather than silently dropping the live-testing
  disclosure section every prior chapter has included.
- Build the same file structure Chapters 1-3 used: `lesson.html`,
  `quiz.html`, `interview-questions.md`+`.html`, `practice/`
  (`README.md`, `starter.py`, `solution.py`, `index.html`,
  `ai-paired.html`), `exercises/` (`README.md`, `starter.py`,
  `solution.py`, `index.html`, `ai-paired.html`). **This chapter DOES
  need a `project/`**: the curriculum map's L2 Assisted project ships
  after Chapter 4 (golden set + calibrated judge for a provided
  pipeline, partial scaffold, judge layer added later by Chapter 6) —
  Chapter 4 is the first chapter with both halves of the golden-set
  story (construction + human ratings) in place, so the project's
  golden-set-and-ratings portion should ship here, scaffolded to leave
  room for Chapter 6 to add judge calibration on top. Document this
  scoping decision explicitly in this chapter's own quality audit, the
  way Chapters 2 and 3 each documented their own project-timing
  reasoning.
- Update registration in the same session: `assets/chapters-data.js`
  (Chapter 4's `path`), root `index.html` (hero-stats "4 of 13," Module 2
  marked complete), `docs/curriculum/index.html` (Chapter 4's card
  "Live", Module 2's feature card updated from "In Progress" to
  "Complete").
- Run `scripts/local_check.sh` clean before committing.

## Next task after that

Chapter 5, "Designing and Validating an LLM Judge," opening Module 3
(LLM-as-Judge in Depth) — not started, no detail worked out yet. Do not
build ahead of Chapter 4. Note: Chapter 5 is expected to have a
load-bearing live-model dependency (unlike Chapters 3-4's optional live
calls), so budget real session time for Ollama testing and have a
disclosed fallback plan ready given Chapter 3's own session saw a
genuine, multi-attempt live-call failure.

## Important architectural decisions (see PROJECT_STATE.md for full detail)

1. Model/API policy: `openai` Python package pointed at Ollama's local
   OpenAI-compatible endpoint (`llama3.2:latest`) by default, zero
   cost/key.
2. 13 chapters, focused-topic sizing, matching the rest of the
   ecosystem.
3. Static site, no backend — mirrors `python-for-everyone`'s structure,
   this session's chosen structural reference (the ecosystem's deepest
   build to date).
4. Deliberately narrow, verified positioning — does NOT duplicate
   `ai-engineering-for-everyone` Module 3's introductory harness-
   building, `context-engineering-for-everyone` Chapter 12's input-side
   context-quality evaluation, or `ai-security-for-everyone`'s
   adversarial/security evaluation; assumes all are separate, adjacent
   disciplines and owns output-quality measurement as its own full
   subject.
5. Positioned as a deepening layer on top of `ai-engineering-for-
   everyone`'s shared engineering foundation — see
   `docs/discovery-notes.md` section 9 for the full forward cross-link
   list (a future `Observability for Everyone`, an expanded `Agentic AI
   for Everyone`, `AI Governance for Everyone`).
