# Chapter 8 Quality Audit — Significance Testing for Model and Prompt Comparison

Chapter 8, "Significance Testing for Model and Prompt Comparison," closes
Module 4 (Statistical Rigor for Evaluation). Chapter 7 built the toolkit
for describing the uncertainty in ONE measured eval score (variance,
standard error, confidence intervals, sample-size sizing, bootstrap CIs);
Chapter 8 answers the next question — given two scores, Prompt A vs. Prompt
B or Model X vs. Model Y, is the difference real or plausibly sampling
noise? This audit records the project-timing decision, the honest
data-sourcing disclosure (simulated fixed-seed data, not a live Ollama
capture, and why), the fictional-org exclusion check, source verification,
a self-critique, and the code-density confirmation.

## Project-timing decision

Per `docs/curriculum/CURRICULUM_MAP.md`'s project ladder, the L3
Independent project ("a statistically rigorous comparison of two
prompt/model candidates across multiple task types") is unlocked by this
chapter — it needs Chapter 8's significance-testing half alongside Chapter
7's sample-size and confidence-interval half, which is why every prior
chapter's audit named it as shipping "after Chapter 8." **Decision:
Chapter 8 ships no standalone project in its own directory; the L3
Independent project is deferred to a dedicated follow-up session.** The
`project/` directory is intentionally left empty (`.gitkeep` only). The
reasoning: the L3 project is a substantial multi-task-type deliverable
whose quality bar is a full worked comparison across several task types,
and it now composes material from two chapters (7 and 8) rather than
belonging to Chapter 8 alone — it is better built as its own focused unit
than appended to this chapter's build. This matches the pattern of
Chapters 3, 5, and 7, each of which shipped no standalone project for
module-structural reasons specific to each. **The L3 project is now fully
unblocked and is the recommended near-term follow-up task** (see
`PROJECT_STATE.md`).

## Data-sourcing disclosure, reported honestly

This chapter's subject — whether a measured difference between two scores
is real — does not require a live model call to teach honestly: the
sampling-noise argument behind a significance test is exactly as real on
realistic simulated paired judge scores as on live ones, for the same
reason Chapter 7 gave for its own choice. A deliberate decision was made
**not** to spend a live Ollama capture, rather than treating that as a
shortfall:

- Ollama was still checked fresh this session, consistent with this
  course's standing discipline of never assuming a prior chapter's Ollama
  decision generalizes: `curl http://localhost:11434/api/tags` confirmed
  `llama3.2:latest` installed and the server reachable, and a fresh
  judgment call was then made not to spend a live capture on a statistics
  chapter whose every number is more reproducibly taught on disclosed,
  fixed-seed simulated paired data.
- Every number in the lesson comes from **fixed or simulated data,
  explicitly labeled as such**, generated with Python's standard library
  only (`math` and `random`, no `scipy.stats` or other third-party
  statistics package — matching this course's zero-dependency convention
  from Chapters 2-7, where the paired permutation test, paired t-test, and
  McNemar's test are all self-implemented rather than imported). Every
  random draw uses a disclosed, fixed seed (`seed=2026` for the
  permutation tests, `random.seed(2024)` for the n=400 recheck data, and
  fixed per-candidate seeds for the multiple-comparisons simulation) so
  any reader can reproduce every number in the lesson exactly. This is
  disclosed in-lesson in the "A Note on This Chapter's Data" section.
- No model output anywhere in this chapter is presented as if it were
  live-captured. Nothing in this chapter is fabricated live data.

## Honest self-critique

- **No live Ollama capture this chapter**, by deliberate choice rather
  than failure — disclosed above and in-lesson. A future chapter whose
  content specifically benefits from a live score distribution (e.g. a
  task-type evaluation chapter in Module 5) should still make its own
  fresh judgment call rather than treating this chapter's choice as a
  standing precedent to skip Ollama generally.
- **The paired t-test uses a small hardcoded t critical-value table**
  rather than a general inverse-t-CDF, the same deliberate scope decision
  Chapter 7 made and disclosed — implementing a full t-quantile function
  from scratch is out of proportion to the teaching goal, and a production
  system would use a proper statistics library's t-quantile. Where the
  chapter needs a distribution-free result it uses the permutation test
  instead, which carries no such approximation.
- **The significance results are demonstrated on simulated paired data,
  not a real production A/B comparison** — disclosed plainly. The n=400
  "reveal" (significant but practically tiny) is a teaching device
  constructed to make the statistical-vs-practical-significance point
  land, not a claim that this specific result occurred at a real
  organization.
- **McNemar's test is self-implemented on the paired 2x2 discordant
  counts** with an exact/normal-approximation split rather than a library
  chi-square; the code discloses which branch it takes so a reader can see
  where the approximation begins.
- **The multiple-comparisons section demonstrates the trap by simulation**
  (many null candidates against a fixed eval set, showing the
  false-positive rate inflate) and names one concrete guard (a held-out
  confirmation set / Bonferroni-style correction) rather than surveying
  all correction methods — a scope choice, disclosed as such.

## Fictional-org exclusion check

Extends Chapter 7's running 84-org list (see
`quality-audits/chapter-07-audit.md`). Every NEW org introduced this
chapter was checked via `grep -rilE` across every sibling repo on disk
(`ai-coding-agents-for-everyone`, `ai-engineering-for-everyone`,
`ai-security-for-everyone`, `context-engineering-for-everyone`,
`devops-for-everyone`, `genai-for-everyone`, `mcp-for-everyone`,
`python-for-everyone`, `rag-for-everyone`) plus this repo's own Chapters
1-7, run as a real command this session, not assumed clean by
construction. The final set returned **zero collisions**.

**12 new fictional orgs used this chapter, all re-checked clean (zero
collisions found in the final set):**

- Calderwood Mutual Insurance (lesson hook; product ClaimDecisionDraft)
- Brackfield Regional Airport Authority (exercises; product
  GateChangeAlertDraft), Loxbury Historical Society and Fairwick County
  Elections Office (exercises' wrong-tool / paired-vs-unpaired examples)
- Amberfield Grain Cooperative, Duskfield Metro Transit Authority,
  Cresthill Ski & Resort Company, Fallowmere Regional Newspaper,
  Hartsbrook Veterinary Group, Winterbrook Public Library System,
  Dunridge Craft Brewers Guild, Pallisworth Wildlife Sanctuary (practice
  bank, 8 orgs)

None of Chapter 7's forward-named exclusions (Emberdale, Briarcombe,
Cranmere, Wrenholt, Rookwood, Bellcastle, Graymoor, Pennlevue, Fennwick,
Larkmoor, Marrowdale, Sedgeport) or the earlier 72 were reused; Sedgeport
Harbor Authority appears only as a backward reference to Chapter 7's own
open loop, not as a new org.

**Running exclusion list going forward (96 orgs across Chapters 1-8):**
the 84 from Chapter 7's audit plus Calderwood, Brackfield, Loxbury,
Fairwick, Amberfield, Duskfield, Cresthill, Fallowmere, Hartsbrook,
Winterbrook, Dunridge, Pallisworth.

## Source verification, done honestly

All 4 sources were fetched and read live during the build (via `WebFetch`,
not recalled from training data), and are cited in-lesson in the "Sources"
section. No redirects were encountered for any of the four.

1. NIST/SEMATECH, *e-Handbook of Statistical Methods*, Section 7.4.7,
   "How can we make multiple comparisons?" —
   itl.nist.gov/div898/handbook/prc/section4/prc47.htm. Confirms that
   "doing pairwise comparison procedures over and over again for all
   possible pairs will not, in general, work" because "the overall
   significance level is not as specified for a single pair comparison,"
   and discusses the Bonferroni correction by name — the direct source
   for this chapter's multiple-comparisons section.
2. Dror, Baumer, Shlomov, and Reichart, "The Hitchhiker's Guide to
   Testing Statistical Significance in Natural Language Processing" (ACL
   2018) — aclanthology.org/P18-1128. Describes McNemar's test as designed
   "for paired nominal observations (binary labels)" on a 2x2 contingency
   table of two algorithms' outcomes over n examples, and the
   sign-flip/permutation and paired-bootstrap tests this chapter
   self-implements — the direct source for the McNemar's-test and
   paired-permutation sections.
3. Dror and Reichart, "Appendix — Recommended Statistical Significance
   Tests for NLP Tasks" — arxiv.org/abs/1809.01448. States that "when
   comparing the performance of two algorithms that are applied on the
   same dataset, one should use the paired version of the statistical
   significance test (such as the matched-pair t-test)" — the direct
   source for this chapter's central paired-vs-unpaired argument.
4. Sullivan and Feinn, "Using Effect Size — or Why the P Value Is Not
   Enough," *Journal of Graduate Medical Education* (2012) —
   pmc.ncbi.nlm.nih.gov/articles/PMC3444174. The direct source for the
   statistical-vs-practical-significance section and the effect-size
   framing of the reusable gate.

## Code-density confirmation

`lesson.html` contains **8 code-window script blocks** and **17 total
`<pre><code>` elements** (8 code-windows + output/diagram blocks) —
matching Chapters 2-7's own density bar exactly
(`python-for-everyone`-calibrated). Confirmed by
`grep -c 'class="code-window"'` (8) and `grep -oc "<pre><code>"` (17).

The eight code-window blocks map to the lesson's arc: (1) the "higher
mean isn't better" setup on paired A/B scores, (2) the unpaired-trap
demonstration, (3) the paired permutation test [simulated, fixed seed],
(4) the paired t-test, (5) McNemar's test for paired pass/fail, (6) the
n=400 significant-but-tiny reveal [simulated, fixed seed], (7) the
multiple-comparisons trap [simulated, fixed per-candidate seeds], and (8)
the reusable significance-and-effect-size gate.

## Code tested before writing

Every code block was executed with Python's standard library only before
being written into the lesson, and the lesson's text and output blocks
are copied from that real execution (disclosed in-lesson). This finishing
session re-validated: `scripts/local_check.sh` passes clean across the
whole repo (folders, placeholder scan, Python syntax, every
`solution.py` executed, JS + chapter-path validation, secret scan); the
exercises and practice `solution.py` files each score a perfect total
(**25/25** and **8/8**); the corresponding `starter.py` files fail cleanly
without crashing (1/25 and 0/8).
