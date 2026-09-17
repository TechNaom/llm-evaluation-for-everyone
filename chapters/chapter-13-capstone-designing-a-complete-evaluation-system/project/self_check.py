"""
Chapter 13 Project: Structural self-check for a filled-in
DESIGN_DOCUMENT_TEMPLATE.md.

This is the L4 "Architecture Challenge" -- a business problem only, no
scaffold. Most of what you produce (the task-type decomposition reasoning,
the golden-set/metric/human-baseline/judge/statistics/infrastructure plans
per component, the cross-component synthesis) is a real written design
document that has to be graded qualitatively, against RUBRIC.md, the same
way a real architecture-review document would be -- not by a script.

What THIS script checks, mechanically, because it genuinely can:
  1. Every required section header is present in your filled-in document
     (nothing silently deleted).
  2. Every `checks` and `verdict` code block is present and parses as real
     Python (not left as a TODO placeholder).
  3. The `verdict` you declared for each component is ARITHMETICALLY
     CORRECT given the `checks` you declared for that same component --
     computed with this chapter's own system_readiness_gate() logic,
     reused directly (PASS only if every check is True, else HOLD), not
     reimplemented.

It does NOT grade whether your task-type decomposition is correctly
reasoned, whether your golden-set plan is well-designed, or whether your
Chapter 1-12 plans per component are any good -- that's RUBRIC.md's job,
and a human reader's (including your own, comparing against
solution/SOLUTION_DESIGN_DOCUMENT.md).

Usage:
    python3 self_check.py                                   # checks solution/SOLUTION_DESIGN_DOCUMENT.md
    python3 self_check.py path/to/your_filled_document.md    # checks your own file
"""

import ast
import re
import sys

REQUIRED_SECTIONS = [
    "1.1 Task-type decomposition", "1.2 Golden-set design", "1.3 Metric validity",
    "1.4 Human baseline", "1.5 Judge validation and bias mitigation",
    "1.6 Statistical rigor", "1.7 Task-type metric", "1.8 Infrastructure",
    "1.9 Readiness checks", "1.10 Declared verdict",
    "2.1 Task-type decomposition", "2.2 Golden-set design", "2.3 Metric validity",
    "2.4 Human baseline", "2.5 Judge validation and bias mitigation",
    "2.6 Statistical rigor", "2.7 Task-type metric", "2.8 Infrastructure",
    "2.9 Readiness checks", "2.10 Declared verdict",
    "3.1 Why these two components need different task-type metrics",
    "3.2 What would change each component's evaluation design",
    "3.3 Shared risk from one team evaluating both components",
]

REQUIRED_CHECK_KEYS = {
    "golden_set_stratified", "metric_validated_vs_human",
    "human_or_bias_mitigations_applied", "statistical_rigor_passed",
    "task_type_metric_passed", "drift_monitored",
}


def system_readiness_gate(checks: dict) -> str:
    """This chapter's own lesson.html gate logic, reused directly: PASS
    only if every declared check is True, otherwise HOLD."""
    failed = [k for k, v in checks.items() if not v]
    return "PASS" if not failed else "HOLD"


def extract_code_blocks(markdown_text):
    """Returns every fenced ```python ... ``` block's raw text, in order."""
    return re.findall(r"```python\n(.*?)```", markdown_text, re.S)


def parse_dict_literal(block_text, var_name):
    m = re.search(rf"{var_name}\s*=\s*(\{{.*?\}})", block_text, re.S)
    if not m:
        return None
    try:
        return ast.literal_eval(m.group(1))
    except (ValueError, SyntaxError):
        return None


def parse_str_literal(block_text, var_name):
    m = re.search(rf'{var_name}\s*=\s*(.+)', block_text)
    if not m:
        return None
    try:
        return ast.literal_eval(m.group(1).strip())
    except (ValueError, SyntaxError):
        return None


def check_sections_present(text):
    return [s for s in REQUIRED_SECTIONS if s not in text]


def check_component(code_blocks, component_index):
    """component_index: 0 for CarePath Answers' pair of blocks, 1 for
    CarePath Scheduler's. Returns (checks, verdict, issues)."""
    issues = []
    checks_block = code_blocks[component_index * 2] if len(code_blocks) > component_index * 2 else None
    verdict_block = code_blocks[component_index * 2 + 1] if len(code_blocks) > component_index * 2 + 1 else None

    checks = parse_dict_literal(checks_block, "checks") if checks_block else None
    verdict = parse_str_literal(verdict_block, "verdict") if verdict_block else None

    if checks is None:
        issues.append("checks block missing or unparseable")
    elif set(checks.keys()) != REQUIRED_CHECK_KEYS:
        issues.append(f"checks keys don't match the required set: {sorted(checks.keys())}")
    elif any(v is None for v in checks.values()):
        issues.append("checks still has a None placeholder -- fill in every field with True/False")

    if verdict is None:
        issues.append("verdict block missing, unparseable, or still None")
    elif verdict not in ("PASS", "HOLD"):
        issues.append(f"verdict must be exactly 'PASS' or 'HOLD', got {verdict!r}")

    if checks and verdict and not issues:
        expected = system_readiness_gate(checks)
        if verdict != expected:
            issues.append(f"verdict doesn't match what checks implies -- expected {expected!r}, got {verdict!r}")

    return checks, verdict, issues


def run_self_check(path):
    with open(path) as f:
        text = f.read()

    print(f"Chapter 13 Project -- Structural Self-Check for {path}")
    print("=" * 70)

    missing_sections = check_sections_present(text)
    if missing_sections:
        print(f"MISSING SECTIONS ({len(missing_sections)}):")
        for s in missing_sections:
            print(f"  - {s}")
    else:
        print(f"All {len(REQUIRED_SECTIONS)} required section headers present: PASS")

    code_blocks = extract_code_blocks(text)
    print(f"\nFound {len(code_blocks)} python code block(s) (expected at least 4: checks+verdict x2 components).")

    total_checks = 0
    total_pass = 0

    for idx, label in enumerate(["CarePath Answers (Component 1)", "CarePath Scheduler (Component 2)"]):
        checks, verdict, issues = check_component(code_blocks, idx)
        total_checks += 1
        if not issues:
            total_pass += 1
            print(f"\n{label}: PASS -- checks={checks}, verdict={verdict!r}")
        else:
            print(f"\n{label}: FAIL")
            for issue in issues:
                print(f"  - {issue}")

    print("\n" + "=" * 70)
    sections_ok = len(missing_sections) == 0
    print(f"Sections: {'PASS' if sections_ok else 'FAIL'} ({len(REQUIRED_SECTIONS) - len(missing_sections)}/{len(REQUIRED_SECTIONS)})")
    print(f"Checks/verdict arithmetic: {total_pass}/{total_checks} components correct")
    print("\nThis structural check covers what's objectively checkable. The rest of")
    print("this document -- the task-type reasoning, the golden-set/metric/human-")
    print("baseline/judge/statistics/infrastructure plans per component, and the")
    print("cross-component synthesis -- needs a real, qualitative read against")
    print("RUBRIC.md. A perfect structural score here is a necessary floor, not a")
    print("passing grade on its own.")

    return sections_ok and total_pass == total_checks


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "solution/SOLUTION_DESIGN_DOCUMENT.md"
    ok = run_self_check(target)
    sys.exit(0 if ok else 1)
