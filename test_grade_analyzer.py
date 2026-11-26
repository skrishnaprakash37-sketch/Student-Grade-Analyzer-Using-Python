import unittest

from grade_analyzer import calculate_report, get_grade


class GradeAnalyzerTests(unittest.TestCase):
    def test_report_calculates_total_average_and_grade(self):
        report = calculate_report({"Math": 90, "Science": 80, "English": 70})

        self.assertEqual(report["total"], 240)
        self.assertEqual(report["average"], 80)
        self.assertEqual(report["grade"], "B")
        self.assertTrue(report["passed"])
        self.assertEqual(report["failed_subjects"], [])

    def test_failing_one_subject_fails_the_student(self):
        report = calculate_report({"Math": 39, "Science": 100})

        self.assertFalse(report["passed"])
        self.assertEqual(report["failed_subjects"], ["Math"])

    def test_grade_thresholds(self):
        self.assertEqual(get_grade(90), "A")
        self.assertEqual(get_grade(89.99), "B")
        self.assertEqual(get_grade(80), "B")
        self.assertEqual(get_grade(70), "C")
        self.assertEqual(get_grade(60), "D")
        self.assertEqual(get_grade(59.99), "F")

    def test_empty_marks_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_report({})

    def test_out_of_range_mark_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_report({"Math": 101})


if __name__ == "__main__":
    unittest.main()
