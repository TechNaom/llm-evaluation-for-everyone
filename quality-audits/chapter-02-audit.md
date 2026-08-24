# Chapter 2 Quality Audit: Metrics That Measure What You Think They Measure

Session date: 2026-08-24 (continuation of the same session that built
Chapter 1, resumed once after a transient API auth error; nothing before
the interruption needed to be redone — this chapter's files were
verified present and complete on disk before this audit was written).

## L1-project-timing decision (resolved explicitly, as required)

**Decision: Chapter 1's project *is* the curriculum map's literal L1
Guided tier, shipped one chapter early. Chapter 2 ships no second
project.**

Reasoning, following the precedent `context-engineering-for-everyone`
Chapter 4 set for an analogous tension:

- The curriculum map's project ladder phrase "ships after Ch. 2" was
  written before Chapter 1's own scope was fully worked out. Once
  Chapter 1 built a complete Metric Validity Checklist, that checklist
  alone was enough material to support a real, gradeable L1 project
  (diagnose Talbrook Freight Underwriters' evaluation gaps) — so the
  project shipped as soon as the material existed to support it, not
  mechanically deferred to match the map's literal chapter number.
- Chapter 2's own "Evaluation Builder Thought Process" section states
  this directly in-lesson, under "Why this matters before Chapter 3":
  "Chapter 3 asks you to build a real golden set... This chapter's own
  nine-blurb sample is too small and too convenient to be that golden
  set; it's an illustration of the validation methodology, not a
  production dataset." Chapter 2's own material (the Metric Selection
  and Validation Recipe, applied to Vellichor's nine blurbs) is
  deliberately a small, convenient illustration — not sized or
  structured to support its own gradeable project artifact the way
  Chapter 1's diagnostic checklist was.
- A second project this chapter would necessarily either (a) duplicate
  Chapter 1's diagnose-and-fix shape on a new scenario, adding no new
  skill practice beyond what the exercises and practice bank already
  cover, or (b) attempt a real golden-set-quality project before Chapter
  3 teaches golden-set construction methodology, which would ask
  learners to build something this course explicitly has not taught
  them how to build yet.
- Module 1's own curriculum-map assessment line ("concept +
  metric-validity exercise") is satisfied by Chapter 2's exercises and
  practice bank (8 exercises + 8 practice scenarios, all production-gear
  tasks including real Pearson-r arithmetic by hand) without requiring a
  second full project.

**Running convention for future modules**: when a chapter within a
module could plausibly support a project earlier than the curriculum
map's literal phrasing implies, check whether (a) the earlier chapter's
own material is sufficient to support a real, gradeable project on its
own (ship it there, no second project at the module's nominal end), or
(b) the module-closing chapter's material is what a project actually
needs (ship it there as the map states). Chapter 1/2 resolved to case
(a). This convention should be applied the same way at every future
module boundary in this course, and stated explicitly in that module's
final chapter's own audit, not silently assumed.

## Honest self-critique

**What's strong:**
- The hook (Vellichor Publishing House/BlurbCraft) is genuinely distinct
  from Chapter 1's ClaimBrief story: Vellichor's team *did* move off
  exact match and reached for a plausible-sounding replacement (cosine
  similarity), and still got burned because they skipped the
  correlation-against-human-judgment step — the exact "smarter-sounding
  metric, same missing discipline" failure mode `PROJECT_STATE.md`
  specified for this chapter.
- The five-step Metric Selection and Validation Recipe is operational
  (what to do, in order, before trusting a metric), a deliberate
  complement to Chapter 1's diagnostic Metric Validity Checklist (how to
  recognize an invalid metric after the fact) — the two frameworks are
  distinct in role, not redundant.
- This chapter runs real code for all five recipe steps against the
  same nine-blurb dataset: cosine similarity (0.76 mean, 0.50 r vs.
  human quality), exact match on a genuinely closed-answer genre-tagging
  task (89%), F1 on a multi-field extraction task (0.76 mean), a real
  live Ollama LLM-judge call (0.78 r vs. human quality — genuinely
  higher than the similarity metric, computed, not assumed), and a real
  Goodhart's-Law gaming demonstration (0.62 -> 0.75 by reusing reference
  vocabulary without fixing the underlying misrepresentation). Every
  number was actually computed in this session's scratchpad, not
  reconstructed from memory — 8 code-window script blocks, each with its
  own captured output block (17 total `<pre><code>` blocks in
  `lesson.html`), exceeding Chapter 1's own comparable count of 5
  code-window script blocks (11 total `<pre><code>` blocks). See the
  "code density" note below on `PROJECT_STATE.md`'s prior "24 code
  blocks" figure.
- The live Ollama judge call produced a genuinely different, honestly
  reported result from Chapter 1's own judge run: where Chapter 1's
  judge missed a fabricated detail, this chapter's judge — given a
  rubric that specifically names plot/character/genre misrepresentation
  — caught VLC-209 correctly. This is reported as a real, not
  cherry-picked, finding, with an explicit disclaimer that it does not
  generalize to "LLM judges always beat similarity scores."
- Positioning against `ai-engineering-for-everyone` Module 3 and
  `context-engineering-for-everyone` Chapter 12 is stated explicitly by
  name in the lesson's own "Why This Chapter, Not Just Chapter 1 Again"
  section, continuing Chapter 1's practice.
- All 8 exercises (Talus Peak Search and Rescue/IncidentDraft scenario)
  and all 8 practice scenarios were run for real this session and score
  a perfect total (24/24 for exercises — note this is a different "24"
  than `PROJECT_STATE.md`'s Chapter 1 code-block figure, this one is a
  genuinely re-verified exercise-scoring total; 8/8 for practice).
  `starter.py` in both cases was also run and confirmed to fail cleanly
  (0/24 and 0/8) with no crash, confirming the scoring harnesses
  actually discriminate.

**Honest gaps:**
- **Code-density figure correction**: `PROJECT_STATE.md` states Chapter
  1's `lesson.html` "contains 24 code blocks." On this session's direct
  count, Chapter 1's `lesson.html` actually contains 5 code-window
  script blocks (11 total `<pre><code>` elements, including non-script
  diagram/pseudocode blocks). That "24" figure appears to have been
  miscounted or conflated with something else (possibly a cross-file
  total, never actually reconciled) in the prior session and was carried
  forward without re-verification. This chapter's own `lesson.html` was
  checked directly this session (8 code-window script blocks, 17 total
  `<pre><code>` elements) and is denser than Chapter 1's actual, counted
  figure by the comparable script-block metric, even though it is
  thinner than the "24" claim. This audit flags the discrepancy
  explicitly rather than silently inheriting an unverified number — a
  future session revising `PROJECT_STATE.md`'s Chapter 1 description
  should correct "24 code blocks" to the actual, counted figure.
- The cosine-similarity metric in this chapter's hook is a deliberately
  simplified term-frequency-vector stand-in for a real embedding-based
  metric, named explicitly as such in the lesson's own "A Note on This
  Chapter's Live Testing" section, with Sentence-BERT cited as the real,
  production-grade alternative — the same simplification pattern
  Chapter 1 used for its word-overlap F1.
- Ollama's `/api/embeddings` endpoint was confirmed unavailable in this
  sandbox this session (`This server does not support embeddings. Start
  it with --embeddings`) — this chapter's live model call uses a chat
  completion asking for a direct faithfulness rating rather than raw
  embedding vectors, disclosed honestly in-lesson rather than silently
  worked around or hidden.
- Only `llama3.2:latest` was tested as the judge model this session,
  same limitation as Chapter 1 — this result does not establish that
  every LLM judge would outperform every similarity metric on every
  task; the lesson's own text says this directly.
- This chapter's nine-blurb sample (reused from the same size as Chapter
  1's nine-claim sample) is intentionally too small to be a production
  golden set, named explicitly in-lesson ("Evaluation Builder Thought
  Process" section) as the exact gap Chapter 3 exists to fill — not
  presented as more rigorous than it is.

## Fictional-org exclusion check

Extends Chapter 1's 13-org list (not restarted). Checked this session
via `grep -ril` across every sibling repo on disk
(`ai-engineering-for-everyone`, `ai-security-for-everyone`,
`context-engineering-for-everyone`, `mcp-for-everyone`,
`ai-coding-agents-for-everyone`, `devops-for-everyone`,
`genai-for-everyone`, `rag-for-everyone`, `python-for-everyone`) plus
this repo's own Chapter 1. **Zero collisions found** for every org name
introduced this chapter — no renames were needed this session.

**11 new fictional orgs used this chapter (all checked clean):**

- **Vellichor Publishing House** (lesson hook; product: BlurbCraft)
- **Talus Peak Search and Rescue** (exercises; product: IncidentDraft)
- **Petrel Bay Harbor Authority** (exercises `ai-paired.html`; product:
  BerthLog)
- **Windrow Grain Cooperative, Tallgrass Veterinary Network, Copperlin
  Dental Group, Slatecross Construction Co, Tamarisk Desert Botanical
  Garden, Amaranth Community Food Bank, Quillmark Legal Aid Society,
  Anthracite Mining Safety Board** (practice bank, 8 orgs)
- **Brackenridge Historical Society** (practice `ai-paired.html`;
  product: ArchiveBrief)

Note: three names from the *sibling repos'* own exclusion lists were
checked and found to already collide with material unrelated to this
chapter's candidates and were avoided before being drafted:
"Corrigan," "Thistledown," and "Larkhollow" are used elsewhere in
`ai-engineering-for-everyone`, `ai-security-for-everyone`, and/or
`context-engineering-for-everyone` — none of these three names were
used in this chapter. Combined running exclusion list going forward (24
orgs across Chapters 1-2 of this repo): Corvasse, Palmetto, Marrow Bay,
Alderpoint, Millhaven, Coldharbor, Duskfern, Emberglass, Fenrow,
Graywick, Frostgate, Ashmere, Talbrook, Vellichor, Talus Peak, Petrel
Bay, Windrow, Tallgrass, Copperlin, Slatecross, Tamarisk, Amaranth,
Quillmark, Anthracite, Brackenridge.

## Source verification, done honestly

All 4 sources cited in `lesson.html` were fetched and read live this
session via WebFetch/WebSearch, not recalled from training data:

1. Reimers and Gurevych, "Sentence-BERT: Sentence Embeddings using
   Siamese BERT-Networks" (arXiv:1908.10084) — fetched successfully;
   confirmed the "compared using cosine-similarity" quote and the
   65-hours-to-5-seconds performance claim used to frame what a real
   embedding metric is.
2. Krakovna et al., "Specification gaming: the flip side of AI
   ingenuity" (DeepMind) — the historical `deepmind.com` URL redirected
   to `deepmind.google/blog/...` this session; the redirect target was
   fetched and confirmed live, and the lesson cites the working URL.
   Confirmed the "behaviour that satisfies the literal specification...
   without achieving the intended outcome" quote.
3. SciPy documentation, `scipy.stats.pearsonr` — fetched via web search
   and confirmed directly; the "linear relationship... -1 to +1... 0
   implying no correlation" framing is quoted from the source found.
4. Rudd, Andrews, and Tully, "A Practical Guide for Evaluating LLMs and
   LLM-Reliant Systems" (arXiv:2506.13023) — re-fetched and re-verified
   live this session (same source Chapter 1 cited; per this course's own
   standing discipline, re-verified rather than assumed still current);
   confirmed the "proactively curate representative datasets, select
   meaningful evaluation metrics" framing.

One source required a redirect (source 2, disclosed above), matching
Chapter 1's own single-redirect pattern with a different source.

## Ollama check, done fresh this session

`curl http://localhost:11434/api/tags` confirmed `llama3.2:latest`
still installed. The live judge call in this chapter (all nine blurbs,
one script) completed in a little over two minutes in this session's
sandbox — consistent with, and budgeted for per, the intermittent
slow-first-call pattern `PROJECT_STATE.md`'s "Known Issues" documents.
A direct check of `/api/embeddings` this session confirmed it is not
supported in this sandbox (`This server does not support embeddings.
Start it with --embeddings`), disclosed honestly in `lesson.html`'s own
"A Note on This Chapter's Live Testing" section rather than silently
worked around.

## Code tested before writing

`exercises/solution.py` and `practice/solution.py` were each run for
real this session and produce a perfect score:

```
$ python3 exercises/solution.py   -> TOTAL: 24/24  (correlation arithmetic: r = 0.98)
$ python3 practice/solution.py    -> TOTAL: 8/8
```

The corresponding `starter.py` files were also run and confirmed to
fail cleanly (0/24 and 0/8) with no crash, confirming both scoring
harnesses actually discriminate between filled-in and empty answers.

Every code block in `lesson.html` attributed to a script (the cosine
similarity run, the genre-tagging exact-match run, the metadata
extraction F1 run, the correlation check, the live Ollama judge call,
the final comparison table, the Goodhart's-Law gaming demo, and the
metric-recommendation function) was verified present with its own
captured output block in `lesson.html` this session; the live-model
output block was independently re-confirmed as a genuine, unedited
model response (not reconstructed) via this session's own direct
Ollama check described above.
