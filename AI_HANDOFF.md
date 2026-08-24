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
Short version: this is the course's **first session**. It built
Discovery (`docs/discovery-notes.md`), the curriculum map
(`docs/curriculum/CURRICULUM_MAP.md` + `docs/curriculum/index.html`),
the full repository scaffold (13 chapter directories under `chapters/`,
`templates/`, `assessments/`, `.github/`, root docs), and **Chapter 1
("Why Evaluation Is Its Own Discipline") built and live, opening Module
1**. This session's own work was interrupted once by a connection error
immediately before this file and `PROJECT_STATE.md` were written — on
resumption, everything already on disk was verified present (via
`ls`/`find`, not re-read in full) before continuing, not redone.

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
  "kappa paradox" under high label imbalance). `lesson.html` contains 24
  code blocks, every one executed for real in the scratchpad before
  being copied in. 8 exercises, 8 practice scenarios, 8 interview
  questions, and a real, gradeable **L1 Guided project** (Talbrook
  Freight Underwriters/RiskNote) with a structural self-check and
  `RUBRIC.md`. Full file list in `PROJECT_STATE.md`'s "Completed"
  section.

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
- Don't assume Ollama's `/api/chat` endpoint will respond quickly.
  `/api/tags` responded normally this session (`llama3.2:latest`
  installed). A first `/api/chat` call did not return within a
  2-minute foreground timeout; re-run in the background with no fixed
  timeout, it completed in roughly 90 seconds. This is the same
  intermittent slow-first-call pattern every sibling TechNaom course has
  independently reported in this sandbox. Budget for a background run
  with a generous (2+ minute) timeout for any future live capture, and
  disclose honestly whatever actually happens — don't round to "it's
  fixed now" or "it's always slow."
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
  naming a new one.** See `quality-audits/chapter-01-audit.md` for the
  current, full list (13 orgs, checked against every sibling repo's own
  compiled exclusion list — 2 real collisions were found and fixed
  mid-session: Thornbury→Corvasse, Kestrel→Talbrook, Wrenfield→Ashmere,
  Brindlewood→Millhaven, Hollowmere→Frostgate). Any future chapter
  should extend this list, not restart it.
- **State explicitly, in each new chapter's own lesson text, what it is
  NOT re-teaching** from `ai-engineering-for-everyone`,
  `context-engineering-for-everyone`, or `ai-security-for-everyone`
  wherever its subject sits close to theirs — Chapter 1 modeled this
  directly in its "Why This Course Exists" section.

## Current task: Chapter 2

**Build Chapter 2 — "Metrics That Measure What You Think They Measure"
— closing Module 1.**

Full detail is in `PROJECT_STATE.md`'s "Next Recommended Task" section;
summarized here:

- Uses Chapter 1's validity mental model as a given lens, not fresh
  material — Chapter 1 already established *that* reliability ≠
  validity. Chapter 2's own job (per the curriculum map's Module 1
  outcome "select and validate a metric against human judgment") is the
  actual menu of metrics (exact match, F1/overlap, semantic-similarity/
  embedding scores, BERTScore-style learned metrics) and the concrete
  methodology for validating a candidate metric against human judgment
  before trusting it — not re-deriving Chapter 1's own diagnostic
  framework.
- Needs a fresh fictional org (check the 13-org exclusion list in
  `quality-audits/chapter-01-audit.md` first) whose hook is genuinely
  distinct from Chapter 1's: a team that picked a *plausible-looking*
  metric and still got burned because it was never correlated against
  real human judgments before being trusted — not a team with no
  validity thinking at all (that's Chapter 1's own story).
- Must run at least one live code example for real (budgeting for
  Ollama's documented intermittent-hang pattern with a generous
  background-run timeout), and disclose honestly in both `lesson.html`
  and the Chapter 2 quality audit whatever actually happens — including
  if no live capture is obtained.
- **Must explicitly resolve, not silently assume, the L1-project timing
  question**: the curriculum map says the L1 project ships "after Ch.
  2," but Chapter 1 already shipped a real L1 project (Talbrook Freight
  Underwriters/RiskNote). Decide and document in Chapter 2's own quality
  audit whether Chapter 1's project *is* the map's literal L1 tier
  (shipped one chapter early) with no second project this chapter, or
  whether Chapter 2 needs its own module-closing project — following the
  precedent `context-engineering-for-everyone` Chapter 4 set for an
  analogous L1/L2 tension (see that repo's `PROJECT_STATE.md`).
- Build the same file structure Chapter 1 used exactly: `lesson.html`,
  `quiz.html`, `interview-questions.md`+`.html`, `project/`
  (`README.md`, `RUBRIC.md`, `starter.py`, `solution.py`, `index.html`
  — if a second project ships), `practice/` (`README.md`, `starter.py`,
  `solution.py`, `index.html`, `ai-paired.html`), `exercises/`
  (`README.md`, `starter.py`, `solution.py`, `index.html`,
  `ai-paired.html`).
- Update registration in the same session: `assets/chapters-data.js`
  (Chapter 2's `path`), root `index.html` (hero-stats, Module 1 marked
  complete), `docs/curriculum/index.html` (Chapter 2's card "Live",
  Module 1's feature card "Complete").
- Run `scripts/local_check.sh` clean before committing.

## Next task after that

Chapter 3, "Designing Golden Sets and Eval Datasets," opening Module 2 —
not started, no detail worked out yet. Do not build ahead of Chapter 2;
resolve Chapter 2 fully (including its project-timing decision) first,
since Module 2's own chapters may depend on how that decision is
documented.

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
