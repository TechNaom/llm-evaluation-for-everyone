# Chapter 1 Quality Audit: Why Evaluation Is Its Own Discipline

Session date: 2026-08-24. This is the first quality audit in this repo
(brand-new course, first build session), so it establishes the running
fictional-org exclusion list rather than extending one.

## Honest self-critique

**What's strong:**
- The hook (Corvasse Claims Group/ClaimBrief) demonstrates a genuinely
  distinct evaluation failure — not a model bug, not a context-assembly
  bug, not a security issue — a reliable-but-invalid metric that
  produced a dramatic, confident, completely wrong verdict (0% on
  outputs that were mostly faithful).
- The core mental model (reliability vs. validity) and the Metric
  Validity Checklist give a concrete, checkable framework, directly
  analogous in role to `ai-engineering-for-everyone`'s six-layer stack
  and `context-engineering-for-everyone`'s five-line ledger, without
  copying either's content or structure.
- This chapter runs four different evaluation methods live against the
  same nine-claim dataset (exact match, word-overlap F1, a real Ollama
  LLM-as-judge call, and a Cohen's kappa agreement computation) and
  reports every number honestly, including a genuinely surprising,
  not-cherry-picked result: the LLM judge missed the one fabricated
  detail in the batch, and its 89% raw agreement with the human reviewer
  produced a kappa of 0.00 (the kappa paradox) — a real finding, not a
  scripted "gotcha," verified by running the actual math twice.
- Positioning against the two closest neighbors
  (`ai-engineering-for-everyone` Module 3, `context-engineering-for-
  everyone` Chapter 12) and the one security-adjacent neighbor
  (`ai-security-for-everyone`) is stated explicitly by name, both in
  `docs/discovery-notes.md` and in the lesson text itself ("Why This
  Course Exists"), matching the standing ecosystem discipline.
- All 8 exercises, 8 practice scenarios, and the L1 project's
  `solution.py` were run for real this session and score a perfect
  total — not assumed correct. `starter.py` in all three cases was also
  run and confirmed to fail cleanly (0/N) with no crash.

**Honest gaps:**
- This chapter's project, like every sibling course's own Chapter 1
  project, is graded by a structural self-check (completeness, distinct
  checklist questions used, non-trivial field lengths), not automated
  semantic grading of fix quality — the same necessary limitation
  disclosed here rather than implied to be more rigorous than it is.
- The word-overlap F1 metric implemented in this chapter is a simplified
  teaching version (unigram set overlap), not a full ROUGE-L or
  BERTScore implementation — named explicitly as such in the lesson
  text, and the chapter's own citation (source 5) points to BERTScore
  as the more rigorous alternative rather than claiming this simplified
  version is production-grade.
- The LLM judge in this chapter uses a one-line rubric with no examples
  and no calibration pass — deliberately, since the chapter's own point
  is that this is *not yet* a validated judge (that discipline is
  Chapters 5-6's subject). A reader could mistake the judge's honest
  failure for "LLM judges are unreliable in general" rather than "this
  specific, unvalidated, uncalibrated judge missed one case" — the
  lesson text addresses this directly in the paragraph following the
  judge's output, but a future chapter should watch for this
  misreading in feedback.
- Only `llama3.2:latest` (the locally available model) was tested as
  the judge this session. A larger or better-calibrated judge model
  might have caught the TCG-1099 fabrication where this one didn't —
  the chapter does not claim this result generalizes to all judge
  models, only reports what was actually observed.

## Fictional-org exclusion check

This is the first chapter built in this repo, so this list starts fresh
here. It was checked this session against the compiled exclusion lists
in `ai-engineering-for-everyone/quality-audits/`,
`context-engineering-for-everyone/quality-audits/`,
`ai-security-for-everyone/quality-audits/`, and the other sibling
repos' own audit trails. **Two real collisions were found and fixed
before this audit was written**, not after: an early draft used
"Thornbury Claims Group" (collides with `ai-engineering-for-everyone`
Chapter 7's "Thornbury Travel"), "Kestrel Freight Underwriters"
(collides with that same chapter's "Kestrel Peak Ski Resort"),
"Wrenfield Home Loans" (collides with "Wrenfield Data Systems"),
"Brindlewood Grain Co-op" (collides with that chapter's practice-bank
"Brindlewood Pet Hospital Group"), and "Hollowmere Ski Patrol"
(collides with `context-engineering-for-everyone` Chapter 1's own
"Hollowmere" in its exclusion list). All five were renamed
(Thornbury&rarr;Corvasse, Kestrel&rarr;Talbrook, Wrenfield&rarr;Ashmere,
Brindlewood&rarr;Millhaven, Hollowmere&rarr;Frostgate) and every file
in this chapter was re-checked with a repo-wide grep to confirm zero
leftover references before this audit was finalized.

**13 fictional orgs used this session (post-rename, all checked clean):**

- **Corvasse Claims Group** (lesson hook; product: ClaimBrief)
- **Palmetto Utility Co-op** (exercises; product: OutageBrief)
- **Marrow Bay Transit** (exercises ai-paired.html; product: RouteBrief)
- **Alderpoint Municipal Broadband, Millhaven Grain Co-op, Coldharbor
  Marine Salvage, Duskfern Wildlife Rescue, Emberglass Ceramics Guild,
  Fenrow Aerial Surveying, Graywick Public Radio, Frostgate Ski Patrol**
  (practice bank, 8 orgs)
- **Ashmere Home Loans** (practice ai-paired.html; product: NoteBrief)
- **Talbrook Freight Underwriters** (project; product: RiskNote)

Every distinctive root word above (Corvasse, Palmetto, Marrow Bay,
Alderpoint, Millhaven, Coldharbor, Duskfern, Emberglass, Fenrow,
Graywick, Frostgate, Ashmere, Talbrook) was checked for zero overlap
against every sibling repo's compiled exclusion list before this audit
was finalized. Future chapters in this repo should extend this list,
not restart it, per this ecosystem's standing discipline.

## Source verification, done honestly

All 5 sources cited in `lesson.html` were fetched and read live this
session via WebFetch/WebSearch, not recalled from training data:

1. Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot
   Arena" (arXiv:2306.05685) — fetched successfully; confirmed the
   direct quote on 80%+ agreement and the three named bias types.
2. OpenAI, Evals guide — the historical
   `platform.openai.com/docs/guides/evals` URL 301-redirected to
   `developers.openai.com/api/docs/guides/evals` this session; the
   redirect target was fetched and confirmed live, and the lesson's
   citation links directly to the working, current URL.
3. scikit-learn documentation, `sklearn.metrics.cohen_kappa_score` —
   fetched via web search and confirmed directly; the kappa-paradox
   quote ("in case of a high imbalance of ratings, Cohen's Kappa is low
   ... even if there is high agreement") is quoted verbatim from the
   source found.
4. Rudd, Andrews, and Tully, "A Practical Guide for Evaluating LLMs and
   LLM-Reliant Systems" (arXiv:2506.13023) — fetched successfully;
   confirmed the metric-validity critique quoted in the lesson.
5. Zhang et al., "BERTScore: Evaluating Text Generation with BERT"
   (arXiv:1904.09675) — fetched successfully; confirmed the direct
   quote on correlating better with human judgments than existing
   (n-gram) metrics.

No source required a second redirect beyond source 2's single,
disclosed one.

## Ollama check, done fresh this session

`curl http://localhost:11434/api/tags` responded normally and confirmed
one installed model (`llama3.2:latest`). A first `POST /v1/chat/completions`
call (via the `openai` client, all 9 claims in one script) did not
return within a 2-minute foreground timeout and was killed — the same
slow-first-call pattern every sibling TechNaom course has independently
reported. Re-run in the background with no fixed timeout, the same call
completed in roughly 90 seconds and returned the real, unedited output
shown in `lesson.html`'s Live Comparison section. This chapter's
load-bearing live-model dependency (the judge scores and the resulting
kappa computation) is real, captured output, not illustrative — see
`lesson.html`'s own "A Note on This Chapter's Live Testing" section for
the full disclosure.

## Code tested before writing

`exercises/solution.py`, `practice/solution.py`, and `project/
solution.py` were each run for real this session and produce a perfect
score:

```
$ python3 exercises/solution.py   -> TOTAL: 24/24  (kappa arithmetic: 0.42)
$ python3 practice/solution.py    -> TOTAL: 8/8
$ python3 project/solution.py     -> PASS (structural self-check)
```

The corresponding `starter.py` files were also run and confirmed to
fail cleanly (0/N, or a listed structural-check failure) with no crash,
confirming the scoring harness actually discriminates between filled-in
and empty answers rather than always passing.

Every code block in `lesson.html` attributed to a script (the
exact-match run, the word-overlap F1 run, the live Ollama judge call,
the four-method comparison table, and the Cohen's kappa computation)
was executed in this session in the scratchpad before being copied into
the lesson, and the lesson's own output blocks match the actual
terminal output byte-for-byte (aside from cosmetic column alignment),
not reconstructed from memory.
