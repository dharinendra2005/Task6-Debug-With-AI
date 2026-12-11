"""Student Grade & Roster Analyzer for Internship Task 6 (Debug With AI)."""

import argparse
import math


def _validate_finite_number(value: object, label: str) -> float:
    """Ensure value is a finite int or float (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label} must be a numeric value (int or float).")

    numeric = float(value)
    if not math.isfinite(numeric):
        raise ValueError(f"{label} must be a finite number.")
    return numeric


def assign_letter_grade(score: float) -> str:
    """Return the letter grade (A, B, C, D, or F) for a valid score (0-100)."""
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


def calculate_weighted_average(scores: list[float], weights: list[float]) -> float:
    """Compute the weighted average score rounded to 2 decimal places."""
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


def add_student(
    name: str,
    scores: list[float],
    weights: list[float],
    roster: list[dict] | None = None,
) -> list[dict]:
    """Add a validated student record to a roster and return the roster."""
    if not isinstance(name, str):
        raise TypeError("Student name must be a string.")
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Student name cannot be empty.")

    target_roster = [] if roster is None else roster
    avg = calculate_weighted_average(scores, weights)
    grade = assign_letter_grade(avg)
    target_roster.append(
        {
            "name": cleaned_name,
            "average": avg,
            "grade": grade,
        }
    )
    return target_roster


def summarize_classroom(roster: list[dict]) -> dict:
    """Summarize student count, class average, and pass count for a roster."""
    if not roster:
        return {"student_count": 0, "class_average": 0.0, "passed_count": 0}

    total = sum(student["average"] for student in roster)
    passed = sum(1 for student in roster if student["average"] >= 60)
    return {
        "student_count": len(roster),
        "class_average": round(total / len(roster), 2),
        "passed_count": passed,
    }


def run_demo() -> None:
    """Run a sample classroom analysis demonstrating the analyzer."""
    math_class = add_student("Alice", [92, 98], [0.4, 0.6])
    science_class = add_student("Bob", [78, 84], [0.5, 0.5])

    print("=== Student Grade & Roster Analyzer ===")
    print("Math class roster:", math_class)
    print("Science class roster:", science_class)
    print("Math summary:", summarize_classroom(math_class))


def main() -> None:
    """CLI entry point supporting --demo."""
    parser = argparse.ArgumentParser(description="Student Grade & Roster Analyzer")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run a sample demonstration and exit.",
    )
    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    name = input("Student name: ")
    scores = [float(x.strip()) for x in input("Scores (comma-separated): ").split(",") if x.strip()]
    weights = [float(x.strip()) for x in input("Weights (comma-separated): ").split(",") if x.strip()]
    try:
        roster = add_student(name, scores, weights)
        print("Updated roster:", roster)
    except (TypeError, ValueError) as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()
