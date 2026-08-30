# Chapter 6 Quality Audit — Judge Bias and Failure Modes

Chapter 6, "Judge Bias and Failure Modes," closes Module 3 (LLM-as-Judge
in Depth). It continues Chapter 5's Pikeshire Regional Utilities Board /
BillReply scenario, owns the full judge-bias taxonomy and mitigation
playbook that Chapter 5's Step J5 deliberately deferred, and ships the
judge-calibration half of the L2 Assisted project as an extension of
Chapter 4's own project. This audit records the decisions made, the
honest live-testing outcome (including three null bias probes), the
first-project-extension mechanism, the fictional-org check, source
verification, and the code-density confirmation.

## Live-testing outcome, reported honestly (including the null findings)

This chapter has a genuinely load-bearing live-Ollama dependency: a bias
taxonomy is not honestly teachable without real probe output. Ollama was
re-checked fresh per this course's standing discipline (never assume a
prior session's result generalizes):

- `curl http://localhost:11434/api/tags` confirmed `llama3.2:latest`
  installed and the server reachable.
- A `/api/chat` smoke test ("Say OK") returned a real "OK" in **109.7s**
  (`real 1m49.815s`), of which `load_duration` was **103.7s** (one-time
  model load) — the same "slow load, fast generation" pattern every prior
  chapter documented, at the slow end of the range (compare Ch4 13.4s,
  Ch5 156.1s) but not a hang.
- The load-bearing bias-diagnosis capture then made **39 real live model
  calls** in one background run, total wall time **10m25s** (position 10
  calls / 167s, verbosity 16 calls / 255s, self-preference 9 calls /
  135s, leniency drift 4 calls plus session turns / 65s).
- A separate **CarePlanDraft extension capture** made 8 more live calls
  (6 for `JUDGE_SAMPLE_SCORES`, 2 for `VERBOSITY_PROBE`) in 2m11s.

**The null-and-reversed-finding decision.** Only one of the four bias
probes fired: position bias, dramatically — a **100% flip rate** across
five equal-quality paraphrase pairs, with the judge picking whichever
draft was labeled "A" on 4 of 5. The other three came back null or
reversed on this small local model:

- Verbosity: mean (padded − short) = **+0.00** under both the rubric and
  the length-blind prompt. No verbosity bias reproduced.
- Self-preference: mean (self-generated − human-style) delta = **+0.00**
  (per-item deltas 0, −1, +1). None reproduced.
- Leniency drift: the same borderline item scored **2 fresh, 1** after a
  run of three generous 5-scores — a real context effect, but in the
  *stricter* direction, opposite what "leniency" predicts.

Two honest options were available (per the standing discipline: never
invent a bias where the data shows none). Option chosen: **(a) teach the
taxonomy and mitigations, lead with the real position-bias signal, and
report the three null/reversed probes exactly as captured**, while still
demonstrating every mitigation in code. This was chosen over refining and
re-running the coarse probes because the null results are themselves
pedagogically valuable and true: (1) verbosity/self-preference bias is
*documented* as heterogeneous across model families (cited source 2), so
a clean probe on one small model is consistent with the literature, not a
contradiction; (2) the verbosity null is *explained* by the
content-anchored rubric — a correct reply hits the score ceiling
regardless of length, which is the verbosity mitigation working
structurally, a stronger teaching point than a manufactured gotcha; and
(3) the leniency-drift result is reported in its actual (stricter)
direction, with the direction-independent lesson (session context
contaminates scores) drawn from it. No probe was re-run to manufacture a
signal, and no model output anywhere in the chapter is invented — every
score, winner, and delta is copied byte-for-byte from the captured runs.
The one mitigation not runnable here — a *different* judge model for
self-preference — is disclosed in-lesson as specified-but-not-run, because
this course's zero-cost policy runs a single local model as both drafter
and judge.

The deterministic code blocks (hook audit, position-bias mitigation,
combined bias gate, reusable diagnostic) were each executed this session
and their output pasted byte-for-byte as well.

## Project-extension mechanism (first extension in this course's history)

Chapter 6 is the first chapter in this course to extend an earlier
chapter's project, so the mechanism was decided deliberately and is
documented here and in
`chapters/chapter-04-.../project/chapter6-extension/README.md`.

**Decision: a sibling `chapter6-extension/` directory inside Chapter 4's
`project/`, not edits to Chapter 4's own project files.** Chapter 4's
`project/` (`README.md`, `RUBRIC.md`, `starter.py`, `solution.py`,
`index.html`) is a complete, previously shipped, gradeable artifact scoped
only to the composition-audit-plus-kappa work. Editing those files to add
judge-calibration scope would (a) silently change what a learner who
already completed Chapter 4's project sees, and (b) conflate two chapters'
grading criteria in one scoring harness. The extension instead:

- imports the exact same fixed data (`TAXONOMY`, `GOLDEN_SET_COMPOSITION`,
  `RATER_A`, `RATER_B`, `IDS`, `CATEGORIES`, and a derived `HUMAN_GOLD`)
  by literal copy, keeping the directory self-contained and runnable in
  isolation like every other `starter.py` in this course — so the numbers
  are provably the same data (kappa = 0.575 carried forward), not a fresh
  re-invention;
- ships its own `starter.py`, `solution.py`, `README.md`, `RUBRIC.md`,
  and `index.html`, scoped only to J3 judge validation and bias
  mitigation;
- is linked from Chapter 4's project page (a new "Continues in Chapter 6"
  box) and from Chapter 6's own lesson, so a learner reaches it from
  either direction.

This sibling-directory pattern is the one future chapters should follow
if they ever extend an earlier project again. `solution.py` scores a
perfect 10/10 (judge-vs-human Pearson r = 0.773 on the 6-item sample,
computed live; verbosity verdict "no"; all four bias→mitigation mappings
correct; readiness memo a full 4/4 structural pass). `starter.py` fails
cleanly at 0/10.

## Honest self-critique

- **Three of four biases did not reproduce on this model.** Mitigated by
  the disclosure above; the chapter is explicit that null probes are
  results, not failures, and explains why each came back clean. A larger
  or hosted judge would likely surface verbosity and self-preference
  effects the literature documents; this is named, not hidden.
- **Self-preference mitigation is not runnable** under the single-model,
  zero-cost policy. Disclosed in-lesson, in the extension, and in the
  interview questions rather than skipped.
- **The position-bias probe is small (5 pairs / 10 calls).** The effect
  is so extreme (100% flip) that the conclusion is robust, but a
  production check would use more pairs; the reusable diagnostic
  (`diagnose_position_bias`) is written to scale to any N.
- **The leniency-drift probe is a single borderline item.** It
  demonstrates the phenomenon and the stateless mitigation, but is not a
  sized measurement of drift magnitude; the interview questions name
  scaling it as the follow-up.
- **Bias-gate "PASS" is a process pass, not a bias-free certificate.**
  The lesson states this explicitly: it means every category was probed
  and has a mitigation in place (closing Chapter 5's J5), not that the
  judge is flawless.

## Fictional-org exclusion check

Extends Chapter 5's running 61-org list (see
`quality-audits/chapter-05-audit.md`). Every NEW org introduced this
chapter was checked via `grep -ril` across every sibling repo on disk
(`ai-engineering-for-everyone`, `ai-security-for-everyone`,
`context-engineering-for-everyone`, `mcp-for-everyone`,
`ai-coding-agents-for-everyone`, `rag-for-everyone`, `python-for-everyone`,
and the rest of `/home/dell/projects/*-for-everyone/`) plus this repo's
own Chapters 1-5.

- **Lesson hook reuses Pikeshire Regional Utilities Board / BillReply** —
  deliberate continuity from Chapter 5, not a new org.
- **Project extension reuses Yewbridge Regional Health Network /
  CarePlanDraft** — deliberate continuity from Chapter 4, not a new org.
- **11 new fictional orgs used this chapter, all checked clean (zero
  collisions found):**
  - Duncove Legal Services (exercises; product SettlementDraft)
  - Ashfen Retail Group (exercises `ai-paired.html`; product ReturnReply)
  - Corriemuir Insurance Trust, Brindlewell School District, Thistlemere
    Housing Cooperative, Oakcroft Municipal Transit, Galewick Regional
    Hospital, Sorrelford County Library System, Highmoor Senior Care
    Network, Cindercreek Water Utility (practice bank, 8 orgs)
  - Woldale Community College (practice `ai-paired.html`; product
    AidLetterReview)

**Zero collisions found this chapter.** Running exclusion list going
forward (72 orgs across Chapters 1-6): the 61 from Chapter 5's audit plus
Duncove, Ashfen, Corriemuir, Brindlewell, Thistlemere, Oakcroft, Galewick,
Sorrelford, Highmoor, Cindercreek, Woldale.

## Source verification, done honestly

All 4 sources were fetched and read live this session (not recalled from
training data, not trusted from a prior chapter's fetch). No redirects
were encountered this session.

1. Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"
   — arxiv.org/abs/2306.05685 (HTML full text at /html/2306.05685v4 read
   for the specific quotes). Confirmed title/authors; source for the
   position-bias definition and the swap-to-tie mitigation, plus the
   verbosity- and self-enhancement-bias definitions. (Also cited in
   Chapter 1; re-verified live here, per standing discipline.)
2. Anonymous, "Judging the Judges: A Systematic Evaluation of Bias
   Mitigation Strategies in LLM-as-a-Judge Pipelines" —
   arxiv.org/html/2604.23178. Confirmed; source for verbosity-bias
   heterogeneity across model families and the position-swap caveat on
   adversarial benchmarks. (Also cited in Chapter 5; re-verified.)
3. Anonymous, "Self-Preference Bias in LLM-as-a-Judge" —
   arxiv.org/abs/2410.21819. Confirmed; source for the perplexity-based
   framing of self-preference bias. (Also cited in Chapter 5; re-verified.)
4. Anonymous, "Reliability without Validity: ... Agreement, Consistency,
   and Bias" — arxiv.org/html/2606.19544v1. Confirmed; source for the
   consistency-bias paradox ("the most reproducible judges are among the
   least valid"). (Also cited in Chapter 5; re-verified.)

## Code-density confirmation

`lesson.html` contains **8 code-window script blocks** and **17 total
`<pre><code>` elements** (8 code-windows + 8 output-blocks + 1 taxonomy
diagram figure) — matching Chapters 2-5's own density bar exactly
(`python-for-everyone`-calibrated). Confirmed by
`grep -c 'class="code-window"'` (8) and `grep -oc "<pre><code>"` (17).

The eight code-window blocks: (1) hook bias-process audit
[deterministic], (2) position-bias probe [10 live calls], (3)
position-bias mitigation [deterministic on captured data], (4)
verbosity-bias probe [16 live calls], (5) self-preference probe [9 live
calls], (6) leniency-drift probe [live], (7) combined bias-mitigation
gate [deterministic], (8) reusable position-bias diagnostic
[deterministic].

## Code tested before writing

Every code block was run for real this session before being written into
the lesson (live blocks captured in one background run; deterministic
blocks executed standalone), with output matching byte-for-byte aside
from cosmetic column alignment. The exercises, practice, and extension
`solution.py` files each score perfectly; the corresponding `starter.py`
files each fail cleanly at 0/N. `scripts/local_check.sh` was run clean
before commit.
