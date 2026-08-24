# Chapter 3 Practice Bank: Designing Golden Sets and Eval Datasets

Eight short, independent scenarios, each its own fictional system — none
of them Hearthwick Senior Living Network/DischargeDraft, Cragmoor
Volunteer Fire Corps/BurnReport, or Wrenlow Community Health Clinic/
IntakeBrief again. Each scenario is a few sentences and one judgment
question. The point isn't depth on one system (that's what the exercises
did) — it's speed and accuracy across many different systems, the way a
real golden-set review actually feels.

## How to run

```bash
python3 starter.py
```

Fill in each `# TODO`, re-run, and watch your score climb toward 8/8.

## The eight scenarios

1. **Saltmarsh Fisheries Cooperative** — a catch-report drafting tool's
   golden set was built entirely from summer-season reports, missing a
   whole season's genuinely different species mix and regulations.
2. **Ironvale Manufacturing Guild** — a proportional stratified draw let
   the rarest incident type round down to zero examples with no floor
   applied.
3. **Nettlecombe Organic Farms Cooperative** — a real taxonomy and a real
   stratified sample exist, but no edge-case examples were ever checked
   for.
4. **Bramblewick Insurance Adjusters** — the rarest stratum has 8
   examples against a calculated floor of 22.
5. **Redwing Pediatric Network (judgment)** — does relabeling existing
   examples as a missing category actually close a coverage gap?
6. **Cinderfell Ski Resort Patrol (judgment)** — prioritize between two
   real but unequal gaps, only one fixable before the season opens.
7. **Grayling River Conservancy (production-gear)** — pick the one
   investment that actually checks whether a golden set is
   representative.
8. **Larchmont School District (production-gear)** — name all three
   recipe steps most directly missing from a golden set with no taxonomy
   behind it at all.

## Checking your work

`score()` in both `starter.py` and `solution.py` grades your answers
automatically. `solution.py` scores a perfect 8/8.

## After this

See `ai-paired.html` for a solo-diagnosis-then-critique exercise on a
ninth, fresh scenario: Wickford Maritime Museum's ArtifactBrief.
