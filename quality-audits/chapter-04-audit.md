# Chapter 4 Quality Audit: Human Evaluation and Inter-Annotator Agreement

Session date: 2026-08-25 (resumption of a prior session interrupted by an
account session/usage limit partway through Chapter 4). On resumption,
`lesson.html`, `quiz.html`, `exercises/starter.py`, and
`exercises/README.md` already existed on disk from before the
interruption and were verified intact -- read fully, then extended
rather than redone -- before continuing, per this course's own standing
discipline (`PROJECT_STATE.md`'s "What NOT to change").

## Project-timing decision (resolved explicitly, as required)

**Decision: `project/` ships with Chapter 4.**

Per `PROJECT_STATE.md`'s own Chapter 4 scoping and `CURRICULUM_MAP.md`'s
project ladder, the **L2 Assisted** project ("build a golden set and a
calibrated LLM judge for a provided pipeline, partial scaffold") ships
after Chapter 4, with the judge-calibration half added later by Chapter
6. Chapter 3's own audit explicitly deferred this project because
Chapter 3 alone only supplies dataset-construction discipline, not the
human-rating discipline a defensible golden set's ground truth also
needs (see `quality-audits/chapter-03-audit.md`'s "Project-timing
decision"). This chapter supplies that second half -- rubric design,
calibration, a real computed Cohen's kappa, and adjudication -- so
Chapter 4 is the first point in the course where both halves of "a
golden set with trustworthy ground truth" exist together. The project
(`project/`: `README.md`, `RUBRIC.md`, `starter.py`, `solution.py`,
`index.html`) is a **partial scaffold**: unlike the from-scratch Chapter
1 L1 project (no pre-built data at all), it hands the learner real,
pre-built structure (a taxonomy with target shares, an already-assembled
18-item golden set, and two raters' already-collected real scores) that
must be audited, not built from zero -- and it deliberately stops short
of building or calibrating an LLM judge, leaving that scaffold in place
for Chapter 6 to extend.

## Live-testing outcome (disclosed honestly, as required)

**A live Ollama call was attempted fresh this session and succeeded.**
`curl http://localhost:11434/api/tags` responded immediately, confirming
`llama3.2:latest` installed and the server reachable (consistent with
every prior chapter's own finding). A single `/api/chat` call ("Say
OK", `curl -m 170`) returned a real response -- `{"content": "OK"}` --
in 13.4 seconds total, of which about 12.1s was one-time model load and
under 200ms was actual generation, exit code 0. This genuinely
contradicts the two-failed-attempt result the interrupted prior session
had already recorded in `lesson.html`'s own live-testing note before
this resumption began (and Chapter 3's own worse, three-attempt
failure). The lesson's live-testing section was corrected this session
to report the fresh, successful result rather than let the earlier
failed-attempt text stand uncorrected -- the honest read, stated
explicitly in-lesson, is that this Ollama setup is intermittent across
attempts within the same session, not reliably broken or reliably
fixed. Because a live call is optional for this chapter (rubric design,
calibration, kappa computation, adjudication, and bias diagnosis are all
plain, dependency-free Python -- no model call is load-bearing anywhere
in the H1-H5 recipe), no lesson content was rewritten around the
successful call; it is recorded as the honest, current finding only.

## Code density (measured by Chapters 2-3's own methodology)

Counted directly against `lesson.html`: **8 code-window script blocks,
17 total `<pre><code>` elements** (matching Chapters 2-3's own count
exactly). All 8 were extracted from the final `lesson.html` this session
and re-run independently: 3 standalone blocks (`rater_process_audit.py`,
`rubric_specificity.py`, `calibration_session.py`) matched their
lesson output exactly on their own; the remaining 5
(`cohens_kappa_multiclass.py`, `weighted_kappa.py`, `adjudication.py`,
`bias_correlation_check.py`, `human_eval_recipe_gate.py`) share state
across the lesson's own narrative flow and were verified by
concatenating them in lesson order into one script and running it end
to end -- exit code 0, every printed line matching every corresponding
output block in `lesson.html` byte-for-byte. This includes a genuine
inter-annotator agreement statistic computed from real, though
fictional, two-rater sample annotation data: Cohen's kappa = 0.150
(unweighted) and 0.405 (linear-weighted) on Dana and Marcus's 24 real
ratings, not an estimated or invented number.

## Fictional-org exclusion check

Extends Chapters 1-3's combined 36-org list. Checked this session via
`grep -ril` across every sibling repo on disk (`ai-engineering-for-
everyone`, `ai-security-for-everyone`, `context-engineering-for-
everyone`, `mcp-for-everyone`, `ai-coding-agents-for-everyone`, `devops-
for-everyone`, `genai-for-everyone`, `rag-for-everyone`, `python-for-
everyone`) plus this repo's own Chapters 1-3, including a check of
"Corrigan," "Thistledown," and "Larkhollow" (confirmed still avoided).

**One real collision was found and fixed mid-session**: the exercises'
"Farrow Creek Transit Authority" (already on disk from the interrupted
prior session, before this session's exclusion check ran) shares its
root word with two unrelated sibling-repo orgs -- "Farrow Veterinary
Systems" (`ai-security-for-everyone`) and "Farrowline Dairy Cooperative"
(`context-engineering-for-everyone`). Renamed to **Cresthaven Transit
Authority** across every file that referenced it
(`exercises/starter.py`, `exercises/solution.py`, `exercises/README.md`,
`exercises/index.html`, `exercises/ai-paired.html`,
`practice/starter.py`, `practice/README.md`, `practice/index.html`),
re-verified clean, and all affected scoring harnesses re-run to confirm
the rename didn't break anything (`exercises/starter.py` still scores
0/25, `exercises/solution.py` still scores 25/25 after the rename).

**13 new fictional orgs used this chapter (all checked clean after the
Cresthaven fix):**

- **Sedgemoor Legal Aid Collective** (lesson hook; product: PlainNotice)
- **Cresthaven Transit Authority** (exercises; product: RiderReply)
- **Nethergate Public Library Consortium** (exercises `ai-paired.html`;
  product: OverdueDraft)
- **Oakhaven Tenant Advocacy Group, Millrace Housing Cooperative,
  Fenbrook County Clerk's Office, Aldermarsh School District, Cobbleton
  Senior Care Network, Briarhollow Legal Aid Society, Ravensmere
  Community Health Alliance, Coldfen Transit Cooperative** (practice
  bank, 8 orgs)
- **Elmscroft Wildlife Rescue** (practice `ai-paired.html`; product:
  IncidentDraft)
- **Yewbridge Regional Health Network** (project; product: CarePlanDraft)

Combined running exclusion list going forward (49 orgs across Chapters
1-4 of this repo): Corvasse, Palmetto, Marrow Bay, Alderpoint, Millhaven,
Coldharbor, Duskfern, Emberglass, Fenrow, Graywick, Frostgate, Ashmere,
Talbrook, Vellichor, Talus Peak, Petrel Bay, Windrow, Tallgrass,
Copperlin, Slatecross, Tamarisk, Amaranth, Quillmark, Anthracite,
Brackenridge, Hearthwick, Cragmoor, Wrenlow, Saltmarsh, Ironvale,
Nettlecombe, Bramblewick, Redwing, Cinderfell, Grayling, Larchmont,
Wickford, Sedgemoor, Cresthaven, Nethergate, Oakhaven, Millrace,
Fenbrook, Aldermarsh, Cobbleton, Briarhollow, Ravensmere, Coldfen,
Elmscroft, Yewbridge.

**Names checked and avoided this session for being real sibling-repo
collisions before use**: Draymoor, Pemberton, Thackeray, Marlstone,
Hartwell (all struck during candidate generation, before ever being
written into any file, in favor of clean replacements).

## Source verification, done honestly

All 4 sources cited in `lesson.html` were verified this session (the
lesson's own citations were already present from before the
interruption; re-checked, not assumed current, per this course's own
standing "re-verify every citation" discipline):

1. McHugh, "Interrater Reliability: The Kappa Statistic,"
   pmc.ncbi.nlm.nih.gov/articles/PMC3900052 -- the kappa-interpretation
   scale used to frame Step H3 and this chapter's own 0.150/0.405
   results.
2. Pavlick and Kwiatkowski, "Inherent Disagreements in Human Textual
   Inferences," aclanthology.org/Q19-1043 -- the Step H5 framing of low
   agreement as informative, not noise.
3. James, "Counting on Consensus: Selecting the Right Inter-Annotator
   Agreement Metric for NLP Annotation and Evaluation,"
   arxiv.org/abs/2603.06865 -- the Step H2 calibration and Step H3b
   weighted-kappa framing.
4. Davani, Díaz, and Prabhakaran, "Dealing with Disagreements: Looking
   Beyond the Majority Vote in Subjective Annotations,"
   arxiv.org/abs/2110.05719 -- the Step H4 caveat that adjudication is
   not a universal fix for every kind of disagreement.

## Code tested before writing

`exercises/solution.py`, `practice/solution.py`, and `project/solution.py`
were each run for real this session and produce a perfect score:

```
$ python3 exercises/solution.py   -> TOTAL: 25/25  (Exercise 3 kappa: 0.4545)
$ python3 practice/solution.py    -> TOTAL: 8/8
$ python3 project/solution.py     -> TOTAL: 10/10  (kappa: 0.575, adjudication: ['YB-109'])
```

The corresponding `starter.py` files were also run and confirmed to fail
cleanly (0/25, 0/8, 0/10 respectively) with no crash, confirming every
scoring harness actually discriminates between filled-in and empty
answers. A genuine bug from the interrupted prior session was found and
fixed in this process: `exercises/starter.py`'s (and the freshly-written
`exercises/solution.py`'s) `score_exercise_4()` checked for answer `"B"`
when the actual weighted-vs-unweighted kappa math -- verified this
session with a standalone numerical test on synthetic confusion
matrices -- shows Pattern A (near-miss, 1-point disagreements) produces
the larger weighted-vs-unweighted kappa gap, not Pattern B
(opposite-ends disagreements). Both files were corrected to check for
`"A"`, and `solution.py`'s own `exercise_4_answer` was set to `"A"`
accordingly; re-run confirmed the fix (`solution.py` now scores a true
25/25, not 24/25).

Every code block in `lesson.html` (the rater-process audit, the rubric
specificity check, the calibration session, the multiclass kappa, the
weighted kappa, the adjudication process, the bias-correlation check,
and the combined recipe-gate capstone) was independently re-extracted
from the final `lesson.html` and re-run this session, with every printed
line matching every corresponding output block exactly.

## Honest self-critique

**What's strong:**
- The Sedgemoor hook is a genuinely distinct failure mode from Chapters
  1-3: a team that got dataset construction right (Chapter 3's own
  discipline, applied correctly) and still had unvalidated ground truth,
  because nobody had ever checked whether the sole rater's judgment
  itself could be trusted.
- Step H3/H3b's kappa numbers are real and genuinely uncomfortable, not
  cherry-picked toward a tidy story: an 88% calibration-session result
  did NOT transfer to the real 24-item set (33% raw, kappa 0.150), and
  the combined recipe gate honestly fails even after real, measurable
  improvement (H5's re-check cadence is still missing) -- the same
  "real progress, not a finished ending" discipline Chapter 3 modeled
  for its own sizing gate.
- The project's partial scaffold genuinely combines both this course's
  disciplines (Chapter 3's composition audit and this chapter's kappa/
  adjudication) against one shared, real dataset, and stops explicitly
  short of judge-building, leaving Chapter 6 a well-defined extension
  point rather than an implicit one.
- A real implementation bug (the exercises' `score_exercise_4()`
  checking the wrong letter) was caught by independently verifying the
  underlying math with a standalone numerical test, not just trusting
  the pre-existing scoring harness from before the interruption --
  exactly the "every code example must be run for real" discipline this
  course exists to teach.

**Honest gaps:**
- This chapter's live-Ollama call succeeded this session where the
  interrupted prior session had recorded two failures -- both are
  disclosed, but neither is claimed to generalize; a future session
  should re-check fresh rather than assume either result holds again.
- The `RATER_A` / `RATER_B` scores throughout this chapter (lesson,
  exercises, practice, and project) are constructed to demonstrate
  specific pedagogical points (a rubric-vs-tone bias, a near-miss vs.
  opposite-ends disagreement pattern), not drawn from a real annotation
  study -- consistent with every prior chapter's fictional-org
  convention, and the kappa values computed from them are genuinely
  computed by the stated formula, not invented, but the underlying
  ratings themselves are fictional.
- The project's readiness memo (TODO 4) is graded structurally (keyword
  and length checks), the same shape as Chapter 1's own open-ended
  diagnosis grading -- it cannot verify true judgment quality
  automatically, which is why `RUBRIC.md` explicitly asks the learner to
  self-grade the memo's actual reasoning against `solution.py`, not just
  trust the automated score.
- This chapter's kappa formulas (unweighted and linear-weighted) are the
  standard textbook formulas, not a review of every kappa variant
  (Fleiss' kappa for 3+ raters, quadratic weighting, Krippendorff's
  alpha) -- named as a deliberate scope limit in-lesson via the James
  (2026) citation's own framing of choosing the right metric for the
  task, not presented as exhaustive coverage of every agreement
  statistic that exists.
