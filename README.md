# Task 6 – Debug With AI Properly (`Student Grade & Roster Analyzer`)

**AI-Assisted Bug Reproduction, Root-Cause Analysis, Critical Review & Verification**

---

## Internship Task Description

> *"Take three bugs (from your code or a practice repo). For each, give the AI the error, the code and what you expected. Record the suggestions, which were right, and the final fix you verified."*

---

## Project Overview

This repository completes **Internship Task 6** using a beginner-friendly Python **Student Grade & Roster Analyzer** (`main.py`). Instead of fixing bugs blindly, every bug was first reproduced with failing tests (`test_debugging.py`), analyzed using a structured 8-step AI debugging workflow, reviewed critically in [AI_DEBUGGING_REPORT.md](AI_DEBUGGING_REPORT.md), fixed one bug per Git commit, and verified through re-execution.

---

## Folder Structure

```text
Task6-Debug-With-AI/
├── .gitignore                    # Excludes Python cache, .env secrets, and editor artifacts
├── AI_DEBUGGING_REPORT.md        # Full 11-point AI debugging record for Bugs 1, 2, and 3
├── BEFORE_AFTER_COMPARISON.md    # Side-by-side buggy vs. fixed code and behavior
├── DEBUGGING_TEST_RESULTS.md     # Actual terminal outputs from baseline through final pass
├── README.md                     # Complete Task 6 documentation and submission guide
├── main.py                       # Final verified Student Grade & Roster Analyzer
└── test_debugging.py             # Automated unittest suite covering all 3 bugs and edge cases
```

---

## Three Bugs Identified

1. **Bug 1 — Logical Error (`assign_letter_grade`):** Ascending `if/elif` checks (`>= 60` before `>= 90`) caused a `95.6` average to receive `'D'` instead of `'A'`, and invalid inputs (`-1`, `101`, `NaN`, `True`) were not rejected.
2. **Bug 2 — Input Validation / Edge-Case Error (`calculate_weighted_average`):** Missing checks caused `ZeroDivisionError` on `([], [])` and `([80, 90], [0, 0])`, and silently dropped scores when `len(scores) != len(weights)` via `zip()`.
3. **Bug 3 — Runtime / State-Handling Error (`add_student`):** Mutable default parameter `roster=[]` caused separate calls (`math_class` and `science_class`) to share the exact same list, and blank student names were accepted.

---

## AI Debugging Process

For each bug, we followed the exact 8-step workflow:
1. **Error:** Captured the actual traceback or wrong output (`python main.py --demo` and `unittest`).
2. **Code:** Isolated the original buggy function.
3. **Expected Behaviour:** Defined exact valid outputs and expected `ValueError`/`TypeError` exceptions.
4. **AI Prompt:** Provided the error, original code, and expected behavior to Google Antigravity.
5. **AI Suggestion:** Recorded the proposed fix.
6. **Review:** Verified what was right and caught missing edge-case checks (e.g., `bool`, `NaN`, negative weights, out-of-range scores, blank names).
7. **Final Fix:** Applied the complete, verified correction in its own commit.
8. **Test:** Re-ran `test_debugging.py` after each fix to confirm failures dropped step by step (`17 failures, 2 errors` → `4 failures, 2 errors` → `2 failures` → `0 failures`).

---

## AI Suggestions, Review & Final Verified Fixes

- **Bug 1 (`ecf0731`):** AI suggestion to reverse `if/elif` order was **partially right** (fixed `0–100` grade ordering) but **incomplete** (missed `0–100` bounds, `bool`, `NaN`, `inf`). Final fix added `_validate_finite_number` + `0–100` bounds + descending checks.
- **Bug 2 (`3dffcf3`):** AI suggestion to guard empty lists, mismatched lengths, and `sum(weights) == 0` was **mostly right** but missed negative weights, invalid score bounds, and `bool`/`NaN` checks. Final fix validated all containers, lengths, bounds, and `total_weight > 0`.
- **Bug 3 (`1aacacb`):** AI suggestion to replace `roster=[]` with `roster=None` was **completely accurate** for isolating rosters; we also added blank/non-string student name validation.

Full before-and-after code snippets are documented in [BEFORE_AFTER_COMPARISON.md](BEFORE_AFTER_COMPARISON.md).

---

## Testing Instructions

Run the complete test suite (zero external dependencies required):

```bash
python -m unittest test_debugging.py -v
```

**Final Observed Result:** `Ran 11 tests in 0.002s — OK` (11 passed, 0 failed).  
Detailed outputs from all 4 debugging stages are recorded in [DEBUGGING_TEST_RESULTS.md](DEBUGGING_TEST_RESULTS.md).

---

## Example Output

Run the demo mode:

```bash
python main.py --demo
```

**Before Fixing (Buggy Baseline):**
```text
=== Student Grade & Roster Analyzer ===
Math class roster: [{'name': 'Alice', 'average': 95.6, 'grade': 'D'}, {'name': 'Bob', 'average': 81.0, 'grade': 'D'}]
Science class roster: [{'name': 'Alice', 'average': 95.6, 'grade': 'D'}, {'name': 'Bob', 'average': 81.0, 'grade': 'D'}]
Math summary: {'student_count': 2, 'class_average': 88.3, 'passed_count': 2}
```

**After Fixing All 3 Bugs (Final Verified Output):**
```text
=== Student Grade & Roster Analyzer ===
Math class roster: [{'name': 'Alice', 'average': 95.6, 'grade': 'A'}]
Science class roster: [{'name': 'Bob', 'average': 81.0, 'grade': 'B'}]
Math summary: {'student_count': 1, 'class_average': 95.6, 'passed_count': 1}
```

---

## Technologies Used

- **Language:** Python 3 (standard library only: `argparse`, `math`, `unittest` — tested on Python 3.14.3)
- **AI Pair Programmer:** Google Antigravity
- **Version Control:** Git & GitHub *(no hardcoded secrets or external API keys required)*

---

## What I Learned

1. **Reproduce first, fix second:** Writing failing unit tests before editing code proves each bug exists and proves when it is truly fixed.
2. **Evaluate AI fixes critically:** AI often catches the primary bug immediately (like reversed `if/elif` or `roster=[]`), while human review ensures boundary and type edge cases (`bool`, `NaN`, negative weights, blank strings) are not left open.
3. **Commit fixes cleanly one by one:** Fixing and testing one bug per commit keeps debugging transparent and easy for reviewers to inspect.
