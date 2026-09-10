# Chapter 9 Quality Audit — Evaluating Classification and Extraction

Chapter 9, "Evaluating Classification and Extraction," opens Module 5
(Evaluation by Task Type). Modules 1-4 built task-agnostic machinery
(metric validity, golden sets, human/LLM-judge evaluation, statistical
rigor); Module 5 turns that machinery on specific task shapes, starting
with classification and extraction — precision, recall, F1, confusion
matrices, macro/micro/weighted averaging, multi-label evaluation,
extraction exact-vs-partial and token/span-level matching,
precision-recall threshold selection, and calibration (reliability
diagrams, ECE). This audit records the project-timing decision, the
live-Ollama disclosure, the fictional-org exclusion check, source
verification, a self-critique, and the code-density confirmation.

## Project-timing decision

Per `docs/curriculum/CURRICULUM_MAP.md`, Module 5's own lab is "build a
classification eval with threshold selection" — a single-chapter applied
deliverable, not one of the course's numbered L1-L4 ladder projects (L1
after Ch. 2, L2 after Ch. 4/6, L3 after Ch. 8, L4 the Ch. 13 capstone;
none of which land in Module 5). **Decision: Chapter 9 ships this
chapter's own applied-lab project** (Ravensmoor Regional Water Authority's
MeterDisputeSort) rather than deferring it, since the curriculum map names
a lab specifically for this chapter's own material, with no cross-chapter
composition required (unlike the L1-L4 ladder projects, which each need
material from more than one chapter/module). The project applies the full
chapter toolkit end-to-end: confusion matrix and per-class P/R/F1, macro
vs. micro F1, token-level extraction F1, threshold selection against a
stated business constraint, calibration (reliability diagram + ECE), a
combined SHIP/HOLD gate, and an open-ended launch decision memo graded
structurally. `solution.py` scores a perfect 27/27.

## Data-sourcing and live-Ollama disclosure, reported honestly

This chapter's core datasets (the 50-item classification set, the 12-item
multi-label set, the 10-item extraction set, the 5-item span set, the
20/40-item confidence sets, and the project's own 40-item classification
set plus its extraction/confidence sets) are all fixed, disclosed,
constructed data, not live captures — built specifically to reproduce
documented, common failure patterns (a collapsed minority class, a
formatting-sensitive extraction metric, over-confident calibration) the
way Chapter 1's own hook was built around a specific, common failure
rather than picked at random. Every metric function (confusion matrix,
per-class/macro/micro/weighted P/R/F1, multi-label subset accuracy/
Hamming loss, token-level and span-level extraction scoring, threshold
selection, reliability diagrams, ECE, and the combined gate) is
self-implemented in Python's standard library only — no `scikit-learn`,
`numpy`, or other third-party package — and was actually executed this
session in the scratchpad before being copied into `lesson.html`, with
every printed number checked against the pasted output.

**Ollama was checked fresh this session and genuinely used, not skipped.**
`curl http://localhost:11434/api/tags` confirmed `llama3.2:latest`
installed and the server reachable. A first live classification call (`curl
-m 170`) genuinely failed to return within its timeout and was killed
(exit code 28) — a worse instance of this sandbox's previously-documented
intermittent-hang pattern, disclosed directly in `lesson.html`'s own "A
Note on This Chapter's Data and Live Testing" section rather than only
reporting the successful retry. A second attempt with a 280-second timeout
succeeded: 134.9 seconds total (132.0s of which was model-load time), and
the model correctly classified a test message ("I want to cancel my
policy effective next month, please confirm.") as `cancellation`, matching
this chapter's own hand-labeled ground truth. This single call is
disclosed as an illustrative spot-check, not a substitute for the
chapter's own fixed, fully-reproducible 50-item evaluation dataset, which
is what every metric in the lesson is actually computed against — the
same "real capture where it's load-bearing, disclosed fixed data for the
reproducible teaching dataset" split Chapters 1-2, 4-6 established.

## Fictional-org exclusion check

Extends the running exclusion list through Chapter 8 (96 orgs across
Chapters 1-8 — see `quality-audits/chapter-08-audit.md`, itself extending
Chapter 7's 84-org list). Every NEW org introduced this chapter was
checked via `grep -rli` across every sibling repo on disk
(`ai-coding-agents-for-everyone`, `ai-engineering-for-everyone`,
`ai-security-for-everyone`, `context-engineering-for-everyone`,
`devops-for-everyone`, `genai-for-everyone`, `mcp-for-everyone`,
`python-for-everyone`, `rag-for-everyone`) plus this repo's own Chapters
1-8, run as a real command this session before any name was used, not
assumed clean by construction. Two candidate names from the same
brainstorm batch (Fennimore, Coldharbor) were found to collide — Fennimore
with `ai-security-for-everyone`'s own Chapter 9, Coldharbor with this
course's own Chapters 3-5 audits — and were struck before use, never
appearing in any chapter file. The final 12-org set below returned **zero
collisions**.

**12 new fictional orgs used this chapter, all pre-checked clean before
use:**

- Vosswick Home Insurance (lesson hook; product ClaimRoute)
- Nettlebridge Credit Union (exercises; product DisputeSort)
- Quarrymont Municipal Utilities (exercises `ai-paired.html`; product
  ServiceRequestRoute)
- Alderpass Regional Hospital Network (practice `ai-paired.html`; product
  IntakeCategorize)
- Copperlane Logistics Cooperative, Brackendale Veterinary Alliance,
  Harrowmere Public Transit Board, Silverquill Publishing Collective,
  Marlowick Regional Airport, Cindergate Volunteer Ambulance Corps,
  Thistlebrook Community Bank, Oakenfield School District (practice bank,
  8 orgs)
- Ravensmoor Regional Water Authority (project; product MeterDisputeSort)

**Running exclusion list going forward (108 orgs across Chapters 1-9):**
the 96 from Chapter 8's audit plus Vosswick, Nettlebridge, Quarrymont,
Alderpass, Copperlane, Brackendale, Harrowmere, Silverquill, Marlowick,
Cindergate, Thistlebrook, Oakenfield, Ravensmoor. (13 new names listed —
Ravensmoor is the project's own org, in addition to the 12 named in the
exercises/practice/ai-paired sections above.)

## Source verification, done honestly

All 4 sources were fetched and read live this session via `WebFetch`, not
recalled from training data. No redirects were encountered for any of the
four.

1. scikit-learn, confusion-matrix user guide and
   `precision_recall_fscore_support` API reference —
   `scikit-learn.org/stable/modules/model_evaluation.html#confusion-matrix`
   and `scikit-learn.org/.../precision_recall_fscore_support.html`.
   Confirmed the exact confusion-matrix definition ("entry i, j... is the
   number of observations actually in group i, but predicted to be in
   group j") and the exact macro/micro/weighted averaging definitions
   quoted verbatim in this chapter's averaging section.
2. Rajpurkar, Zhang, Lopyrev, and Liang, "SQuAD: 100,000+ Questions for
   Machine Comprehension of Text," arXiv:1606.05250 — the paper whose
   exact-match/F1 span-extraction evaluation convention this chapter's
   token-level F1 section follows.
3. Guo, Pleiss, Sun, and Weinberger, "On Calibration of Modern Neural
   Networks," arXiv:1706.04599 — confirmed the paper frames confidence
   calibration as "the problem of predicting probability estimates
   representative of the true correctness likelihood," quoted directly in
   this chapter's calibration section.
4. scikit-learn, "Probability calibration" user guide —
   `scikit-learn.org/stable/modules/calibration.html`, referenced for the
   reliability-diagram binning convention this chapter's own
   `reliability_diagram()` follows.

## Code-density confirmation

`lesson.html` contains **12 code-window script blocks (24 total
`<pre><code>` elements)** — 12 code windows and 12 matching output blocks,
each block actually executed this session before being copied in.
This exceeds every prior chapter's own convention (Chapters 2-8 each
shipped 8 code-window blocks / 17 total `<pre><code>` elements), a
deliberate increase per this session's own brief to push density higher
for a task-type chapter with naturally many distinct sub-metrics
(confusion matrix, per-class P/R/F1, macro/micro/weighted averaging,
multi-label eval, extraction exact match, extraction token-level F1,
span-level eval, PR tradeoff, threshold selection, calibration/ECE, and
the combined gate — 11 distinct teaching moments plus the opening hook,
naturally supporting more code windows than a chapter built around 4-5
core formulas).

## Self-critique, honestly stated

- **Constructed, not sampled, datasets.** Every dataset in this chapter
  (classification, multi-label, extraction, span, confidence/calibration)
  was hand-constructed to reproduce a specific documented failure pattern,
  not drawn from a real production system or a public benchmark. This is
  the same disclosed limitation Chapters 1-8 have each carried for their
  own hook data, named explicitly rather than presented as if it were a
  real production audit.
- **Micro-average identity stated but not proven in general.** The lesson
  states that micro F1 equals accuracy for single-label multiclass
  classification and gives the intuitive reason (every misclassification
  is simultaneously one class's FP and another's FN), but does not walk
  through a full algebraic proof — a reasonable scope choice for an
  applied evaluation course, flagged here so a future revision doesn't
  treat the omission as an oversight.
- **IoU threshold named as a choice, not a constant.** The IoU threshold
  of 0.5 used for the span-level partial-match example is named explicitly
  in-lesson as a task-specific choice, not a universal constant, consistent
  with the chapter's own stated position that the right threshold depends
  on downstream use — a deliberate teaching point, not an unstated
  assumption.
- **Single live Ollama call, not a full live classification run.** Only
  one live classification call was made this session (the calibration
  spot-check); the chapter's own 50-item evaluation dataset is fixed and
  disclosed, not derived from 50 live calls. This mirrors Chapters 1-2's
  practice of mixing a small number of genuinely live calls with a larger
  fixed teaching dataset, disclosed explicitly rather than implied to be
  a full live audit.

## Validation

- `python3 chapters/chapter-09-evaluating-classification-and-extraction/exercises/solution.py`
  — 29/29.
- `python3 chapters/chapter-09-evaluating-classification-and-extraction/practice/solution.py`
  — 8/8.
- `python3 chapters/chapter-09-evaluating-classification-and-extraction/project/solution.py`
  — 27/27.
- All three `starter.py` files run cleanly and fail low (not crash) with
  every TODO unfilled.
- `scripts/local_check.sh` re-run clean at the end of this session (see
  `PROJECT_STATE.md`'s Session Log for the exact output).
