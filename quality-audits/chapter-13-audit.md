# Chapter 13 Quality Audit — Capstone: Designing a Complete LLM Evaluation System

Chapter 13, the course's FINAL chapter, closes Module 6 (Evaluation
Infrastructure and Capstone) and the entire 13-chapter course. It is a
synthesis chapter, not a new-discipline chapter: it composes every one of
Chapters 1-12's own disciplines (metric validity, golden-set construction,
human evaluation and agreement, LLM-judge design and bias mitigation,
statistical rigor, task-type methodology, evaluation infrastructure) into
one coherent Evaluation System Design Recipe, applied end to end against
Corvane Digital Bank's two-surface CorvaneAssist product (KnowledgeReply, a
RAG surface; ActionAgent, an agent/tool-use surface). This audit records
the L4 artifact-shape decision, the live-Ollama disclosure, the
fictional-org exclusion check, source verification, a self-critique, the
code-density confirmation, and — in Part 2 — the whole-repo course-completion
validation pass this chapter's own session was also responsible for.

## L4 artifact-shape decision

Per `docs/curriculum/CURRICULUM_MAP.md` and this repo's own
`PROJECT_STATE.md` "Next Recommended Task" brief, Chapter 13 IS the
course's L4 Architecture Challenge project tier — "design and defend a
complete evaluation system for a realistic multi-task LLM product;
business/system problem only, no scaffold." Per `ai-engineering-for-
everyone`'s own Chapter 13 precedent (its own L4 capstone used a written
design-document artifact, not a fixture-data `starter.py`), **this
chapter's own project used the same shape**: `DESIGN_DOCUMENT_TEMPLATE.md`
(a business problem only, no provided pipeline), `self_check.py`
(mechanical section-presence and `checks`-to-`verdict` arithmetic
verification, reusing this chapter's own `system_readiness_gate()` logic
directly — not re-derived), `solution/SOLUTION_DESIGN_DOCUMENT.md` (one
complete, honest reference response, both components landing at HOLD, not
an engineered-clean PASS), `solution.py` (runs the self-check against the
reference document), and `RUBRIC.md` (six qualitative criteria, 24/30
passing bar, matching every project since Chapter 5's 80% bar). The lesson
itself (`lesson.html`) additionally carries 14 code-window blocks / 28
`<pre><code>` elements of real, executed composition code — this course's
own standing "run real code, don't just describe it" discipline was not
abandoned even though the project's own deliverable is prose-and-structure,
consistent with `PROJECT_STATE.md`'s own explicit permission for the
lesson and the project to make different shape choices.

## Data-sourcing and live-Ollama disclosure, reported honestly

Most of this chapter's own numbers (Cohen's kappa, the judge-vs-human
Pearson r, the confidence interval, the paired permutation test, the PSI
drift figure) are disclosed, fixed, prepared data
(`random.seed(1301)` where randomness is used), not a live capture — this
chapter's own job is composing eight already-validated disciplines
correctly across two task types, not re-deriving new statistics live,
mirroring Chapters 7-8's and Chapter 12's own precedent for statistics-
and infrastructure-shaped content.

Ollama was checked fresh this session: `curl http://localhost:11434/api/tags`
responded immediately, confirming both `llama3.2:latest` and
`nomic-embed-text:latest` installed. A smoke-test call (`curl -m 280`,
"Say OK") completed in **40.6 seconds** (39.2s `load_duration`), consistent
with this sandbox's documented "slow load, fast generation" pattern. Given
the smoke test succeeded, ONE illustrative (not load-bearing) live call was
made — a real judge call scoring a real KnowledgeReply answer against the
exact groundedness rubric Step 5 designed, closing that step's own "not yet
validated" gap with a genuine, non-cherry-picked live example (the item was
selected before the call was made, as the direct follow-up to an earlier
gap identified in Step 3, not chosen after seeing multiple outputs). That
call returned in 16.8 seconds and produced a genuinely surprising result:
the judge scored the answer a 3, not a 5, correctly flagging a subtle
framing mismatch against the source policy ("after that" reading as "after
a year" rather than "after 12 months," plus an added conditional clause not
in the source). The live call is explicitly illustrative, not load-bearing
— every verdict in the System Readiness Gate section comes from the
disclosed prepared data, and the live score was deliberately NOT fed into
the gate, to keep that boundary clean and auditable.

## Fictional-org exclusion check

The **147-org exclusion list from Chapter 12's own audit** (all names
across Chapters 1-12) was checked against every candidate name before use
this session, via `grep -ril` across every sibling `*-for-everyone` repo
under `/home/dell/projects/` (ai-coding-agents, ai-engineering, ai-security,
context-engineering, devops, genai, mcp, python, rag) and this repo's own
Chapters 1-12. A batch of 28 candidate root words was generated and
grep-checked; 16 were found clean, 12 collided and were struck before use:
Oakspire, Sablewood, Wintermere, Millrace, Cindergate, Larkspur,
Nettlebrook, Foxhollow, Quenby, Rindlewood, and two further near-misses
struck during naming (Halewick, Ornsby — malformed candidates, discarded
before a collision check was even needed). The final 13-org set below
returned zero collisions.

**13 new fictional orgs used this chapter, all pre-checked clean before
use:**

- Corvane Digital Bank (lesson hook and project's own worked-example
  reference product; product CorvaneAssist, surfaces KnowledgeReply and
  ActionAgent)
- Thistlewick Regional Utilities (exercises; product UtilityAssist,
  surfaces BillingReply and OutageAgent)
- Fenbright Telehealth Network (exercises `ai-paired.html`; product
  SymptomAssist, surfaces SymptomLookup and ApptBooker)
- Hallowcrest Logistics Group (practice `ai-paired.html`; product
  RouteAssist, surfaces PolicyLookup and RescheduleAgent)
- Wrenhollow Municipal Water Authority, Duskharrow Freight Cooperative,
  Palegrove Behavioral Health Network, Marrowvale Agricultural Extension,
  Brindlefen Veterinary Alliance, Grayfen Regional Transit Cooperative,
  Ashveil Historical Archive Trust, Vespera Regional Broadcasting Network
  (practice bank, 8 orgs)
- Corranmoor Health Network (project; product CarePath, components
  CarePath Answers and CarePath Scheduler)

**Final exclusion list across the whole course (160 orgs across Chapters
1-13):** the 147 from Chapter 12's audit plus the 13 above. This is the
course's last chapter, so no future chapter needs to extend this list
further — it is recorded here as the complete, closed record.

## Source verification, done honestly

Both new sources were fetched and read live this session via `WebSearch`/
`WebFetch`, not recalled from training data; a third source re-verifies a
Chapter 12 citation directly relevant to this chapter's own Step 8.

1. FutureAGI, "LLM Evaluation Architecture in 2026: The Three-Tier Stack
   That Scales," FutureAGI Blog —
   `futureagi.com/blog/llm-evaluation-architecture-2026`. Confirmed via
   live fetch: "heuristics on every span, distilled judges on a sample,
   humans on the gold-set," and "the cost-coverage trade-off forces a
   layered design" — the direct source for this chapter's own framing of
   the Evaluation System Design Recipe as a layered composition. No
   redirect encountered.
2. Arize AI, "LLM Evaluation: Methods, Metrics, RAG & Agent Evals Guide,"
   Arize AI Resources — `arize.com/resources/llm-evaluation`. Confirmed
   via live fetch: "a RAG application or agent usually needs evaluation at
   several levels," and "agents fail along a path, not only in a final
   answer — the agent-native evaluation framework covers outcome, path,
   decision quality, and reliability" — the direct source for this
   chapter's own framing of why KnowledgeReply and ActionAgent need
   genuinely different metric families. No redirect encountered.
3. Fiddler AI's PSI reference (originally verified in Chapter 12) was
   re-verified as still live and re-cited directly for this chapter's own
   Step 8 threshold application (PSI = 0.362 against the same >0.2
   "highly advised" bar).

## Code-density confirmation

`lesson.html` contains **14 code-window blocks (28 total `<pre><code>`
elements)**, matching Chapter 12's own 14/28 exactly rather than
regressing below it, confirmed via `grep -c "code-window-bar"` and
`grep -c "<pre><code"` against the final file. All logic is self-
implemented in Python's standard library only (`math`, `random`,
`statistics`, `hashlib`, `json`, `urllib.request`), reusing each Chapter
1-12 implementation directly rather than re-deriving new machinery — a
deliberate choice consistent with this chapter's own synthesis framing
("nothing below is new machinery," stated explicitly in-lesson).

## Self-critique

- **Every gate verdict this chapter reports is HOLD, not PASS.** This is
  disclosed and defended in-lesson (an honest result, not engineered
  toward a tidy ending, the same discipline every prior chapter's own
  combined gate has modeled), but a reader working only from this
  chapter's own worked example never sees what a clean PASS looks like end
  to end. This is a legitimate teaching choice (the whole point is that
  real systems rarely clear every gate on the first pass) but is worth
  naming as a scope choice, not an oversight.
- **The live judge call's item (kr-01) was not independently re-verified
  by a second live call.** A single live call, however honestly reported
  and non-cherry-picked, is one data point — this chapter is explicit
  in-lesson that it is illustrative, not load-bearing, and every gate
  number comes from disclosed prepared data instead, but a stricter
  standard would have run the same item twice to check self-consistency
  (Chapter 5's own self-consistency check). Not done here, by scope choice
  given this chapter's own composition focus rather than a fresh judge-
  reliability investigation.
- **The `checks`/`verdict` schema in the project's `self_check.py` uses one
  shared 6-key schema across both components** (`golden_set_stratified`,
  `metric_validated_vs_human`, `human_or_bias_mitigations_applied`,
  `statistical_rigor_passed`, `task_type_metric_passed`, `drift_monitored`)
  rather than each component's own distinct key set (the lesson's own
  worked example used slightly different keys per surface, e.g.
  `groundedness_gate` vs. `trajectory_metric_in_place`). This was a
  deliberate simplification so `self_check.py` could mechanically verify
  arithmetic with one reusable schema rather than two — the tradeoff is
  disclosed here rather than silently smoothed over; a student's own
  written plans (Sections 1.1-1.8, 2.1-2.8) still name each component's
  own specific mechanism, so the simplification only affects the
  mechanically-checked `checks` dict, not the qualitatively-graded prose.
- **Only `llama3.2:latest` was tested as the illustrative judge this
  session** — consistent with every prior chapter's own single-model
  scope, not a new gap.

## Verification summary

- `python3 exercises/solution.py`: 33/33 (perfect score); `starter.py`:
  1/33 (fails cleanly — the lone point is a coincidental default-string
  match on the `classify_surface()` starter stub, not a real pass).
- `python3 practice/solution.py`: 8/8 (perfect score); `starter.py`: 0/8
  (fails cleanly).
- `python3 project/solution.py`: PASS — the reference design document
  passes the full structural self-check (23/23 sections,
  `checks`-to-`verdict` arithmetic correct on both components);
  `python3 project/self_check.py DESIGN_DOCUMENT_TEMPLATE.md` against the
  UNFILLED template correctly reports FAIL (checks/verdict blocks still
  `None`), confirming the harness actually discriminates.
- `bash scripts/local_check.sh`: passes clean across the whole repo,
  including all three of this chapter's own `solution.py` files (see Part
  2 below for the full whole-course run).
- Registration confirmed directly (not assumed): `assets/chapters-data.js`
  now has a `path` for `chapter-13`; `index.html` hero reads "13 of 13
  chapters live" / "6 of 6 modules complete"; `docs/curriculum/index.html`
  Chapter 13 card reads "Live" and its Module 6 feature card reads
  "Complete."

---

# Part 2 — Course-Completion Validation Pass

This chapter is the course's last, per `PROJECT_STATE.md`'s own "What
'course complete' should mean once Chapter 13 ships" section. This part of
the audit runs that whole-repo validation pass, not just Chapter 13's own
files, mirroring `ai-engineering-for-everyone`'s own capstone-completion
precedent.

## Registration surfaces, re-verified for all 13 chapters together

- **`assets/chapters-data.js`**: every one of Chapters 1-13 has a `path`
  entry, confirmed via `grep -n "path:" assets/chapters-data.js` returning
  13 matches, one per chapter, each pointing at a `lesson.html` under the
  matching `chapters/chapter-NN-.../` directory.
- **`index.html` hero stats**: reads "13 of 13 chapters live" and "6 of 6
  modules complete," confirmed by direct read of the file (not assumed
  from a prior session's claim) after this session's own edit.
- **`docs/curriculum/index.html`**: all 13 chapter cards read "Live"
  (confirmed via `grep -c "— Live</span>" docs/curriculum/index.html`
  returning 13, zero remaining "Planned" or "In Progress" chapter-card
  strings), and all 6 module feature cards independently re-confirmed
  reading "Complete" — Module 1 through Module 5 were already "Complete"
  from prior chapters' own sessions (re-read directly this session, not
  assumed from memory), and Module 6 was updated from "In Progress" to
  "Complete" this session specifically because Chapter 13 is what closes
  it.

## `scripts/local_check.sh`, whole repo

Run clean at the end of this session: folder structure, placeholder-text
scan, Python syntax check across every chapter's Python file, every
`exercises/solution.py`/`project/solution.py`/`practice/solution.py`
across all 13 chapters (including Chapter 13's own three, and Chapter 6's
nested `chapter6-extension/` solution, verified manually per Chapter 6's
own audit note since the script's glob does not descend into that nested
directory), JS syntax and chapter-path validation, and a secrets scan. All
sections reported OK; final line: "All local checks passed. Safe to push."

## Project tiers L1-L4, confirmed against `CURRICULUM_MAP.md`

- **L1 Guided** — shipped with Chapter 1 (Talbrook Freight Underwriters/
  RiskNote), a structural self-check harness plus a 5-criterion
  `RUBRIC.md`, matching the curriculum map's "diagnose a given system's
  invalid/misleading metric and design a better one, with a mini golden
  set" description.
- **L2 Assisted** — the golden-set-and-ratings half shipped with Chapter 4
  (Yewbridge Regional Health Network/CarePlanDraft), the judge-calibration
  half added by Chapter 6's own sibling-directory extension
  (`chapters/chapter-04-.../project/chapter6-extension/`), matching the
  curriculum map's "build a golden set and a calibrated LLM judge for a
  provided pipeline, partial scaffold" description exactly, including its
  stated two-chapter delivery span.
- **L3 Independent** — shipped after Chapter 8 (per each intervening
  chapter's own project-timing decision, deferred correctly through
  Module 4 and applied further through Module 5's task-type chapters),
  matching "a statistically rigorous comparison of two prompt/model
  candidates across task types, no scaffold."
- **L4 Architecture Challenge** — this chapter's own Corranmoor Health
  Network/CarePath project, matching "design and defend a complete
  evaluation system for a realistic multi-task LLM product; business/
  system problem only" exactly, including the "no scaffold" requirement
  (a business problem and a document template, no fixture data).

All four tiers are genuinely present, genuinely gradeable (a structural
harness or self-check plus a written rubric for each), and consistent with
what `docs/curriculum/CURRICULUM_MAP.md` has promised since the course's
own discovery session.

## Modules 1-6, confirmed complete

All 6 modules (`docs/curriculum/CURRICULUM_MAP.md`'s own 6-module
structure) have every one of their chapters live: Module 1 (Ch. 1-2),
Module 2 (Ch. 3-4), Module 3 (Ch. 5-6), Module 4 (Ch. 7-8), Module 5
(Ch. 9-11), Module 6 (Ch. 12-13). Each module's own curriculum-map-promised
assessment shape is present: Module 1's metric-validity exercise (folded
into Chapter 2's own L1 project timing), Module 2's golden-set/human-eval
combination (the L2 project's first half), Module 3's judge-calibration
combination (the L2 project's second half, Chapter 6), Module 4's
statistical-comparison assessment (the L3 project), Module 5's applied
task-type evaluation exercises (Chapters 9-11's own single-chapter labs),
and Module 6's infrastructure-design exercise (Chapter 12's own applied
lab) plus this chapter's own capstone rubric.

## `AI_HANDOFF.md` and `PROJECT_STATE.md`

Both updated this session: `AI_HANDOFF.md`'s completion record now states
the course is fully built, mirroring `ai-engineering-for-everyone`'s own
"course complete" framing; `PROJECT_STATE.md`'s "Next Recommended Task"
section has been replaced with a "Course Status: Complete" section, with
no dangling pointer to a nonexistent Chapter 14.

## What remains, honestly

- GitHub remote/push — **not done, deliberately**, per every session's
  explicit instruction. This repo stays local-only until a human
  explicitly authorizes a push, matching `ai-engineering-for-everyone`'s
  own policy of staying local-only pending review even after course
  completion.
- Everything else — all 13 chapters' lessons, quizzes, exercises, practice
  banks, interview questions, projects, and quality audits; all 6 modules'
  own assessments; all 4 project tiers (L1-L4); every registration surface;
  and a clean `scripts/local_check.sh` run across the whole repo — is
  genuinely done.
