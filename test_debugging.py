"""Unit tests reproducing and verifying fixes for Bugs 1, 2, and 3 in main.py."""

import unittest

from main import (
    add_student,
    assign_letter_grade,
    calculate_weighted_average,
    summarize_classroom,
)


class TestBug1LetterGradeLogic(unittest.TestCase):
    """Tests for Bug 1: logical condition ordering and score validation."""

    def test_letter_grade_thresholds_and_boundaries(self) -> None:
        expected = [
            (100, "A"),
            (95, "A"),
            (90, "A"),
            (89.9, "B"),
            (80, "B"),
            (75, "C"),
            (70, "C"),
            (65, "D"),
            (60, "D"),
            (59.9, "F"),
            (0, "F"),
        ]
        for score, grade in expected:
            with self.subTest(score=score):
                self.assertEqual(assign_letter_grade(score), grade)

    def test_letter_grade_rejects_invalid_scores(self) -> None:
        for bad_score in [-1, 100.1, float("nan"), float("inf")]:
            with self.subTest(bad_score=bad_score):
                with self.assertRaises(ValueError):
                    assign_letter_grade(bad_score)

        for bad_type in [True, False, "95", None]:
            with self.subTest(bad_type=bad_type):
                with self.assertRaises(TypeError):
                    assign_letter_grade(bad_type)  # type: ignore[arg-type]


class TestBug2WeightedAverageValidation(unittest.TestCase):
    """Tests for Bug 2: empty, mismatched, zero-weight, and invalid inputs."""

    def test_valid_weighted_average(self) -> None:
        self.assertEqual(calculate_weighted_average([92, 98], [0.4, 0.6]), 95.6)
        self.assertEqual(calculate_weighted_average([80, 90], [1, 3]), 87.5)

    def test_empty_scores_or_weights_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_weighted_average([], [])

    def test_mismatched_lengths_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_weighted_average([80, 90], [0.5])

    def test_zero_total_weight_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_weighted_average([80, 90], [0, 0])

    def test_invalid_score_or_weight_values_rejected(self) -> None:
        with self.assertRaises(ValueError):
            calculate_weighted_average([105, 80], [0.5, 0.5])
        with self.assertRaises(ValueError):
            calculate_weighted_average([80, 90], [0.5, -0.5])
        with self.assertRaises(TypeError):
            calculate_weighted_average([True, 90], [0.5, 0.5])  # type: ignore[list-item]
        with self.assertRaises(ValueError):
            calculate_weighted_average([float("nan"), 90], [0.5, 0.5])


class TestBug3RosterIsolationAndSummary(unittest.TestCase):
    """Tests for Bug 3: mutable default roster isolation and data validation."""

    def test_separate_rosters_do_not_share_state(self) -> None:
        math_roster = add_student("Alice", [92, 98], [0.4, 0.6])
        science_roster = add_student("Bob", [78, 84], [0.5, 0.5])

        self.assertIsNot(math_roster, science_roster)
        self.assertEqual(len(math_roster), 1)
        self.assertEqual(len(science_roster), 1)
        self.assertEqual(math_roster[0]["name"], "Alice")
        self.assertEqual(math_roster[0]["grade"], "A")
        self.assertEqual(science_roster[0]["name"], "Bob")
        self.assertEqual(science_roster[0]["grade"], "B")

    def test_appending_to_explicit_roster_works(self) -> None:
        roster: list[dict] = []
        add_student("Alice", [90], [1.0], roster=roster)
        add_student("Bob", [80], [1.0], roster=roster)

        self.assertEqual(len(roster), 2)
        summary = summarize_classroom(roster)
        self.assertEqual(
            summary,
            {"student_count": 2, "class_average": 85.0, "passed_count": 2},
        )

    def test_empty_student_name_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            add_student("   ", [90], [1.0])

    def test_summarize_empty_classroom(self) -> None:
        self.assertEqual(
            summarize_classroom([]),
            {"student_count": 0, "class_average": 0.0, "passed_count": 0},
        )


if __name__ == "__main__":
    unittest.main()
