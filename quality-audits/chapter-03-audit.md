# Chapter 3 Quality Audit: Designing Golden Sets and Eval Datasets

Session date: 2026-08-24 (continuation of the same session that built
Chapters 1-2). Module 2 opens with this chapter.

## Project-timing decision (resolved explicitly, as required)

**Decision: no `project/` ships with Chapter 3.**

Reasoning, following the running convention Chapter 2's own audit set for
future module boundaries (check whether the earlier or the module-closing
chapter's material actually supports a project, don't assume the map's
literal chapter number):

- The curriculum map's project ladder states the **L2 Assisted** project
  "ships after Ch. 4, judge layer added by Ch. 6" — a golden set plus a
  calibrated LLM judge for a provided pipeline. Chapter 3 supplies only
  half of that: golden-set construction methodology. It does not teach
  human-rating collection or inter-annotator agreement (Chapter 4's own
  subject, needed for the "real human ratings" half of a defensible
  golden set) or judge calibration (Module 3's subject). Shipping an L2
  project here would ask learners to build an artifact this course has
  not yet taught them how to fully validate.
- Unlike the Chapter 1/2 boundary (where Chapter 1's material was
  independently sufficient to support a complete, gradeable L1 project
  one chapter early), Chapter 3's own material is a genuine half of a
  two-chapter module — Chapter 3 builds the dataset, Chapter 4 builds the
  human-evaluation process that gives that dataset trustworthy ground
  truth. Neither chapter alone is a complete "build a golden set" story;
  splitting the project here would either duplicate Chapter 4's own
  exercises in miniature or ship a project missing half its stated scope.
  This is case (b) from Chapter 2's own stated convention: the
  module-closing chapter's material is what the project actually needs,
  so the map's literal phrasing ("ships after Ch. 4") is followed as
  written, not pulled forward.
- Module 2's own curriculum-map assessment line ("golden-set design +
  agreement-measurement exam") itself spans both chapters, confirming the
  module -- not either chapter alone -- is the intended completion unit
  for a gradeable artifact at this depth.

**Running convention reaffirmed**: this is the second time this
project-timing check has been applied explicitly (Chapter 2 resolved case
(a); Chapter 3 resolves case (b)) — both outcomes are legitimate under the
same test, and each was decided by what the material actually supports,
not by mechanically following or mechanically front-loading the map's
literal chapter numbers.

## Live-testing outcome (disclosed honestly, as required)

**A live Ollama call was attempted and did not succeed this session.**
Per `PROJECT_STATE.md`'s own "Next Recommended Task" scoping, a live
model call is optional for this chapter (dataset construction is not
inherently model-calling the way Chapters 1-2's judge comparisons were).
This chapter's hook was originally designed around a live 18-item
`llama3.2:latest` safety/faithfulness judge call (in the same style as
Chapters 1-2's own live comparisons), attempted in good faith with a
real, generous budget:

1. The full 18-item script was run in the background with no fixed
   timeout; after 10+ minutes with zero output, `ps` showed the Python
   process still alive but essentially idle (4 seconds of accumulated CPU
   time over 10 minutes), consistent with a genuine network/request hang
   rather than active computation. Killed.
2. A single-message diagnostic call via the `openai` client (`timeout:
   270`, wrapped in a 280-second `timeout`) produced zero output and
   exited via timeout.
3. A direct `ollama run llama3.2 "Say OK"` CLI diagnostic (150-second
   `timeout`) showed the underlying `llama-server` subprocess genuinely
   consuming 100% CPU for the visible duration of the attempt — ruling
   out an idle/network hang for that specific attempt — and still did not
   return a response within the budget.

`curl http://localhost:11434/api/tags` succeeded throughout, confirming
`llama3.2:latest` installed and the server process reachable; the
failure is specific to completing an inference request, not server
availability. This is the same intermittent-hang pattern
`PROJECT_STATE.md`'s "Known Issues" and every prior chapter's own
testing notes document, but worse this session than the
slow-but-eventually-successful pattern Chapters 1-2 reported (both of
which succeeded on a background retry within ~90 seconds to ~2 minutes).
Rather than fabricate or estimate a model response, or spend
further session time on repeated retries against a component already
shown unreliable this session, this chapter's hook was rebuilt around a
deterministic, no-LLM required-safety-phrase checker that makes the same
pedagogical point (a golden set's aggregate numbers can look perfect
while a real case type goes completely unchecked) without depending on
a component that could not be made to respond reliably this session.
This is disclosed directly in `lesson.html`'s own "A Note on This
Chapter's Live Testing" section, not silently worked around. A future
session attempting a live-model chapter (Chapter 5 onward, where a judge
call is load-bearing rather than optional) should re-check Ollama fresh
rather than assume either this session's failure or a prior session's
success generalizes.

## Code density (measured by Chapter 2 audit's own methodology)

Counted directly against `lesson.html`, not assumed: **8 code-window
script blocks, 17 total `<pre><code>` elements** (including the
Recipe diagram's own pseudocode figure and the walkthrough table, which
are not script blocks). This matches Chapter 2's own comparable count
(8 code-window blocks, 17 total `<pre><code>` elements) exactly, meeting
this course's own density bar rather than merely approaching it.

**Every one of the 8 code blocks was executed for real this session
before being copied into `lesson.html`**, and verified twice this
session, not assumed correct from the scratchpad run alone: (1) each
block was extracted from the final `lesson.html` file and re-run
independently against its own captured output block, confirming an exact
match for 6 of 8 blocks standalone; (2) the 2 blocks that depend on
variables/functions defined in an earlier block in the same lesson's
narrative flow (`stratified_sample.py` needs `TASK_TAXONOMY` from Step 1;
`golden_set_recipe.py` needs `coverage_gap_report` from Step 1) were
verified by concatenating all 8 blocks in lesson order into one script
and running it end to end — this is the same running-narrative
convention Chapters 1-2 used (e.g. Chapter 2's own `final_comparison_table.py`
block depends on `cosine_scores` and `pearson_r` defined in earlier
blocks), not a new pattern. The full cumulative run completed with exit
code 0 and every printed line matched every output block in
`lesson.html` exactly.

## Honest self-critique

**What's strong:**
- The hook (Hearthwick Senior Living Network/DischargeDraft) is
  genuinely distinct from Chapters 1-2's failure mode: Priya's team did
  everything those chapters taught correctly (task-appropriate metric,
  real human ratings, a real computed correlation) and still shipped a
  regression, because the dataset behind the correlation was never
  representative — the exact "you did the metric-validation step
  correctly and still got burned" gap `PROJECT_STATE.md`'s own handoff
  specified for this chapter.
- The recipe's five steps (G1-G5) are each demonstrated with a real,
  distinct, executed script against the same running Hearthwick scenario,
  and the chapter is honest about its own limits: the new 30-item
  stratified golden set does NOT pass the full recipe gate by the end of
  the chapter (it still fails edge-case coverage and per-stratum sizing)
  — a genuinely uncomfortable, not-cherry-picked result reported directly
  rather than engineered toward a tidy "and then everything was fixed"
  ending.
- Step 4's sizing finding is a deliberately honest gut-punch: even the
  improved stratified set fails its own sizing floor in every stratum,
  including the one with the most examples — reinforcing that a golden
  set with better composition is real progress but not automatically
  "done," and forcing a genuine coverage-vs-cost trade-off into the open
  rather than implying the recipe magically produces a finished artifact.
- The practice bank's `ai-paired.html` (Wickford Maritime Museum) is
  built around the exact same sizing-floor-vs-total-size confusion the
  lesson's own Step 4 section warns about, giving learners a second,
  independent test of whether they actually internalized the
  per-stratum distinction or just recognized it once in the lesson.
- Positioning against `ai-engineering-for-everyone` Module 3,
  `ai-security-for-everyone`, and Chapter 4 (this course's own next
  chapter) is stated explicitly by name in the lesson's own "Why This
  Chapter" section, continuing Chapters 1-2's practice.

**Honest gaps:**
- The live-Ollama attempt failed this session (see "Live-testing
  outcome" above) — disclosed directly rather than worked around
  silently, but it does mean this chapter, unlike Chapters 1-2, contains
  no live model-generated text. This was an explicitly permitted scoping
  choice for this chapter per `PROJECT_STATE.md`'s own handoff (a live
  call is optional here), not a silent gap.
- The sizing formula in Step 4 (`recommended_min_n`) is explicitly named
  in-lesson as a simplified rule-of-thumb (the same shape as a standard
  margin-of-error calculation), not a substitute for Module 4's full
  statistical treatment (confidence intervals, power analysis) of a
  specific eval run — flagged the same way Chapter 1's word-overlap F1
  and Chapter 2's cosine-similarity metric were flagged as deliberate
  simplifications, not undisclosed shortcuts.
- The `PRODUCTION_TRAFFIC_SHARE` percentages, the candidate pool sizes,
  and the fine-tuning training-ID overlap are all constructed numbers for
  a fictional organization, not drawn from a real dataset — consistent
  with every prior chapter's fictional-org convention, and stated as such
  implicitly by the story's own framing, not presented as real production
  data.
- This chapter's golden set still relies on a single nurse quality rating
  per item as ground truth, with no treatment of rater disagreement or
  inter-annotator agreement — named explicitly in-lesson (the "Evaluation
  Builder Thought Process" section) as exactly the gap Chapter 4 exists
  to fill, not silently assumed solved.

## Fictional-org exclusion check

Extends Chapters 1-2's combined 24-org list (not restarted). Checked this
session via `grep -ril` across every sibling repo on disk
(`ai-engineering-for-everyone`, `ai-security-for-everyone`,
`context-engineering-for-everyone`, `mcp-for-everyone`,
`ai-coding-agents-for-everyone`, `devops-for-everyone`,
`genai-for-everyone`, `rag-for-everyone`, `python-for-everyone`) plus
this repo's own Chapters 1-2. **Zero collisions found** for every org and
product name introduced this chapter, including a check of "Corrigan,"
"Thistledown," and "Larkhollow" (confirmed still avoided — not
reused this chapter either).

**12 new fictional orgs used this chapter (all checked clean):**

- **Hearthwick Senior Living Network** (lesson hook; product:
  DischargeDraft)
- **Cragmoor Volunteer Fire Corps** (exercises; product: BurnReport)
- **Wrenlow Community Health Clinic** (exercises `ai-paired.html`;
  product: IntakeBrief)
- **Saltmarsh Fisheries Cooperative, Ironvale Manufacturing Guild,
  Nettlecombe Organic Farms Cooperative, Bramblewick Insurance
  Adjusters, Redwing Pediatric Network, Cinderfell Ski Resort Patrol,
  Grayling River Conservancy, Larchmont School District** (practice
  bank, 8 orgs)
- **Wickford Maritime Museum** (practice `ai-paired.html`; product:
  ArtifactBrief)

Combined running exclusion list going forward (36 orgs across Chapters
1-3 of this repo): Corvasse, Palmetto, Marrow Bay, Alderpoint, Millhaven,
Coldharbor, Duskfern, Emberglass, Fenrow, Graywick, Frostgate, Ashmere,
Talbrook, Vellichor, Talus Peak, Petrel Bay, Windrow, Tallgrass,
Copperlin, Slatecross, Tamarisk, Amaranth, Quillmark, Anthracite,
Brackenridge, Hearthwick, Cragmoor, Wrenlow, Saltmarsh, Ironvale,
Nettlecombe, Bramblewick, Redwing, Cinderfell, Grayling, Larchmont,
Wickford.

## Source verification, done honestly

All 4 sources cited in `lesson.html` were fetched and read live this
session via WebFetch, not recalled from training data:

1. Liang, Bommasani, Lee, et al., "Holistic Evaluation of Language
   Models" (HELM), arXiv:2211.09110 — fetched successfully; confirmed
   the taxonomy/coverage-selection quote used to frame Step 1.
2. Sainz, Campos, García-Ferrero, Etxaniz, and Agirre, "NLP Evaluation in
   Trouble: On the Need to Measure LLM Data Contamination for Each
   Benchmark," arXiv:2310.18018 — fetched successfully; confirmed the
   contamination/overestimation quote used to frame Step 5's leakage
   check.
3. scikit-learn documentation, Cross-validation (StratifiedKFold section)
   — fetched successfully; confirmed the stratified-fold and rare-class
   quotes used to frame Step 2's minimum-floor rationale.
4. Rudd, Andrews, and Tully, "A Practical Guide for Evaluating LLMs and
   LLM-Reliant Systems," arXiv:2506.13023 — re-verified live this session
   (the same source Chapters 1-2 cited); confirmed the "proactively
   curate representative datasets" framing, consistent with this
   course's standing discipline of re-verifying a reused source rather
   than assuming a prior fetch is still current.

No source required a redirect this session.

## Code tested before writing

`exercises/solution.py` and `practice/solution.py` were each run for real
this session and produce a perfect score:

```
$ python3 exercises/solution.py   -> TOTAL: 24/24  (sizing arithmetic: n = 30)
$ python3 practice/solution.py    -> TOTAL: 8/8
```

The corresponding `starter.py` files were also run and confirmed to fail
cleanly (0/24 and 0/8) with no crash, confirming both scoring harnesses
actually discriminate between filled-in and empty answers.

Every code block in `lesson.html` (the composition audit, the
deterministic safety-phrase check, the task taxonomy, the stratified
sampler, the edge-case audit, the sizing calculator, the versioning/
leakage/staleness script, and the combined recipe-gate capstone) was
independently re-extracted from the final `lesson.html` and re-run this
session (individually where self-contained, cumulatively in lesson order
where a block depends on an earlier one), with every printed line
matching every corresponding output block in `lesson.html` exactly — not
reconstructed from memory or assumed correct from the original
scratchpad run alone.
