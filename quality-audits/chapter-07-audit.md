# Chapter 7 Quality Audit — Sample Size, Variance, and Confidence Intervals

Chapter 7, "Sample Size, Variance, and Confidence Intervals," opens Module
4 (Statistical Rigor for Evaluation), shifting the course from "is this
judge trustworthy?" (Module 3) to "is this measured NUMBER trustworthy?"
This audit records the project-timing decision, the honest data-sourcing
disclosure (simulated data, not a live Ollama capture, and why), the
fictional-org exclusion check, source verification, a self-critique, and
the code-density confirmation.

## Project-timing decision

Per `docs/curriculum/CURRICULUM_MAP.md`'s own project ladder, the L3
Independent project ("run a statistically rigorous comparison — sample
size, confidence interval, AND significance test — of two prompt/model
candidates") ships after Chapter 8, not Chapter 7: a significance test
comparing two candidates is Chapter 8's own subject, and shipping the L3
project now would require content this chapter deliberately does not
cover (comparing two systems, only describing the uncertainty in one
measured number). **Decision: Chapter 7 ships no standalone project**,
matching the pattern of Chapters 3 and 5, which also shipped no project
in their own chapters for module-structural reasons specific to each.
This is stated explicitly in-lesson as well (the "Why This Chapter"
section names Chapter 8 as the comparison chapter and says this chapter
does not cover it).

## Data-sourcing disclosure, reported honestly

This chapter's subject — the statistics of an eval score — does not
require a live model call to teach honestly: sampling noise is exactly as
real and exactly as teachable on realistic simulated judge scores as on
live ones. Per the brief's own explicit permission ("Live Ollama is NOT
strictly required for this chapter's live-code requirement"), this
session made a deliberate decision **not** to spend a live Ollama call,
rather than treating that decision as a shortfall to apologize for:

- Ollama was still checked fresh this session, consistent with this
  course's standing discipline of never assuming a prior session's result
  generalizes: `curl http://localhost:11434/api/tags` responded
  immediately and confirmed `llama3.2:latest` installed and the server
  reachable.
- Given this course's own documented Ollama reliability history (three
  straight failures in Chapter 3's own session; a fail-then-succeed flip
  within Chapter 4's own session; successes at 156.1s, 109.7s, and slower
  in Chapters 5-6), and given that a live capture would only have sourced
  ONE realistic score distribution with no teaching content a
  well-constructed simulated distribution couldn't provide equally well,
  spending session time and risk on a live capture for a statistics
  chapter was judged not worth it. This judgment call is disclosed
  plainly in-lesson (see `lesson.html`'s own "A Note on This Chapter's
  Data" section) rather than left implicit.
- Every number in the lesson comes from **fixed or simulated data,
  explicitly labeled as such**, generated with Python's standard library
  only (`math` and `random`, no third-party statistics package — matching
  this course's existing zero-dependency convention from Chapters 2-6,
  where `pearson_r`, `cohens_kappa`, and similar formulas are always
  self-implemented rather than imported from `numpy`/`scipy`). Every
  random draw uses a disclosed, fixed seed (`random.seed(42)` for the
  population-recheck reveal, `random.Random(2026)` for the bootstrap
  resamples) so any reader can reproduce every number in the lesson
  exactly.
- No model output anywhere in this chapter is presented as if it were
  live-captured. This is a plain, non-hedged statement: nothing in this
  chapter is fabricated live data.

## Honest self-critique

- **No live Ollama capture this chapter**, by deliberate choice rather
  than failure — disclosed above and in-lesson rather than silently
  omitted. A future chapter with content that specifically benefits from
  a live score distribution (e.g. a task-type evaluation chapter in
  Module 5) should still make its own fresh judgment call rather than
  treating this chapter's choice as a precedent to skip Ollama checks
  generally.
- **The t-distribution critical values used in `mean_ci.py` and
  `eval_confidence_report()` are a small hardcoded table** (`T_TABLE_95`,
  five entries) rather than a general t-distribution quantile function —
  a deliberate scope decision (implementing a full inverse-t-CDF from
  scratch is out of proportion to this chapter's teaching goal), disclosed
  via the code's own fallback to `z` for any untabled degrees of freedom.
  A production system would use a proper statistics library's t-quantile
  function.
- **The percentile bootstrap's known weakness near a boundary is
  demonstrated, not hidden**: the pass-rate bootstrap CI in this chapter's
  own worked example pins to 1.000 with only 22/25 passes. This is
  reported as a real limitation of the method on this specific data,
  matching the course's standing practice of reporting a null or
  unflattering result honestly rather than picking a rosier example.
- **The proportion sample-size formula uses the OBSERVED p_hat as its own
  input** (`proportion_min_n(p_hat, delta)`), which is standard practice
  but means the "required n" is itself an estimate that would change if
  the true p differs materially from p_hat — the lesson's own walkthrough
  table names this as a floor, not a certainty, and the exercises'
  ai-paired critique (Flaw 2) makes the same point explicit for learners.
- **The population-recheck "reveal" (n=400, true rate 0.78) is simulated,
  not a real production recheck** — disclosed plainly, and its narrative
  role (closing the hook's open loop) is honest about being a teaching
  device, not a claim that this specific recheck happened at a real
  organization.

## Fictional-org exclusion check

Extends Chapter 6's running 72-org list (see
`quality-audits/chapter-06-audit.md`). Every NEW org introduced this
chapter was checked via `grep -ril` across every sibling repo on disk
(`ai-coding-agents-for-everyone`, `ai-engineering-for-everyone`,
`ai-security-for-everyone`, `context-engineering-for-everyone`,
`devops-for-everyone`, `genai-for-everyone`, `mcp-for-everyone`,
`python-for-everyone`, `rag-for-everyone`) plus this repo's own Chapters
1-6, run as a real command this session, not assumed clean by
construction.

Two names were tried and rejected before this list was finalized because
they collided with existing sibling-repo content: **Millhaven** (collided
with `ai-engineering-for-everyone`, replaced with Cranmere), **Thistledown**
(collided with `ai-engineering-for-everyone` and
`context-engineering-for-everyone`, replaced with Wrenholt), **Aldermarsh**
(collided with this course's own Chapter 4/5, replaced with Pennlevue),
**Corrigan** (collided with `ai-engineering-for-everyone` and
`ai-security-for-everyone`, replaced with Larkmoor), **Halloway** (collided
with `ai-engineering-for-everyone`, replaced with Marrowdale), and
**Fenbrook** (an intermediate replacement attempt for Halloway that itself
collided with this course's own Chapter 4, replaced again with Marrowdale).
This is the exclusion check finding real collisions again, as every prior
chapter's audit has — the check is not a formality.

**12 new fictional orgs used this chapter, all re-checked clean after
replacement (zero collisions found in the final set):**

- Emberdale Logistics Group (lesson hook; product DelayReplyDraft)
- Briarcombe Telecom (exercises; product OutageReplyDraft)
- Cranmere Credit Union (exercises `ai-paired.html`; product
  DisputeLetterDraft)
- Wrenholt Family Services, Rookwood County Assessor's Office, Bellcastle
  Retail Bank, Graymoor Freight Exchange, Pennlevue Vocational College,
  Fennwick Veterinary Network, Larkmoor Import Brokerage, Marrowdale
  Community Radio Network (practice bank, 8 orgs)
- Sedgeport Harbor Authority (practice `ai-paired.html`; product
  BerthRequestDraft)

**Running exclusion list going forward (84 orgs across Chapters 1-7):**
the 72 from Chapter 6's audit plus Emberdale, Briarcombe, Cranmere,
Wrenholt, Rookwood, Bellcastle, Graymoor, Pennlevue, Fennwick, Larkmoor,
Marrowdale, Sedgeport.

## Source verification, done honestly

All 4 sources were fetched and read live this session (via `WebFetch`,
not recalled from training data). No redirects were encountered for any
of the four — each URL returned its content directly.

1. NIST/SEMATECH, *e-Handbook of Statistical Methods*, Section 7.2.2.2,
   "Sample sizes required" —
   itl.nist.gov/div898/handbook/prc/section2/prc222.htm. Confirmed the
   exact formula "N &ge; (1.96/&delta;)&sup2;&sigma;&sup2;" for
   "estimating a minimum sample size, N, for limiting the error in the
   estimate of the mean" — verified live against this chapter's
   `nist_min_n()` and Chapter 3's `recommended_min_n()`, which produce
   identical integers at every tested gap size.
2. NIST/SEMATECH, *e-Handbook of Statistical Methods*, Section 7.2.4.1,
   "Confidence intervals" (proportion defective) —
   itl.nist.gov/div898/handbook/prc/section2/prc241.htm. Confirmed the
   exact quotes "one advantage of this procedure is that its worth does
   not strongly depend upon the value of n and/or p" and "another
   advantage is that the lower limit cannot be negative" (re-fetched
   twice to confirm the unusual word "worth" was not a transcription
   error) — the direct source for choosing Wilson over Wald.
3. NIST/SEMATECH, *e-Handbook of Statistical Methods*, Section 1.3.3.4,
   "Bootstrap Plot" — itl.nist.gov/div898/handbook/eda/section3/eda334.htm.
   Confirmed the resampling description ("generated with replacement so
   that any data point can be sampled multiple times or not sampled at
   all," "typically between 500 and 1000" subsamples) — the direct source
   for `bootstrap_ci()`'s percentile-method implementation.
4. Blackwell, Barry, and Cohn, "Towards Reproducible LLM Evaluation:
   Quantifying Uncertainty in LLM Benchmark Scores" —
   arxiv.org/abs/2410.03492 (HTML full text at /html/2410.03492v2 read for
   the specific quotes). Confirmed "larger benchmarks with more questions
   reduce the variability of the mean score" and the recommendation to
   document "benchmark size... and the method used to quantify
   uncertainty" — the direct source for the population-recheck reveal's
   framing and for treating sample-size documentation as a real
   evaluation-engineering discipline.

## Code-density confirmation

`lesson.html` contains **8 code-window script blocks** and **17 total
`<pre><code>` elements** (8 code-windows + 8 output-blocks + 1
tools-summary diagram figure) — matching Chapters 2-6's own density bar
exactly (`python-for-everyone`-calibrated). Confirmed by
`grep -c 'class="code-window"'` (8) and `grep -oc "<pre><code>"` (17).

The eight code-window blocks: (1) hook statistical-process audit
[deterministic], (2) variance and standard error of a score
[deterministic], (3) t-based confidence interval for a mean
[deterministic], (4) Wald vs. Wilson confidence interval for a proportion
[deterministic], (5) population-recheck reveal [simulated, fixed seed],
(6) sample-size formula verified against Chapter 3 and NIST
[deterministic], (7) bootstrap percentile confidence interval
[simulated, fixed seed], (8) reusable confidence-and-sample-size gate
[deterministic].

## Code tested before writing

Every code block was actually executed this session, in the scratchpad,
before being written into the lesson. After the lesson was finalized, all
8 code-window blocks were re-extracted directly from the final
`lesson.html` file (via a script that parses out each `<pre><code>` block
and un-escapes its HTML entities) and re-run cumulatively in lesson order;
every line of output matched the pasted output blocks byte-for-byte. The
exercises and practice `solution.py` files each score a perfect total
(25/25 and 8/8 respectively); the corresponding `starter.py` files each
fail cleanly (0/25 and 0/8, no crash). `scripts/local_check.sh` was run
clean before commit.
