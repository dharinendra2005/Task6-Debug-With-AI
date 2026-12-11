# Debugging Test Results (`DEBUGGING_TEST_RESULTS.md`)

This log records the actual terminal outputs observed before fixes, after each individual bug fix, and on the final fully debugged project.

---

## Stage 0: Baseline Run (All 3 Bugs Present)

- **Demo Command:** `python main.py --demo`
  ```text
  === Student Grade & Roster Analyzer ===
  Math class roster: [{'name': 'Alice', 'average': 95.6, 'grade': 'D'}, {'name': 'Bob', 'average': 81.0, 'grade': 'D'}]
  Science class roster: [{'name': 'Alice', 'average': 95.6, 'grade': 'D'}, {'name': 'Bob', 'average': 81.0, 'grade': 'D'}]
  Math summary: {'student_count': 2, 'class_average': 88.3, 'passed_count': 2}
  ```

- **Test Command:** `python -m unittest test_debugging.py -v`
  - **Result:** `Ran 11 tests in 0.011s — FAILED (failures=17, errors=2)`
  - **Key Reproduced Errors & Failures:**
    - Bug 1: `AssertionError: 'D' != 'A'`, `'D' != 'B'`, `'D' != 'C'`, plus invalid scores (`-1`, `100.1`, `nan`, `inf`, `True`, `False`) not rejected.
    - Bug 2: `ZeroDivisionError: division by zero` on `calculate_weighted_average([], [])` and `calculate_weighted_average([80, 90], [0, 0])`; `ValueError not raised` on mismatched lengths `[80, 90], [0.5]` and invalid values.
    - Bug 3: `AssertionError: ValueError not raised` on empty student name; `AssertionError: unexpectedly identical` rosters sharing `Alice` and `Bob`.

---

## Stage 1: After Fixing Bug 1 (Commit `ecf0731`)

- **Test Command:** `python -m unittest test_debugging.py -v`
- **Summary Output:**
  ```text
  test_letter_grade_rejects_invalid_scores ... ok
  test_letter_grade_thresholds_and_boundaries ... ok
  test_empty_scores_or_weights_raises_value_error ... ERROR
  test_invalid_score_or_weight_values_rejected ... FAIL
  test_mismatched_lengths_raises_value_error ... FAIL
  test_valid_weighted_average ... ok
  test_zero_total_weight_raises_value_error ... ERROR
  test_appending_to_explicit_roster_works ... ok
  test_empty_student_name_raises_value_error ... FAIL
  test_separate_rosters_do_not_share_state ... FAIL
  test_summarize_empty_classroom ... ok
  ----------------------------------------------------------------------
  Ran 11 tests in 0.007s
  FAILED (failures=4, errors=2)
  ```
- **Observation:** Both Bug 1 tests now pass; only Bug 2 and Bug 3 remain.

---

## Stage 2: After Fixing Bug 2 (Commit `3dffcf3`)

- **Test Command:** `python -m unittest test_debugging.py -v`
- **Summary Output:**
  ```text
  test_letter_grade_rejects_invalid_scores ... ok
  test_letter_grade_thresholds_and_boundaries ... ok
  test_empty_scores_or_weights_raises_value_error ... ok
  test_invalid_score_or_weight_values_rejected ... ok
  test_mismatched_lengths_raises_value_error ... ok
  test_valid_weighted_average ... ok
  test_zero_total_weight_raises_value_error ... ok
  test_appending_to_explicit_roster_works ... ok
  test_empty_student_name_raises_value_error ... FAIL
  test_separate_rosters_do_not_share_state ... FAIL
  test_summarize_empty_classroom ... ok
  ----------------------------------------------------------------------
  Ran 11 tests in 0.004s
  FAILED (failures=2)
  ```
- **Observation:** All Bug 1 and Bug 2 tests pass; only the 2 Bug 3 tests fail.

---

## Stage 3: Final Run After Fixing Bug 3 (Commit `1aacacb`)

- **Demo Command:** `python main.py --demo`
  ```text
  === Student Grade & Roster Analyzer ===
  Math class roster: [{'name': 'Alice', 'average': 95.6, 'grade': 'A'}]
  Science class roster: [{'name': 'Bob', 'average': 81.0, 'grade': 'B'}]
  Math summary: {'student_count': 1, 'class_average': 95.6, 'passed_count': 1}
  ```

- **Full Test Suite Command:** `python -m unittest test_debugging.py -v`
  ```text
  test_letter_grade_rejects_invalid_scores (test_debugging.TestBug1LetterGradeLogic.test_letter_grade_rejects_invalid_scores) ... ok
  test_letter_grade_thresholds_and_boundaries (test_debugging.TestBug1LetterGradeLogic.test_letter_grade_thresholds_and_boundaries) ... ok
  test_empty_scores_or_weights_raises_value_error (test_debugging.TestBug2WeightedAverageValidation.test_empty_scores_or_weights_raises_value_error) ... ok
  test_invalid_score_or_weight_values_rejected (test_debugging.TestBug2WeightedAverageValidation.test_invalid_score_or_weight_values_rejected) ... ok
  test_mismatched_lengths_raises_value_error (test_debugging.TestBug2WeightedAverageValidation.test_mismatched_lengths_raises_value_error) ... ok
  test_valid_weighted_average (test_debugging.TestBug2WeightedAverageValidation.test_valid_weighted_average) ... ok
  test_zero_total_weight_raises_value_error (test_debugging.TestBug2WeightedAverageValidation.test_zero_total_weight_raises_value_error) ... ok
  test_appending_to_explicit_roster_works (test_debugging.TestBug3RosterIsolationAndSummary.test_appending_to_explicit_roster_works) ... ok
  test_empty_student_name_raises_value_error (test_debugging.TestBug3RosterIsolationAndSummary.test_empty_student_name_raises_value_error) ... ok
  test_separate_rosters_do_not_share_state (test_debugging.TestBug3RosterIsolationAndSummary.test_separate_rosters_do_not_share_state) ... ok
  test_summarize_empty_classroom (test_debugging.TestBug3RosterIsolationAndSummary.test_summarize_empty_classroom) ... ok

  ----------------------------------------------------------------------
  Ran 11 tests in 0.002s

  OK
  ```
