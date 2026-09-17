# Chapter 12 Quality Audit — Building an Evaluation Platform

Chapter 12, "Building an Evaluation Platform," opens Module 6 (Evaluation
Infrastructure and Capstone). It is a genuine shift in kind from Chapters
9-11's own task-type metric chapters: not a new metric family, but the
infrastructure that turns one-off, correctly-built eval scripts (Chapters
1-11's own discipline) into a shared, versioned, monitored system serving
multiple products over time — dataset versioning, a run registry, drift
detection, and a CI-style regression gate. This audit records the
project-timing decision, the live-Ollama disclosure, the fictional-org
exclusion check, source verification, a self-critique, and the
code-density confirmation.

## Project-timing decision

Per `docs/curriculum/CURRICULUM_MAP.md`, Module 6's own assessment is
"infrastructure-design exercise (Ch. 12) + capstone rubric (Ch. 13)" — no
numbered L1-L4 ladder project lands in Module 6 (the L4 Architecture
Challenge is the Chapter 13 capstone itself, not a Chapter 12 deliverable).
**Decision: Chapter 12 ships this chapter's own single-chapter applied lab**
(Ashenmoor Telehealth Network's VisitNoteDraft), matching Chapters 9-11's
own precedent for shipping a Module-specific applied lab rather than a
numbered ladder project. The project applies the full toolkit — dataset-
version diffing, a self-implemented Population Stability Index, a
regression gate built on a given (not re-derived) paired permutation test,
and a combined evaluation-platform gate — to real, fixed platform data (a
dataset-hash snapshot pair, a 10-run eval history), plus an open-ended
platform-hardening memo graded structurally and via a 5-criterion
`RUBRIC.md`. `solution.py` scores a perfect 46/46.

## Data-sourcing and live-Ollama disclosure, reported honestly

This chapter's core datasets (the lesson's 10-run DispatchNotes history,
the exercises' 5-item hash-diff/binning/regression-pair sets, the practice
bank's 8 scenarios, and the project's 10-run VisitNoteDraft history) are
disclosed, fixed-seed simulated data (`random.seed(1201)` in the lesson,
`random.seed(4207)` in the project), not live captures. This is a
deliberate choice specific to this chapter's own content shape, stated
directly in `lesson.html`'s own live-testing section: drift and regression
detection are inherently about change OVER TIME, and no number of live
model calls in a single session can manufacture a real multi-week
production history. Chapters 7-8's own precedent (statistics-shaped
content teaches equally well on disclosed, fixed-seed simulated data)
generalizes here more directly than Chapters 9-11's own live-call
precedent, which needed a live model OUTPUT to score, not a time series.

**Ollama was checked fresh this session.** `curl
http://localhost:11434/api/tags` responded immediately, confirming both
`llama3.2:latest` and `nomic-embed-text:latest` installed. A smoke-test
call (`curl -m 280`, "Say OK") completed in **68.7 seconds** (67.0s of it
`load_duration`) — consistent with this sandbox's documented "slow load,
fast generation" pattern. Given the smoke test succeeded and this
chapter's own core content does not depend on a live call to teach its
subject (unlike Chapters 9-11), **one additional illustrative live call
was made** rather than treated as load-bearing: a real dispatch-note
summary drafted from a real technician transcript, scored against a
self-implemented required-facts checker (all 5 required facts present,
`live_item_score = 1.000`), and logged into the same run registry every
other section built against simulated data. That second call returned in
**16.0 seconds** — fast this run, though this course has learned not to
expect that consistently (Chapter 11's own single live call took 432.7
seconds, the worst latency recorded by any chapter to date). The live call
is explicitly disclosed as illustrative, not load-bearing: every number in
this chapter's own drift, regression, and gate demonstrations comes from
the disclosed simulated history, not from the one live item.

Every function in this chapter (`item_hash`/`snapshot_dataset`/
`diff_versions`, `log_run`/`runs_for_product`,
`population_stability_index`/`psi_verdict`, `paired_permutation_test`
(reused from Chapter 8, not re-derived)/`regression_gate`,
`evaluation_platform_gate`, `text_dashboard`, `ownership_audit`/
`governance_report`) is self-implemented in Python's standard library only
(`hashlib`, `json`, `math`, `random`, `statistics`, `urllib.request`) — no
`scikit-learn`, `numpy`, or third-party MLOps/eval-platform package (no
MLflow, Weights & Biases, Braintrust, or LangSmith library was imported or
executed; those platforms are cited in Sections 3, 7, and 9 as real-world
context, not as dependencies this chapter's code relies on).

**Independent verification this session:** all 14 code blocks were
re-extracted from the final `lesson.html` (via a regex pass matching every
`<div class="code-window">...<pre><code>...</code></pre>` block) and
re-run cumulatively in lesson order. A genuine bug was found and fixed by
this same verification pass: the lesson's Section 4 (run registry) as
first drafted only logged DispatchNotes' own 10-run history, while Section
9 (combined gate) and later sections iterate `for product in products`
over all three Thornquist products — running the extracted blocks
cumulatively raised an `IndexError` on `runs[0]` for QuoteDraft and
ClaimReplyDraft, since their run histories were never logged anywhere in
the narrated code. The fix: Section 4's own code block was extended to
also log both comparison products' 10-run histories (stable, no model
swap), with the printed output updated to disclose this addition
explicitly rather than silently patched. Re-running all 14 blocks
cumulatively after the fix (skipping only the one live-network block, run
and verified separately) produced output matching the pasted lesson text
byte-for-byte. This is the second chapter in a row (after Chapter 11's own
formatting-gap catch) where the cumulative re-execution pass caught a real
structural gap that block-by-block review alone would have missed — a
direct demonstration of this course's own "run every example for real, in
the order a reader would" discipline.

## Fictional-org exclusion check

The **134-org exclusion list from Chapter 11's own audit** (all names
across Chapters 1-11) was checked against every candidate name before use
this session, via `grep -ril` across every sibling `*-for-everyone` repo
under `/home/dell/projects/` (ai-coding-agents, ai-engineering,
ai-security, context-engineering, devops, genai, mcp, python, rag) and
this repo's own Chapters 1-11. Several candidate root words collided and
were struck before use: Hartwell, Emberlynn, Vantage, Fennwick, Ironvale,
Sable, Corrigan, Pemberton, Brindlewood, Solmere, Ashford, Rookwood,
Quillmark, Grantham, Windmere, Emberglass, Sootmarsh. The final 13-org set
below returned **zero collisions**.

**13 new fictional orgs used this chapter, all pre-checked clean before
use:**

- Thornquist Home Services Group (lesson hook; products QuoteDraft,
  DispatchNotes, ClaimReplyDraft)
- Maplecrest Municipal Transit Authority (exercises; product
  RiderReplyBot)
- Larchfield Community Bank (exercises `ai-paired.html`; product
  LoanNoteDraft)
- Wexbourne Regional Airport Authority (practice `ai-paired.html`; product
  GateAssist)
- Hollowfen Behavioral Health Partners, Marrowick Grain & Feed
  Cooperative, Cairnhollow Independent Bookstore Guild, Cloverfen Dairy
  Cooperative, Ravenglass Ferry Authority, Wickmere Home Warranty Group,
  Faldstone Legal Document Services, Grimsdale Regional Power Cooperative
  (practice bank, 8 orgs)
- Ashenmoor Telehealth Network (project; product VisitNoteDraft)

**Running exclusion list going forward (147 orgs across Chapters 1-12):**
the 134 from Chapter 11's audit plus Thornquist, Maplecrest, Larchfield,
Wexbourne, Hollowfen, Marrowick, Cairnhollow, Cloverfen, Ravenglass,
Wickmere, Faldstone, Grimsdale, Ashenmoor.

## Source verification, done honestly

All 4 sources were fetched and read live this session via `WebSearch`/
`WebFetch`, not recalled from training data.

1. Fiddler AI, "Measuring Data Drift with the Population Stability Index
   (PSI)," Fiddler AI Blog —
   `fiddler.ai/blog/measuring-data-drift-population-stability-index`.
   Confirmed via live fetch: the exact PSI formula
   (`PSI = Σ(ActualProp(b) - ExpectedProp(b)) × ln(ActualProp(b)/ExpectedProp(b))`)
   and the conventional interpretation thresholds (&lt;0.1 similar, 0.1-0.2
   moderately different, &gt;0.2 "highly advised to develop a new model on
   a more recent sample") — the direct source for this chapter's own PSI
   implementation and threshold choices. No redirect encountered.
2. MLflow, "Regression Testing and CI/CD," MLflow AI Platform
   documentation —
   `mlflow.org/docs/latest/genai/eval-monitor/regression-testing/`.
   Confirmed via live fetch: "each test starts from a particular failure
   mode you have already seen and turns it into a binary pass/fail check,"
   and "a failing assertion fails the pytest job, which fails the check,
   which blocks the pull request, exactly like a unit test" — the direct
   source for this chapter's own CI-style gate framing. No redirect
   encountered.
3. Braintrust, "Datasets," Braintrust platform documentation —
   `braintrust.dev/docs/platform/datasets`. Confirmed via live fetch:
   datasets are "versioned: every change is tracked, so experiments can
   pin to specific versions" — the direct source for this chapter's own
   dataset-versioning framing. No redirect encountered.
4. Anonymous authors, "Evaluation-Driven Development of LLM Agents: A
   Process Model and Reference Architecture," arXiv:2411.13768 —
   `arxiv.org/abs/2411.13768`. Confirmed via live fetch: "traditional
   evaluation methods, built around fixed benchmarks and static test
   suites, fail to capture emergent behaviors or support continuous
   adaptation across the lifecycle," and its own EDDOps framing
   "embed[s] evaluation as a continuous, governing function rather than a
   terminal checkpoint" — the direct source for this chapter's own closing
   framing and forward link to Chapter 13's capstone. No redirect
   encountered.

A first `WebFetch` on Evidently AI's own drift-metrics documentation page
was tried before settling on Fiddler AI as the PSI source — Evidently's
page named PSI as one of "20+ drift methods" but did not surface the exact
formula or threshold values on that page, so a second, more targeted
source was found and verified instead, the same "re-verify live, don't
settle for a page that doesn't actually contain the quote needed" discipline
this course's own standing convention requires.

## Code-density confirmation

`lesson.html` contains **14 code-window script blocks (28 total
`<pre><code>` elements)** — 14 code windows and 14 matching output blocks,
matching Chapter 11's own 14/28 exactly rather than regressing below it.
The 14 distinct teaching moments: the ownership-audit hook reveal; a
content-hash dataset-versioning snapshot/diff; a platform-wide dataset
audit across all three products; the run registry (10-run DispatchNotes
history, extended to log all three products); a self-implemented PSI drift
check; a bin-count sensitivity sweep (a disclosed real limitation); a
basic regression-gate check (day-1 vs. day-10); a regression sweep finding
the exact day of the real signal; a combined CI-style gate; a
multi-product text dashboard; a governance/ownership report; a live
Ollama run logged into the registry; a counterfactual "what the platform
would have caught, and when" closing calculation; and the final
Evaluation Platform Recipe capstone gate. Every block was actually
executed in the scratchpad this session before being copied in, with
pasted output matching real execution byte-for-byte (see the
independent-verification note above for the one bug this same pass
caught and fixed).

## Self-critique

- **The PSI bin-sensitivity finding is real, not manufactured for
  teaching effect** — it was discovered by actually sweeping bin counts
  against the same simulated data, not decided in advance and then
  engineered into the numbers. This is exactly the kind of honest,
  non-cherry-picked result this course's standing discipline requires,
  but it also means the lesson's own "first drift flag" narrative (Section
  5) had to be corrected by Section 6's own finding rather than presented
  as clean from the start — disclosed directly rather than smoothed over.
- **The regression gate's `paired_permutation_test` pairs scores by
  INDEX, not by item identity** — a simplification inherited directly from
  Chapter 8's own implementation and reused here without modification, per
  this chapter's own stated boundary (reuse Chapter 8's machinery, don't
  re-derive it). In a real production system, pairing by a stable item ID
  rather than list position would be the correct approach if item order
  can vary between runs; this chapter's simulated runs happen to preserve
  item order by construction, so the simplification doesn't distort this
  chapter's own numbers, but it is worth flagging for a reader adapting
  this code to messier real data.
- **The project's regression-gate significance test uses `n_perms=2000`
  with a fixed seed (13)**, the same values Chapter 8 itself used — this
  keeps the project's own expected values exactly reproducible for
  automated grading, at the cost of the p-value being a fixed
  approximation rather than a value that would change slightly on an
  unseeded re-run. This tradeoff (reproducible grading vs. true
  re-randomization) is inherent to any fixed-seed teaching exercise and is
  not unique to this chapter.
- **The live Ollama call's required-facts scorer is a simple keyword-match
  checker** (5 required substrings), not a rubric-grounded judge — an
  intentionally lightweight illustrative check appropriate for a single
  demo item, explicitly not presented as this chapter's own production-
  grade scoring method (that role belongs to Chapters 1-11's own
  task-type-specific metrics, assumed as a given input to this chapter's
  registry, not re-derived here).

## Verification summary

- `scripts/local_check.sh`: **passes clean**, confirmed via `bash -x`
  trace to verify it picks up and executes all three of Chapter 12's own
  `solution.py` files (exercises, practice, project).
- `exercises/solution.py`: **38/38**. `exercises/starter.py`: fails
  cleanly at 7/38 (structural partial credit from the given data
  scaffolding; every TODO-gated point is 0), no crash.
- `practice/solution.py`: **8/8**. `practice/starter.py`: fails cleanly
  at 0/8, no crash.
- `project/solution.py`: **46/46**. `project/starter.py`: fails cleanly
  at 0/46, no crash.
- Registration updated: `assets/chapters-data.js` (Chapter 12 now has a
  `path`), `index.html` hero ("12 of 13 chapters live"),
  `docs/curriculum/index.html` (Chapter 12 card "Live"; Module 6 feature
  card updated from no-suffix to "In Progress," since Chapter 13's
  capstone still closes the module).
