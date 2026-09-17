"""
Chapter 13 Project -- SOLUTION entry point.

Like every prior chapter's `project/solution.py`, this confirms the
reference answer scores perfectly -- but unlike Chapters 1-12's own
starter.py/solution.py pairs, the L4 "Architecture Challenge" tier's real
deliverable is a written design document
(`solution/SOLUTION_DESIGN_DOCUMENT.md`), not fixture-data TODOs, per this
chapter's own project-shape decision (see `../../../quality-audits/
chapter-13-audit.md`'s "L4 artifact-shape decision" section for the full
reasoning: a business problem with no provided pipeline has no fixture
data for a script to grade against). This file runs the structural
self-check against that reference document and confirms it passes -- the
same sanity-check role `solution.py` plays in every other chapter, adapted
to a written-document deliverable.
"""

from self_check import run_self_check

if __name__ == "__main__":
    ok = run_self_check("solution/SOLUTION_DESIGN_DOCUMENT.md")
    print()
    if ok:
        print("solution.py: PASS -- the reference design document passes the full structural self-check.")
    else:
        print("solution.py: FAIL -- the reference design document should never fail its own structural self-check.")
        raise SystemExit(1)
