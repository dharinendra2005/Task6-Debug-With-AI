# AI Debugging Report (`AI_DEBUGGING_REPORT.md`)

This report documents the step-by-step AI-assisted debugging process for three genuine bugs in `main.py` (**Student Grade & Roster Analyzer**), including exact reproduced errors, AI suggestions, honest review of what was right or incomplete, final verified fixes, and test results.

---

## Bug 1: Logical Error in `assign_letter_grade()` (Reversed Threshold Order)

1. **Bug Title:** Ascending `if/elif` conditions classify scores `>= 70` as `"D"`.
2. **Error Message or Incorrect Output:**
   - Running `python main.py --demo` output:
     `{'name': 'Alice', 'average': 95.6, 'grade': 'D'}` and `{'name': 'Bob', 'average': 81.0, 'grade': 'D'}`.
   - `unittest` output: `AssertionError: 'D' != 'A'` (score `95`) and `AssertionError: 'D' != 'B'` (score `80`).
3. **Original Code:**
   ```python
   def assign_letter_grade(score: float) -> str:
       if score >= 60:
           return "D"
       elif score >= 70:
           return "C"
       elif score >= 80:
           return "B"
       elif score >= 90:
           return "A"
       else:
           return "F"
   ```
4. **Expected Behaviour:**
   Scores `90–100` return `"A"`, `80–89.9` return `"B"`, `70–79.9` return `"C"`, `60–69.9` return `"D"`, `0–59.9` return `"F"`, and invalid types/bounds (`bool`, `NaN`, `< 0`, `> 100`) raise `TypeError` or `ValueError`.
5. **AI Prompt Used:**
   > "In `assign_letter_grade(score)`, a score of `95.6` returned `'D'` instead of `'A'`. Here is the function code: `[code]`. Expected: `90+ -> A`, `80+ -> B`, `70+ -> C`, `60+ -> D`, `<60 -> F` for valid `0-100` scores. What is wrong and how do I fix it?"
6. **AI Suggestion Received:**
   > "Python checks `if/elif` branches from top to bottom and stops at the first `True` condition. Since `95 >= 60` is `True`, it returns `'D'` before checking `>= 90`. Reverse the checks to check `>= 90` first, then `>= 80`, `>= 70`, `>= 60`, and `else: return 'F'`."
7. **Was the Suggestion Correct?**
   **Partially correct (right core fix, incomplete edge-case validation).**
8. **What Was Wrong or Missing in the Suggestion:**
   Reversing the branches fixes valid `0–100` scores, but the suggestion did not add checks for out-of-range scores (`-1`, `100.1`), `NaN`/`inf`, or `bool` values (`True`/`False`).
9. **Final Code Correction:**
   Added `_validate_finite_number(score, "score")`, enforced `0 <= numeric_score <= 100`, and ordered the checks descending from `>= 90` down to `>= 60`.
10. **Actual Verification Result:**
    After commit `ecf0731`, both `test_letter_grade_thresholds_and_boundaries` and `test_letter_grade_rejects_invalid_scores` passed (`ok`).
11. **What I Learned:**
    In `if/elif` chains, the strictest (highest) threshold must come first, and reviewing AI fixes for missing input validation prevents invalid data like `105` or `True` from silently returning `"A"` or `"F"`.

---

## Bug 2: Input Validation & Edge-Case Error in `calculate_weighted_average()`

1. **Bug Title:** Unchecked `zip()` and division by zero on empty, mismatched, or zero-weight inputs.
2. **Error Message or Incorrect Output:**
   - `calculate_weighted_average([], [])` raised `ZeroDivisionError: division by zero` on `total / sum(weights)`.
   - `calculate_weighted_average([80, 90], [0, 0])` raised `ZeroDivisionError: division by zero`.
   - `calculate_weighted_average([80, 90], [0.5])` silently ignored `90` and returned `80.0` without raising an error.
3. **Original Code:**
   ```python
   def calculate_weighted_average(scores: list[float], weights: list[float]) -> float:
       total = 0.0
       for score, weight in zip(scores, weights):
           total += score * weight
       return round(total / sum(weights), 2)
   ```
4. **Expected Behaviour:**
   Compute the weighted average for valid matching sequences, and raise `ValueError` or `TypeError` for empty inputs, mismatched lengths, zero total weight, negative weights, out-of-range scores, booleans, or non-finite floats.
5. **AI Prompt Used:**
   > "`calculate_weighted_average([], [])` crashes with `ZeroDivisionError: division by zero`, and `[80, 90]` with `[0.5]` silently ignores `90`. Here is the code: `[code]`. Expected: validate inputs and raise clear errors instead of crashing or dropping scores."
6. **AI Suggestion Received:**
   > "Add `if not scores or not weights: raise ValueError(...)` before the loop, and check `len(scores) != len(weights)` so `zip` does not drop items. Also check `sum(weights) == 0`."
7. **Was the Suggestion Correct?**
   **Mostly correct, but incomplete on element-level validation.**
8. **What Was Wrong or Missing in the Suggestion:**
   Checking only list lengths and `sum(weights) == 0` still allows negative weights like `[1.0, -0.5]`, scores above `100`, booleans (`True`), `NaN`, or non-sequence containers.
9. **Final Code Correction:**
   Verified `scores` and `weights` are non-empty `list`/`tuple` of equal length, validated every element via `_validate_finite_number`, enforced `0 <= score <= 100`, `weight >= 0`, and `total_weight > 0`.
10. **Actual Verification Result:**
    After commit `3dffcf3`, all 5 tests in `TestBug2WeightedAverageValidation` passed (`ok`).
11. **What I Learned:**
    `zip()` silently truncates to the shorter list in Python unless you explicitly check `len(a) == len(b)` (or `strict=True`), and `sum(weights) > 0` must be enforced before dividing.

---

## Bug 3: Runtime / State-Handling Error in `add_student()` (Mutable Default Argument)

1. **Bug Title:** Shared mutable default `roster=[]` leaks students across separate rosters.
2. **Error Message or Incorrect Output:**
   - Calling `math_class = add_student("Alice", [92, 98], [0.4, 0.6])` and `science_class = add_student("Bob", [78, 84], [0.5, 0.5])` produced two variables pointing to the exact same list with both students (`student_count: 2` instead of `1`).
   - `unittest` output: `AssertionError: unexpectedly identical: [{'name': '', ...}, {'name': 'Alice', ...}, {'name': 'Bob', ...}]`.
3. **Original Code:**
   ```python
   def add_student(
       name: str,
       scores: list[float],
       weights: list[float],
       roster: list[dict] = [],
   ) -> list[dict]:
       avg = calculate_weighted_average(scores, weights)
       grade = assign_letter_grade(avg)
       roster.append({"name": name.strip(), "average": avg, "grade": grade})
       return roster
   ```
4. **Expected Behaviour:**
   Each call without an explicit `roster` must create a fresh independent list, and blank student names (`"   "`) must raise `ValueError`.
5. **AI Prompt Used:**
   > "In `add_student`, calling `math_class = add_student(...)` and `science_class = add_student(...)` put both Alice and Bob into both lists. Here is the code: `[code]`. Why does this happen and how do I fix it?"
6. **AI Suggestion Received:**
   > "In Python, default parameter values are evaluated once when the function is defined, not on each call. Using `roster: list[dict] = []` reuses the same list across calls. Change the default to `roster: list[dict] | None = None` and set `target_roster = [] if roster is None else roster` inside the function."
7. **Was the Suggestion Correct?**
   **Yes — the explanation and fix for mutable default state were completely accurate.**
8. **What Was Wrong or Missing in the Suggestion:**
   While the mutable-default fix was 100% right, we also noticed `name.strip()` still allowed blank student names like `""`, so we added explicit string and non-empty name validation.
9. **Final Code Correction:**
   Changed default `roster` to `None` (`target_roster = [] if roster is None else roster`) and added `isinstance(name, str)` + `if not cleaned_name: raise ValueError(...)`.
10. **Actual Verification Result:**
    After commit `1aacacb`, all 11 tests across `TestBug1LetterGradeLogic`, `TestBug2WeightedAverageValidation`, and `TestBug3RosterIsolationAndSummary` passed (`Ran 11 tests in 0.002s — OK`), and `python main.py --demo` printed separate `Alice ('A')` and `Bob ('B')` rosters.
11. **What I Learned:**
    Never use a mutable object (`[]`, `{}`) as a Python function default parameter—always use `None` and initialize a new container inside the function body.
