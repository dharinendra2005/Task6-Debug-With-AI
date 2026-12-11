# Before and After Debugging Comparison (`BEFORE_AFTER_COMPARISON.md`)

A side-by-side summary of all three bugs, their incorrect behavior, the final verified fixes, and test results.

---

## Summary Table

| Bug | Function | Incorrect Behaviour (Before) | Expected & Verified Behaviour (After) | Result |
| --- | --- | --- | --- | --- |
| **Bug 1 (Logical)** | `assign_letter_grade()` | Score `95` returned `'D'`; invalid values like `-1`, `101`, `NaN`, `True` were not rejected. | Descending checks (`90/80/70/60`) + `_validate_finite_number` return `'A'` for `95` and raise `ValueError`/`TypeError` on invalid input. | **Fixed & Verified** (2/2 tests pass) |
| **Bug 2 (Validation)** | `calculate_weighted_average()` | `([], [])` and `([80, 90], [0, 0])` crashed with `ZeroDivisionError`; `[80, 90], [0.5]` silently dropped `90`. | Validates equal non-empty lengths, `0 <= score <= 100`, `weight >= 0`, and `total_weight > 0`, raising clear errors. | **Fixed & Verified** (5/5 tests pass) |
| **Bug 3 (Runtime/State)** | `add_student()` | `roster=[]` shared one list across `math_class` and `science_class`; blank names were accepted. | `roster=None` creates a fresh list per call and rejects blank/non-string names with `ValueError`/`TypeError`. | **Fixed & Verified** (4/4 tests pass) |

---

## Detailed Code Comparisons

### Bug 1: `assign_letter_grade`

**Original Buggy Code:**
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

**Corrected Code:**
```python
def assign_letter_grade(score: float) -> str:
    numeric_score = _validate_finite_number(score, "score")
    if numeric_score < 0 or numeric_score > 100:
        raise ValueError("score must be between 0 and 100.")

    if numeric_score >= 90:
        return "A"
    if numeric_score >= 80:
        return "B"
    if numeric_score >= 70:
        return "C"
    if numeric_score >= 60:
        return "D"
    return "F"
```

---

### Bug 2: `calculate_weighted_average`

**Original Buggy Code:**
```python
def calculate_weighted_average(scores: list[float], weights: list[float]) -> float:
    total = 0.0
    for score, weight in zip(scores, weights):
        total += score * weight
    return round(total / sum(weights), 2)
```

**Corrected Code:**
```python
def calculate_weighted_average(scores: list[float], weights: list[float]) -> float:
    if not isinstance(scores, (list, tuple)) or not isinstance(weights, (list, tuple)):
        raise TypeError("scores and weights must be lists or tuples.")
    if len(scores) == 0 or len(weights) == 0:
        raise ValueError("scores and weights cannot be empty.")
    if len(scores) != len(weights):
        raise ValueError("scores and weights must have the same length.")

    total = 0.0
    total_weight = 0.0
    for index, (raw_score, raw_weight) in enumerate(zip(scores, weights)):
        score = _validate_finite_number(raw_score, f"scores[{index}]")
        if score < 0 or score > 100:
            raise ValueError(f"scores[{index}] must be between 0 and 100.")

        weight = _validate_finite_number(raw_weight, f"weights[{index}]")
        if weight < 0:
            raise ValueError(f"weights[{index}] cannot be negative.")

        total += score * weight
        total_weight += weight

    if total_weight <= 0:
        raise ValueError("Total weight must be greater than zero.")
    return round(total / total_weight, 2)
```

---

### Bug 3: `add_student`

**Original Buggy Code:**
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

**Corrected Code:**
```python
def add_student(
    name: str,
    scores: list[float],
    weights: list[float],
    roster: list[dict] | None = None,
) -> list[dict]:
    if not isinstance(name, str):
        raise TypeError("Student name must be a string.")
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Student name cannot be empty.")

    target_roster = [] if roster is None else roster
    avg = calculate_weighted_average(scores, weights)
    grade = assign_letter_grade(avg)
    target_roster.append({"name": cleaned_name, "average": avg, "grade": grade})
    return target_roster
```
