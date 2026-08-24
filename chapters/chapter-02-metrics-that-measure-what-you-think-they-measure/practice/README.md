# Chapter 2 Practice Bank: Metrics That Measure What You Think They Measure

Eight short, independent scenarios, each its own fictional system — none
of them Vellichor Publishing House/BlurbCraft, Talus Peak Search and
Rescue/IncidentDraft, or Petrel Bay Harbor Authority/BerthLog again. Each
scenario is a few sentences and one judgment question. The point isn't
depth on one system (that's what the exercises did) — it's speed and
accuracy across many different systems, the way a real evaluation review
actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb toward 8/8.

## The eight scenarios

1. **Windrow Grain Cooperative** — an open-ended crop-report summary is
   scored with exact match, chosen only because it's the simplest metric
   to implement. Which recipe step does this violate?
2. **Tallgrass Veterinary Network** — a semantic-similarity metric is in
   production with zero real veterinarian quality ratings ever collected
   to check it against.
3. **Copperlin Dental Group** — real human ratings and a metric's scores
   both exist on hand, but no correlation has ever been computed between
   them.
4. **Slatecross Construction Co** — a single candidate metric was
   adopted and never compared against any alternative on the same
   human-labeled sample.
5. **Tamarisk Desert Botanical Garden (judgment)** — does manually
   overriding "obviously wrong"-looking scores actually fix a poorly
   correlating metric?
6. **Amaranth Community Food Bank (judgment)** — prioritize between two
   real but unequal gaps, only one fixable before a board review.
7. **Quillmark Legal Aid Society (production-gear)** — pick the one
   investment that actually validates whether a metric is trustworthy.
8. **Anthracite Mining Safety Board (production-gear)** — name all three
   recipe steps most directly missing from a rushed evaluation setup.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise on a
ninth, fresh scenario: Brackenridge Historical Society's ArchiveBrief.
