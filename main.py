"""Student Grade & Roster Analyzer for Internship Task 6 (Debug With AI)."""

import argparse


def assign_letter_grade(score: float) -> str:
    """Return the letter grade (A, B, C, D, or F) for a numeric score."""
    # Bug 1 (Logical Error): Ascending checks catch 95 at >= 60 and return 'D'.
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


def calculate_weighted_average(scores: list[float], weights: list[float]) -> float:
    """Compute the weighted average score rounded to 2 decimal places."""
    # Bug 2 (Input Validation / Edge Case Error):
    # No check for empty lists, mismatched lengths, or zero total weights.
    total = 0.0
    for score, weight in zip(scores, weights):
        total += score * weight
    return round(total / sum(weights), 2)


def add_student(
    name: str,
    scores: list[float],
    weights: list[float],
    roster: list[dict] = [],
) -> list[dict]:
    """Add a student record to a roster and return the updated roster."""
    # Bug 3 (Runtime / Data-Handling Error):
    # Mutable default list `roster=[]` shares state across separate function calls.
    avg = calculate_weighted_average(scores, weights)
    grade = assign_letter_grade(avg)
    roster.append(
        {
            "name": name.strip(),
            "average": avg,
            "grade": grade,
        }
    )
    return roster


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
