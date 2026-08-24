# Chapter 1 Practice Bank: Why Evaluation Is Its Own Discipline

Eight short, independent scenarios, each its own fictional system —
none of them Corvasse Claims Group/ClaimBrief, Palmetto Utility
Co-op/OutageBrief, or Marrow Bay Transit/RouteBrief again. Each scenario
is a few sentences and one judgment question. The point isn't depth on
one system (that's what the exercises did) — it's speed and accuracy
across many different systems, the way a real evaluation review
actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb.

## The eight scenarios

1. **Alderpoint Municipal Broadband** — a metric penalizes different
   sentence structure even when facts are correct; the real target was
   never named.
2. **Millhaven Grain Co-op** — nobody on the team can explain what a
   custom scoring function actually computes.
3. **Coldharbor Marine Salvage** — an eval dataset with zero examples
   testing whether a fabricated detail gets caught.
4. **Duskfern Wildlife Rescue (agreement)** — a raw "90% agreement"
   figure treated as proof, with no chance-corrected statistic computed.
5. **Emberglass Ceramics Guild (judgment)** — does "only trust extreme
   scores" actually fix an invalid metric?
6. **Fenrow Aerial Surveying (judgment)** — prioritize between two real
   but unequal gaps, only one fixable before a demo.
7. **Graywick Public Radio (production-gear)** — pick the one
   investment that actually validates a judge's trustworthiness.
8. **Frostgate Ski Patrol (production-gear)** — name all three
   checklist questions most directly missing from a rushed evaluation
   setup.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise on a
ninth fresh scenario.
