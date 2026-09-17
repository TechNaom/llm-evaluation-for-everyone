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

## Current state (as of 2026-09-17)

**Read `PROJECT_STATE.md` for the authoritative, up-to-date status.**
Short version: **the course is complete.** All 13 chapters are built and
live, all 6 modules (Module 1-6) are complete, and Chapter 13, "Capstone:
Designing a Complete LLM Evaluation System," has closed Module 6 and the
course itself as its own L4 Architecture Challenge project — see "Current
task: none — the course is complete" below for the full summary, and
`PROJECT_STATE.md`'s "Course Status: Complete" section and
`quality-audits/chapter-13-audit.md` for full detail. The narrative below
describes the course's
**first session** (interrupted FOUR times — a connection error, a 403
auth error, and two separate account session/usage-limit cutoffs — none
a content problem), which built Discovery
(`docs/discovery-notes.md`), the curriculum map
(`docs/curriculum/CURRICULUM_MAP.md` + `docs/curriculum/index.html`),
the full repository scaffold (13 chapter directories under `chapters/`,
`templates/`, `assessments/`, `.github/`, root docs), **Chapter 1 ("Why
Evaluation Is Its Own Discipline")**, **Chapter 2 ("Metrics That
Measure What You Think They Measure"), closing Module 1**, **Chapter 3
("Designing Golden Sets and Eval Datasets"), opening Module 2**,
**Chapter 4 ("Human Evaluation and Inter-Annotator Agreement"), closing
Module 2** and shipping the L2 Assisted project's golden-set-and-ratings
half, and now **Chapter 5 ("Designing and Validating an LLM Judge") built
and live, opening Module 3** — this course's first chapter with a
genuinely load-bearing live-Ollama dependency. On each resumption,
everything already on disk was verified present and correct (by full
read where content correctness mattered, not just `ls`/`find`) before
continuing, not redone.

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
- **Chapter 4 ("Human Evaluation and Inter-Annotator Agreement") is
  built and live, closing Module 2**. See
  `quality-audits/chapter-04-audit.md`. Hook: Sedgemoor Legal Aid
  Collective's PlainNotice, whose team applied Chapter 3's recipe
  correctly (real taxonomy, stratified 24-item golden set, dedicated
  edge-case stratum) but whose ground truth came from a single paralegal
  rating each item 1-5, with no written rubric, no second rater, no
  calibration, and no agreement check ever run. Builds the five-step
  **Human Evaluation Recipe** (concrete example-anchored rubric;
  calibrate raters before independent rating; measure agreement with a
  chance-corrected statistic, not raw percent; route real disagreements
  to a defined adjudication process; re-check agreement on a fixed
  cadence). Runs 8 real, executed code blocks: a rater-process audit, a
  rubric-specificity scorer, a real calibration session (50% -> 88%
  agreement), a general multiclass Cohen's kappa extending Chapter 1's
  binary version (33% raw / kappa 0.150 on real two-rater data), a
  linear-weighted kappa variant (0.405), an adjudication process (6/24
  items revised, all the same direction — a real systematic bias
  caught), a bias-correlation diagnostic, and a combined recipe-gate
  capstone honestly reported as still FAILING even after real
  improvement. **A live Ollama call was checked fresh this session and
  succeeded** (13.4s, a real "OK" response) — directly contradicting the
  two-failed-attempt result the interrupted prior portion of this same
  session had already written into `lesson.html`; that section was
  corrected to report the fresh finding honestly. 8 exercises
  (Cresthaven Transit Authority/RiderReply, 25/25 after a genuine
  scoring-harness bug was found and fixed this session), 8 practice
  scenarios, two `ai-paired.html` pages, 8 interview questions, a real
  quiz, and **the L2 Assisted project's golden-set-and-ratings half**
  (Yewbridge Regional Health Network/CarePlanDraft, a partial scaffold
  combining Chapter 3's composition-audit discipline with this chapter's
  kappa/adjudication discipline, 10/10 on `solution.py`) — see
  `quality-audits/chapter-04-audit.md`'s "Project-timing decision"; the
  judge-calibration half is Chapter 6's job, on top of this exact
  scaffold. A real sibling-repo org-name collision ("Farrow Creek
  Transit Authority," on disk from before the interruption) was found
  and fixed via a repo-wide rename to "Cresthaven Transit Authority" —
  see the audit for full detail on both this and the scoring-harness bug
  fix.
- **Chapter 5 ("Designing and Validating an LLM Judge") is built and
  live, opening Module 3**. See `quality-audits/chapter-05-audit.md`.
  Hook: Pikeshire Regional Utilities Board's BillReply, whose team built
  BOTH a real golden set (Chapter 3's discipline) AND real calibrated
  human ratings (Chapter 4's discipline) correctly, then wired an LLM
  judge in front of the review queue using a one-sentence vague prompt
  and never once checked its scores against the human gold labels
  sitting right next to it. Builds the five-step **Judge Validation
  Recipe** (rubric-grounded judge prompt with concrete scoring anchors;
  justified judge-model choice; validate against real human gold labels
  with a computed agreement statistic; check self-consistency across
  repeated calls; flag known bias patterns early as a preview, not the
  full Chapter 6 treatment). Runs 8 real, executed code blocks and 33
  real live Ollama calls: a deployed-judge audit (5/10 exact agreement,
  all 4 process steps missing), a rubric specificity check (0/2 vs. 2/2
  criteria named), a judge-model smoke test, a 10-item live rubric-
  grounded judge run, a judge-vs-human validation computing Pearson r and
  both kappa variants for the deployed AND rebuilt judges side by side
  (r: 0.156 -> 0.593, a real correlation gain; exact agreement: 5/10 ->
  4/10, which did NOT improve by the same margin — reported honestly as
  two only-partially-overlapping signals), a 12-call self-consistency
  check (2/4 items flagged inconsistent, one item's 3-run drift landing
  closest to correct only on its last run), an early verbosity-bias
  preview, and a combined recipe gate honestly reported as still FAILING
  even after real improvement (J5 flagged but not mitigated — Chapter
  6's job). **This is the course's first chapter with a genuinely
  load-bearing live-Ollama dependency.** A fresh Ollama check succeeded
  this session, though slower than any prior chapter (156.1s for a
  smoke-test call) — disclosed honestly, not smoothed over. This
  session's own resumption independently re-verified `lesson.html`'s
  central Step J3 statistics by reconstructing the score dictionaries
  from the lesson's own printed output and re-running the exact formulas
  standalone; all 6 numbers matched exactly. 8 exercises (Halden
  University Financial Aid Office/AppealDraft, 25/25 after two genuine
  unfilled TODOs left over from the interruption were completed this
  session), 8 practice scenarios, two `ai-paired.html` pages (Thorncliff
  Regional Housing Trust/NoticeReview for exercises, Foxglen Community
  Mental Health Center/IntakeNoteReview for practice), 8 interview
  questions, and a real quiz. **No project shipped** — the L2 project's
  golden-set-and-ratings half already shipped with Chapter 4; the
  judge-calibration half is Chapter 6's job, applied back onto that
  exact scaffold, per the curriculum map's own project ladder. Four real
  sibling-repo org-name collisions (Ridgemont, Harrowgate, Fernwood,
  Pinecrest) were found and struck before use — see the audit for full
  detail.

- **Chapter 6 ("Judge Bias and Failure Modes") is built and live, closing
  Module 3**. See `quality-audits/chapter-06-audit.md`. Continues
  Pikeshire Regional Utilities Board/BillReply from Chapter 5. Runs the
  full four-bias taxonomy (position, verbosity, self-preference,
  leniency drift) as live Ollama probes: position bias fired dramatically
  (100% flip rate across 5 paraphrase pairs), while verbosity and
  self-preference came back null (+0.00 mean deltas) and leniency drift
  was real but in the stricter, not more lenient, direction — all
  reported honestly, including the null and reversed findings, rather
  than manufactured to fit the chapter's own thesis. Also shipped the
  L2 Assisted project's judge-calibration half as a sibling-directory
  extension of Chapter 4's project scaffold (the first project-extension
  in this course's history).
- **Chapter 7 ("Sample Size, Variance, and Confidence Intervals") is
  built and live, opening Module 4**. See
  `quality-audits/chapter-07-audit.md`. Hook: Emberdale Logistics
  Group's DelayReplyDraft, whose team shipped a prompt change on an 88%
  pass rate from a 25-item pilot with no variance, confidence-interval,
  or sample-size check — the pilot's own Wilson 95% CI already reached
  down to 70%, and a simulated 400-item recheck found the true rate at
  75.25%, below the 80% launch bar. Builds standard error, a t-based CI
  for a mean, Wald-vs-Wilson CIs for a proportion, the sample-size/
  minimum-detectable-effect formula (verified this chapter to be
  algebraically identical to both Chapter 3's own heuristic and a
  live-fetched NIST source), and a percentile bootstrap CI. **No live
  Ollama call this chapter — a deliberate, disclosed choice** (statistics
  on eval scores teaches equally well on disclosed, fixed-seed simulated
  data; a live capture was judged not worth the session risk). **No
  project shipped** — the L3 Independent project needs Chapter 8's
  significance-testing half too, so it ships after Chapter 8.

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
  that it will respond AT ALL — and don't assume any prior session's (or
  even any prior PART of the same session's) result generalizes.
  `/api/tags` responded normally every session so far (`llama3.2:latest`
  installed, server reachable). Actual inference calls have ranged from
  "slow but succeeds" (Chapters 1-2: 90 seconds to ~2 minutes on a
  background retry) to "genuinely fails" (Chapter 3: three separate
  attempts — a 10+ minute backgrounded script, a 280-second single-call
  retry, and a 150-second CLI call during which `llama-server` was
  confirmed actively using 100% CPU — all failed to return a response)
  to "fails, then succeeds, in the SAME session" (Chapter 4: the
  interrupted prior portion of the session recorded two failed attempts;
  the resumed portion's fresh check succeeded in 13.4 seconds). Budget
  for a background run with a generous (2+ minute, ideally longer)
  timeout for any future live capture, have a real fallback plan (a
  deterministic, disclosed substitute, as Chapter 3 used) for when it
  doesn't come back at all, re-check fresh on every resumption rather
  than trusting draft text written before a gap, and disclose honestly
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
  naming a new one.** See `quality-audits/chapter-05-audit.md` for the
  current, full, running list (61 orgs across Chapters 1-5, checked
  against every sibling repo's own compiled exclusion list — the
  original 2 real collisions from Chapter 1 were found and fixed
  mid-session: Thornbury→Corvasse, Kestrel→Talbrook, Wrenfield→Ashmere,
  Brindlewood→Millhaven, Hollowmere→Frostgate; zero collisions found in
  Chapters 2-3; one real collision found and fixed in Chapter 4 —
  Farrow Creek Transit Authority shared a root word with two unrelated
  sibling-repo orgs and was renamed to Cresthaven Transit Authority; four
  real candidate collisions found and struck BEFORE use in Chapter 5 —
  Ridgemont, Harrowgate, Fernwood, Pinecrest). Any future chapter should
  extend this list, not restart it.
- **State explicitly, in each new chapter's own lesson text, what it is
  NOT re-teaching** from `ai-engineering-for-everyone`,
  `context-engineering-for-everyone`, or `ai-security-for-everyone`
  wherever its subject sits close to theirs — Chapter 1 modeled this
  directly in its "Why This Course Exists" section.

## Last completed: Chapter 9 (opens Module 5)

**Chapter 9 — "Evaluating Classification and Extraction" — is built,
validated, registered, audited, and committed.** It opens Module 5
(Evaluation by Task Type), shifting from Modules 1-4's task-agnostic
machinery to methodology specific to classification and extraction: the
confusion matrix; per-class precision/recall/F1; macro vs. micro vs.
weighted averaging (and why they can disagree sharply on imbalanced
data); multi-label evaluation (subset accuracy, Hamming loss, per-label
P/R/F1); extraction's exact-match trap and the token-level/span-level
partial-match fix; the precision-recall tradeoff and threshold selection
against a stated business constraint; and calibration (reliability
diagrams, Expected Calibration Error). All self-implemented in Python
stdlib only (no `scikit-learn`/`numpy`). Hook: Vosswick Home Insurance's
ClaimRoute, whose "90% accuracy" hid a rare class (`cancellation`) with
0.000 recall — the same "an aggregate number hides a real failure"
pattern Chapter 1 established, now applied to classification. `lesson.html`
contains **12 code-window blocks (24 total `<pre><code>` elements) — a
deliberate density increase over Chapters 2-8's 8-block/17-element
convention.** Ollama was checked fresh and genuinely used for one
disclosed spot-check (a first 170s-timeout call failed/killed, a
280s-timeout retry succeeded in 134.9s and correctly classified a live
test message) — illustrative, not a substitute for the chapter's own
fixed 50-item dataset. Registration updated (`assets/chapters-data.js`
path, `index.html` hero "9 of 13 chapters", `docs/curriculum/index.html`
Ch. 9 "Live" + Module 5 "In Progress"); `scripts/local_check.sh` clean;
exercises 29/29, practice 8/8, and this chapter's own Module 5
applied-lab project (Ravensmoor Regional Water Authority/MeterDisputeSort)
27/27. Full record in `quality-audits/chapter-09-audit.md`, which extends
the running fictional-org exclusion list to **108 orgs across Chapters
1-9**.

## Last completed before that: Chapter 8 (closes Module 4)

**Chapter 8 — "Significance Testing for Model and Prompt Comparison" —
is built, validated, registered, audited, and committed.** It answered
the question Chapter 7 left open: given two measured eval scores (Prompt A
vs. B, Model X vs. Y), is the difference statistically significant or
plausibly sampling noise? It teaches paired-vs-unpaired comparison design,
a paired permutation test and paired t-test for two mean scores, McNemar's
test for two paired pass rates, what a p-value does and does not mean,
statistical vs. practical significance, and the multiple-comparisons/
p-hacking trap with a named guard — all self-implemented in stdlib
(`math`/`random`, no `scipy.stats`) on disclosed fixed-seed simulated
paired data. No live Ollama call (deliberate, disclosed choice, same
reasoning Chapter 7 used). Registration updated
(`assets/chapters-data.js` path, `index.html` hero "8 of 13 chapters /
4 of 6 modules", `docs/curriculum/index.html` Ch. 8 "Live" + Module 4
"Complete"); `scripts/local_check.sh` clean; exercises 25/25, practice
8/8. Full record in `quality-audits/chapter-08-audit.md`, which extends
the running fictional-org exclusion list to **96 orgs across Chapters
1-8**. **The L3 Independent project was deliberately deferred** —
`chapter-08/project/` is intentionally empty; it is now unblocked (see
below).

## Last completed: Chapter 10 (continues Module 5)

**Chapter 10 — "Evaluating Generation, RAG, and Multi-Turn Systems" — is
built, validated, registered, audited, and committed.** It continues
Module 5 with faithfulness/groundedness, relevance, and multi-turn
coherence/goal-completion evaluation. Hook: Mossvale Regional Library
Network's StackFinder, whose team's only check was an LLM-judge relevance
rating (4.75/5) while StackFinder fabricated a late-fee schedule the
library doesn't charge and invented a passport-photo service from nothing.
`lesson.html` contains 13 code-window blocks (26 total `<pre><code>`
elements), exceeding Chapter 9's own 12/24. Two real live Ollama calls both
succeeded within a single 280-second timeout each (103.0s, 141.0s) — the
featured call's real, disclosed result was a genuinely mixed one (a
substantively correct but heavily paraphrased answer scored 0.000 faithful
by the lexical-overlap checker, the honest mirror-image of the chapter's
own disclosed negation-blindness limitation). Grounded in 4 real,
live-verified sources (RAGAS's faithfulness and answer-relevancy metric
docs, MultiChallenge arXiv:2501.17399, SelfCheckGPT arXiv:2303.08896). 8
exercises (Larkhaven Community College/CourseAdvisor, 32/32), 8 practice
scenarios (8 fresh orgs, 8/8), two `ai-paired.html` pages, 8 interview
questions, a real quiz, and this chapter's own Module 5 applied-lab
project (Redmere Home Appliance Company/ManualAssist, 38/38) per the
curriculum map's own "build a RAG-answer faithfulness/groundedness eval"
lab description. See `quality-audits/chapter-10-audit.md` for full detail,
including the 13 new fictional orgs and the running exclusion list now at
121 orgs across Chapters 1-10.

## Last completed: Chapter 11 (closes Module 5)

**Chapter 11 ("Evaluating Agents and Tool-Use") is built and live, closing
Module 5**. See `quality-audits/chapter-11-audit.md`. Hook: Stormridge
Outdoor Gear Co.'s OrderPilot, a customer-support agent whose team's only
check was whether SOME resolving tool call appeared anywhere in a
trajectory — 87.5% "resolved" under that proxy vs. a real 50% task
completion rate once checked against each ticket's actual correct outcome.
Builds a self-implemented LCS-based trajectory alignment, per-key argument
scoring, a combined per-step classifier (CORRECT/WRONG_ARGS/WRONG_TOOL/
MISSING_STEP/EXTRA_STEP), an independent dependency/order-violation
checker, ground-truth task completion vs. a naive proxy, a completion-vs.-
trajectory-quality divergence demonstration, tool-call precision/recall,
an argument-threshold sweep, a live tool-calling model call, and a
combined Agent-Trajectory Eval gate (HOLD: all three checks failed). **A
real, disclosed limitation was found by actually running this chapter's
own code**: the step classifier's own alignment heuristic mislabeled a
pure ordering problem as a tool substitution, caught only by an
independent order-violation check — named explicitly in-lesson as a worked
demonstration of this course's own "an eval harness deserves the same
skepticism as the system it evaluates" discipline. `lesson.html` contains
14 code-window blocks (28 total `<pre><code>` elements), exceeding Chapter
10's 13/26. One live Ollama tool-calling call succeeded but took 432.7
seconds — the worst latency recorded by any chapter to date — and returned
a syntactically perfect tool call that nonetheless skipped required
verification steps, a genuine finding about tool-call SELECTION
reliability distinct from JSON-syntax reliability. 8 exercises (Millstone
Regional Hospital Network/ApptPilot, 33/33), 8 practice scenarios, two
`ai-paired.html` pages, 8 interview questions, a real quiz, and this
chapter's own Module 5 applied-lab project (Wickfield IT Services'
HelpDeskPilot, 40/40) per the curriculum map's own "build an
agent-trajectory eval" lab description. Registration updated (Ch. 11 live,
Module 5 marked "Complete", matching how Chapter 8 closed Module 4 and
Chapter 6 closed Module 3); `scripts/local_check.sh` clean. Fictional-org
exclusion list now 134 orgs across Chapters 1-11.

## Last completed: Chapter 12 (opens Module 6)

**Chapter 12 ("Building an Evaluation Platform") is built and live, opening
Module 6**. See `quality-audits/chapter-12-audit.md`. Hook: Thornquist Home
Services Group, a holding company running three LLM products (QuoteDraft,
DispatchNotes, ClaimReplyDraft) each with its own correctly-built
launch-time eval and zero shared infrastructure — an undocumented model
swap on DispatchNotes went undetected for 21 days until a customer
complaint forced a manual re-run. Builds dataset versioning (content-hash
snapshots), a run registry (immutable per-run records), a self-implemented
Population Stability Index drift check (with a real, disclosed
bin-count-sensitivity limitation found by actually running the code), and
a regression gate (reusing Chapter 8's own paired permutation test as a
black box). A combined CI-style gate, a multi-product dashboard, and a
governance/ownership audit tie the four pieces together; a counterfactual
closing calculation shows the platform would have caught DispatchNotes'
regression the same day it happened (0 days) versus the actual 21-day gap.
`lesson.html` contains 14 code-window blocks (28 total `<pre><code>`
elements), matching Chapter 11's own density exactly. **No load-bearing
live-Ollama call — a deliberate, disclosed choice** (drift/regression
detection needs a real time series a single session can't manufacture, the
same precedent Chapters 7-8 set); one additional illustrative (not
load-bearing) live call was made once Ollama was confirmed healthy (68.7s
smoke test, 16.0s illustrative call). Grounded in 4 real, live-verified
sources (Fiddler AI's PSI formula/threshold reference, MLflow's Regression
Testing and CI/CD docs, Braintrust's Datasets docs, and "Evaluation-Driven
Development of LLM Agents," arXiv:2411.13768). 8 exercises (Maplecrest
Municipal Transit Authority/RiderReplyBot, 38/38), 8 practice scenarios,
two `ai-paired.html` pages, 8 interview questions, a real quiz, and this
chapter's own Module 6 applied-lab project (Ashenmoor Telehealth Network's
VisitNoteDraft, 46/46) per the curriculum map's own "infrastructure-design
exercise" assessment. Registration updated (Ch. 12 live, "12 of 13
chapters", Module 6 marked "In Progress"); `scripts/local_check.sh` clean.
Fictional-org exclusion list now 147 orgs across Chapters 1-12.

## Last completed: Chapter 13 (closes Module 6 and the course)

**Chapter 13, "Capstone: Designing a Complete LLM Evaluation System," is
built and live, closing Module 6 and the entire course.** See
`quality-audits/chapter-13-audit.md` (including its Part 2 whole-repo
validation pass). Hook: Corvane Digital Bank's CorvaneAssist, a two-surface
product (KnowledgeReply, a RAG policy Q&A surface; ActionAgent, an
agent/tool-use surface) whose two teams each applied a different partial
slice of this course's own discipline and never evaluated the product as
one coherent system. Composes all eight recipe steps (task-type
decomposition, golden-set design, metric validity, human baseline, judge
validation and bias mitigation, statistical rigor, task-type metrics,
infrastructure) end to end against real, executed code reusing each
Chapter 1-12 implementation directly. `lesson.html` contains 14 code-window
blocks (28 total `<pre><code>` elements), matching Chapter 12's own
density exactly. One illustrative (not load-bearing) live Ollama judge call
(40.6s smoke test, 16.8s illustrative call) scored a real KnowledgeReply
answer a genuinely surprising 3/5, catching a real subtle framing
fabrication. Grounded in 2 new real, live-verified sources (FutureAGI's
2026 evaluation-architecture guide; Arize AI's LLM/agent evaluation guide)
plus a re-verified Chapter 12 citation. 8 exercises (Thistlewick Regional
Utilities/UtilityAssist, 33/33), 8 practice scenarios, two `ai-paired.html`
pages, 8 interview questions, a real quiz, and this chapter's own **L4
Architecture Challenge project** (Corranmoor Health Network's CarePath, a
written design-document artifact graded by `self_check.py`'s structural
arithmetic plus a 6-criterion `RUBRIC.md`, mirroring `ai-engineering-for-
everyone`'s own Chapter 13 artifact-shape precedent). Registration updated
(Ch. 13 live, "13 of 13 chapters", Module 6 marked "Complete");
`scripts/local_check.sh` clean across the whole repo. Final fictional-org
exclusion list: 160 orgs across Chapters 1-13, closed for the course.

## Current task: none — the course is complete

**All 13 chapters and all 6 modules are built, registered, and passing
every local check.** Chapter 13, "Capstone: Designing a Complete LLM
Evaluation System," was the final chapter — it closed Module 6 (Evaluation
Infrastructure and Capstone) and, with it, the entire course. It is the
course's own L4 Architecture Challenge project tier: a business problem
only, no scaffold, asking a student to design and defend a complete
evaluation system for Corranmoor Health Network's two-surface CarePath
product (a RAG component and an agent/tool-use component), composing every
discipline this course built by name — metric validity (Ch. 1-2),
golden-set construction (Ch. 3), human evaluation and agreement (Ch. 4),
LLM-judge design and bias mitigation (Ch. 5-6), statistical rigor (Ch.
7-8), task-type-specific methodology (Ch. 9-11), and evaluation
infrastructure (Ch. 12) into one Evaluation System Design Recipe. The
lesson's own worked example (Corvane Digital Bank/CorvaneAssist) ran the
full 8-step recipe end to end against a real two-surface product, including
one illustrative live Ollama judge call, and closed with an honest System
Readiness Gate verdict of HOLD on both surfaces — a real result, not
engineered toward a tidy ending, the same discipline every chapter since
Chapter 1 has modeled. See `quality-audits/chapter-13-audit.md` for the
full build record, including its "L4 artifact-shape decision" section (a
written, defended design document graded against a rubric with one
genuinely mechanical structural check for the checks-to-verdict
arithmetic, mirroring `ai-engineering-for-everyone`'s own Chapter 13
precedent) and its Part 2 whole-repo course-completion validation pass.

Every registration surface was independently re-verified for all 13
chapters together in the same session Chapter 13 shipped:
`assets/chapters-data.js` has a `path` for all 13 chapters;
`index.html`'s hero stats read "13 of 13 chapters live" / "6 of 6 modules
complete"; `docs/curriculum/index.html` has all 13 chapter cards reading
"Live" and all 6 module feature cards reading "Complete" (Modules 1-5 were
already complete from prior sessions, re-confirmed directly rather than
assumed; Module 6 was updated from "In Progress" to "Complete" this
session). `scripts/local_check.sh` passes clean across the entire repo.
All 4 project tiers (L1-L4) are genuinely present and match
`docs/curriculum/CURRICULUM_MAP.md`'s own promises — see
`PROJECT_STATE.md`'s "Course Status: Complete" section for the full
tier-by-tier confirmation.

## Next task after that: there isn't one

Chapter 13 was the last chapter of the entire course. The whole-repo,
site-wide "course complete" validation pass ran in the same session
Chapter 13 shipped — every registration-staleness location checked for all
13 chapters together, `scripts/local_check.sh` passing clean across the
entire repo, and a final, honest confirmation that all 6 modules and all 4
project tiers (L1-L4) genuinely match what `docs/curriculum/
CURRICULUM_MAP.md` promises. See `quality-audits/chapter-13-audit.md`'s
"Part 2" section for the full results. **This course does not grow beyond
its scoped 13 chapters and 6 modules.** The only legitimate remaining work
is human review before any GitHub push (this repo has never been pushed
or given a remote, per every session's explicit instruction).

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
