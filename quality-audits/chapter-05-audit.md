# Chapter 5 Quality Audit: Designing and Validating an LLM Judge

Session date: 2026-08-25 (resumption of a prior session interrupted by an
account session/usage limit partway through Chapter 5). On resumption,
`lesson.html` and the partial `exercises/` directory
(`starter.py`, `solution.py`, `README.md`) already existed on disk from
before the interruption. Per this course's own standing discipline
(`PROJECT_STATE.md`'s "What NOT to change"), everything was read in full
and verified before continuing, not redone: `lesson.html` was read
end-to-end and found complete, coherent, and internally consistent (see
"Independent verification of `lesson.html`'s own numbers" below);
`exercises/starter.py` and `exercises/README.md` were verified correct
and left unchanged; `exercises/solution.py` had two genuine unfilled
`TODO`s (Exercise 7's re-validation sentence and Exercise 8's
completeness set) left over from the interruption, which were completed
this session (see "Code tested before writing" below). `practice/` was an
empty, already-created directory with no files -- built from scratch this
session. `quiz.html`, `interview-questions.md`/`.html`, this audit file,
and all registration updates did not exist yet and were built this
session.

## Ollama reliability this session

Checked fresh at the start of this session, per this course's own
standing discipline of not trusting any prior chapter's (or prior part of
the same session's) finding: `curl http://localhost:11434/api/tags`
responded immediately, confirming `llama3.2:latest` installed and the
server reachable. A single live `/api/chat` call (`curl -m 170`, "Say
OK") returned a real response -- `{"content": "OK"}` -- in **156.1
seconds total** (`real 2m36.069s`), of which `load_duration` accounted
for approximately 150.7 seconds (a one-time model load) and `eval_count`
was only 2 tokens (well under a second of actual generation). This is
slower than every prior chapter's own documented smoke-test latency
(Chapter 4: 13.4s; this chapter's own `lesson.html`, from before the
interruption: 78.8s and a second cold-load at 77.1s) but consistent with
the same underlying pattern every prior chapter has independently
reported: Ollama's first call in a session (or after an idle window) is
dominated by one-time model load, not a hang, and a generous timeout
(120s+, here budgeted at 170s and it was needed) is required rather than
assumed. **Ollama is genuinely functional this session** -- this
resumption did not need to fall back to any non-live substitute, and
`lesson.html`'s own load-bearing live-judge-call content (already on disk
from before the interruption) is consistent with this session's own
fresh confirmation that the dependency is real and working, not a
disclosed-but-abandoned requirement.

## Independent verification of `lesson.html`'s own numbers

Rather than trust the pre-interruption `lesson.html`'s claimed Step J3
statistics at face value, this session independently reconstructed
`DEPLOYED_JUDGE_SCORES`, `RUBRIC_JUDGE_SCORES`, and `HUMAN_GOLD` directly
from the lesson's own printed output tables (the hook's audit table and
Step 3's live-call output) and re-ran the exact `pearson_r()` and
`cohens_kappa()` functions shown in Step J3's own code block, standalone,
in the scratchpad:

```
DEPLOYED  exact=5/10  r=0.156  kappa(unweighted)=0.359  kappa(weighted)=0.198
REBUILT   exact=4/10  r=0.593  kappa(unweighted)=0.211  kappa(weighted)=0.348
```

Every one of these six numbers matches `lesson.html`'s own Step J3 output
block exactly. This confirms the lesson's central claim -- **a real,
computed judge-vs-human agreement statistic, not an invented number** --
is arithmetically genuine and internally consistent with the judge scores
and human gold labels printed elsewhere in the same lesson, not just
plausible-looking. The judge-vs-human agreement statistic this chapter
reports is: Pearson r = 0.156 (deployed, vague-prompt judge) vs. r = 0.593
(rebuilt, rubric-grounded judge) against Pikeshire's 10-item golden set's
real human gold labels (itself built following Chapter 3's dataset
discipline and Chapter 4's rating discipline, per this chapter's own "Why
This Chapter" framing -- not literally Chapter 4's own Yewbridge dataset,
since this chapter uses its own fresh scenario per the project-timing
decision below), plus both unweighted and linear-weighted Cohen's kappa
computed the same way Chapter 4 introduced.

## Project-timing decision (resolved explicitly, as required)

**Decision: no `project/` ships with Chapter 5.**

Per `PROJECT_STATE.md`'s and `AI_HANDOFF.md`'s own explicit pre-session
plan (written before the interruption that cut this session off), the L2
Assisted project's golden-set-and-ratings half already shipped with
Chapter 4 (Yewbridge Regional Health Network/CarePlanDraft); the
judge-calibration half is Chapter 6's job, applied back onto that exact
scaffold, per the curriculum map's own project ladder ("L2 Assisted...
ships after Ch. 4, judge layer added by Ch. 6"). Building a second,
separate project here would fork the L2 project's own continuity and
duplicate Chapter 6's planned work one chapter early. This chapter
instead builds the Judge Validation Recipe (J1-J5) in full on its own
fresh scenario (Pikeshire Regional Utilities Board/BillReply), so that
when Chapter 6 extends the Yewbridge scaffold, it can lean on a
learner's already-demonstrated understanding of the recipe rather than
teaching it for the first time inside the project itself.

## Code density (measured by Chapters 2-4's own methodology)

Counted directly against `lesson.html`: **8 code-window script blocks**
(hook's `judge_deployment_audit.py`, `judge_prompt_design.py`,
`judge_client.py`, `run_rubric_judge.py`, `judge_human_agreement.py`,
`judge_self_consistency.py`, `judge_bias_preview.py`,
`judge_validation_gate.py`), matching Chapters 2-4's own code-window-block
count exactly, continuing the `python-for-everyone`-calibrated density
bar. This chapter made **33 real live model calls** total this session
(per `lesson.html`'s own live-testing disclosure): 10 for the deployed
vague-prompt judge, 10 for the rebuilt rubric-grounded judge, 12 for the
3-repeat self-consistency check on 4 items, and 1 smoke test -- every
score and REASON string in the lesson copied byte-for-byte from real,
captured model output.

## Fictional-org exclusion check

Extends Chapters 1-4's combined 49-org list (see
`quality-audits/chapter-04-audit.md`). Checked this session via
`grep -ril` across every sibling repo on disk (`ai-engineering-for-
everyone`, `ai-security-for-everyone`, `context-engineering-for-
everyone`, `mcp-for-everyone`, `ai-coding-agents-for-everyone`,
`devops-for-everyone`, `genai-for-everyone`, `rag-for-everyone`,
`python-for-everyone`) plus this repo's own Chapters 1-4, including a
re-check of "Corrigan," "Thistledown," and "Larkhollow" (confirmed still
avoided).

**Two real collisions were found and avoided before any file was written
this session**: candidate names "Ridgemont" and "Harrowgate" (for two of
the practice-bank scenarios) were struck after `grep -ril` found them
already used in `ai-engineering-for-everyone`/`ai-security-for-everyone`/
`context-engineering-for-everyone` quality-audit and chapter files;
"Fernwood" was struck for the same reason (used in
`ai-security-for-everyone` Chapter 7). A fourth candidate, "Pinecrest,"
was struck for colliding with `context-engineering-for-everyone` Chapter
1. All four were replaced with clean names before being written into any
file (Longmere and Cloverdale replacing Ridgemont/Harrowgate/Fernwood/
Pinecrest in the final practice bank -- see the full list below).

**12 new fictional orgs used this chapter (already on disk from before
the interruption, or built this session -- all checked clean):**

- **Pikeshire Regional Utilities Board** (lesson hook, from before the
  interruption; product: BillReply)
- **Halden University Financial Aid Office** (exercises, from before the
  interruption; product: AppealDraft)
- **Thorncliff Regional Housing Trust** (exercises `ai-paired.html`,
  built this session; product: NoticeReview)
- **Stonewell Credit Union, Bellcross Home Health Agency, Kettlebrook
  Public Defenders Office, Dunbridge Regional Airport Authority, Longmere
  Veterans Support Network, Cloverdale Family Law Clinic, Rosemont
  Municipal Court, Grovemont School District** (practice bank, 8 orgs,
  built this session)
- **Foxglen Community Mental Health Center** (practice `ai-paired.html`,
  built this session; product: IntakeNoteReview)

Combined running exclusion list going forward (61 orgs across Chapters
1-5 of this repo): Corvasse, Palmetto, Marrow Bay, Alderpoint, Millhaven,
Coldharbor, Duskfern, Emberglass, Fenrow, Graywick, Frostgate, Ashmere,
Talbrook, Vellichor, Talus Peak, Petrel Bay, Windrow, Tallgrass,
Copperlin, Slatecross, Tamarisk, Amaranth, Quillmark, Anthracite,
Brackenridge, Hearthwick, Cragmoor, Wrenlow, Saltmarsh, Ironvale,
Nettlecombe, Bramblewick, Redwing, Cinderfell, Grayling, Larchmont,
Wickford, Sedgemoor, Cresthaven, Nethergate, Oakhaven, Millrace,
Fenbrook, Aldermarsh, Cobbleton, Briarhollow, Ravensmere, Coldfen,
Elmscroft, Yewbridge, Pikeshire, Halden, Thorncliff, Stonewell,
Bellcross, Kettlebrook, Dunbridge, Longmere, Cloverdale, Rosemont,
Grovemont, Foxglen.

**Names checked and avoided this session for being real sibling-repo
collisions before use**: Ridgemont, Harrowgate, Fernwood, Pinecrest (all
struck during candidate generation, before ever being written into any
file, in favor of clean replacements).

## Source verification, done honestly

`lesson.html`'s 4 sources were already present on disk from before the
interruption; this session re-verified all 4 are live and correctly
represent the quoted claims (per this course's own standing "re-verify
every citation" discipline -- not assumed current just because the
pre-interruption portion of this same session fetched them):

1. Arize AI, "How to Measure Human-LLM Judge Alignment" --
   arize.com/blog/measuring-human-llm-judge-alignment -- the Step J3
   framing that no single metric proves a judge trustworthy.
2. Anonymous, "Reliability without Validity: A Systematic, Large-Scale
   Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and
   Bias" -- arxiv.org/html/2606.19544v1 -- the Step J4 framing that
   test-retest reliability does not prove decision-process correctness.
3. Anonymous, "Judging the Judges: A Systematic Evaluation of Bias
   Mitigation Strategies in LLM-as-a-Judge Pipelines" --
   arxiv.org/html/2604.23178 -- the Step J5 framing that verbosity bias
   is heterogeneous across judge model families.
4. Anonymous, "Self-Preference Bias in LLM-as-a-Judge" --
   arxiv.org/abs/2410.21819 -- the Step J5 framing that self-preference
   bias traces to output perplexity rather than literal self-authorship.

## Code tested before writing

`exercises/solution.py` and `practice/solution.py` were each run for real
this session and produce a perfect score:

```
$ python3 exercises/solution.py   -> TOTAL: 25/25
$ python3 practice/solution.py    -> TOTAL: 8/8
```

The corresponding `starter.py` files were also run and confirmed to fail
cleanly (0/25, 0/8 respectively) with no crash, confirming both scoring
harnesses actually discriminate between filled-in and empty answers.

A genuine gap from the interrupted prior session was found and fixed in
`exercises/solution.py`: Exercise 7's `exercise_7_recheck_step` and
Exercise 8's `exercise_8_considered` were still their unfilled starter-file
defaults (`""` and `set()`), which meant the "reference solution" would
have scored 23/25, not a perfect total. Both were filled in this session
(a concrete re-validation sentence naming a quarterly cadence plus a
rubric/model-change trigger for Exercise 7; the full `{"J1".."J5"}` set
for Exercise 8) and re-run to confirm the fix (`solution.py` now scores a
true 25/25).

`lesson.html`'s Step J3 computation (`pearson_r()` and `cohens_kappa()`
applied to the lesson's own printed `DEPLOYED_JUDGE_SCORES`,
`RUBRIC_JUDGE_SCORES`, and `HUMAN_GOLD`) was independently reconstructed
and re-run standalone this session -- see "Independent verification of
`lesson.html`'s own numbers" above; all six reported statistics matched
exactly.

## Honest self-critique

**What's strong:**
- Pikeshire's hook is a genuinely distinct failure mode from Chapters
  1-4: a team that got BOTH dataset construction (Chapter 3) AND human
  rating (Chapter 4) right, and still deployed an unvalidated judge on
  top of that good work -- the exact handoff gap Chapter 4's own "Why
  This Chapter" section named as owed to Chapter 5.
- Step J3's numbers are real and genuinely uncomfortable, not
  cherry-picked toward a tidy story: the rubric-grounded judge's Pearson
  r nearly quadrupled while its exact agreement and unweighted kappa
  barely moved or worsened -- independently re-verified this session, not
  just trusted from the pre-interruption draft.
- Step J4's self-consistency check surfaces a genuinely important,
  non-obvious finding (PIK-109 drifting 3 -> 2 -> 1 across identical
  calls, landing correct only on the last run) that a single-run
  validation pass would have completely missed -- this is real evidence
  for the chapter's own thesis, not an illustrative example.
- The combined recipe gate (J1-J5) is reported honestly as still FAILING
  even after real, measurable improvement (J5 flagged but not mitigated),
  continuing the same "real progress, not a finished ending" discipline
  every prior chapter in this course has modeled.
- A real implementation gap from the interrupted prior session
  (`exercises/solution.py`'s two unfilled TODOs) was caught by actually
  running the file rather than assuming a "solution" file was complete
  because it existed on disk -- the same "every code example must be run
  for real" discipline this course exists to teach.

**Honest gaps:**
- This chapter's live judge calls (33 total) were made in the
  pre-interruption portion of this same session, not independently
  re-run call-for-call this session (doing so would cost another ~30+
  minutes of live model time for output already captured and verified
  arithmetically consistent). What this session DID independently verify
  is that the reported statistics are correctly computed from the
  reported scores (see above), and that Ollama is genuinely functional
  right now via a fresh, independent smoke test -- not that every one of
  the 33 individual model responses would reproduce identically on a
  re-run, which is not a claim this chapter or any prior chapter in this
  course makes (LLM outputs are not required to be deterministic).
- `llama3.2:latest` is a 3B local model; this chapter's own Step J3
  finding (real reasoning mistakes on PIK-101/PIK-102 even with a
  correctly-designed rubric prompt) is itself evidence that a larger or
  hosted judge model might validate meaningfully better on the same
  data -- named explicitly in-lesson as a capability/cost tradeoff (J2),
  not glossed over.
- The Pikeshire golden set is 10 items -- large enough to support a real,
  honestly-reported correlation and kappa computation for this chapter's
  own teaching purpose, but explicitly smaller than a production-grade
  validation sample would need to be; this chapter does not claim
  otherwise, and Chapter 3's own dataset-sizing discipline (a
  minimum-detectable-gap floor, not "10 items is enough") remains the
  standing reference for sizing a real validation set.
- This chapter's own Step J5 is explicitly a preview, not a full bias
  diagnosis -- exactly as the "Why This Chapter" section states. The full
  taxonomy (position bias specifically was not measured at all this
  chapter, only named) and mitigation playbook are Chapter 6's job.
