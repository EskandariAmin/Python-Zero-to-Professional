"""Boundary, contract, property and CLI tests for Grade Analysis Lab."""
import itertools
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path

from grade_lab import analyze_grades, format_report, valid_score


class GradeLabTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(analyze_grades([9, 10, 20]), {
            "count": 3, "total": 39, "passed": 2, "failed": 1,
            "minimum": 9, "maximum": 20, "mean": Fraction(13),
        })

    def test_singleton_zero(self):
        r = analyze_grades([0])
        self.assertEqual((r["mean"], r["minimum"], r["maximum"], r["failed"]), (0, 0, 0, 1))

    def test_singleton_twenty(self):
        r = analyze_grades([20])
        self.assertEqual((r["mean"], r["passed"], r["failed"]), (20, 1, 0))

    def test_threshold_boundary(self):
        self.assertEqual(analyze_grades([9, 10, 11])["passed"], 2)

    def test_custom_threshold(self):
        self.assertEqual(analyze_grades([9, 10, 20], 20)["passed"], 1)
        self.assertEqual(analyze_grades([0, 1], 0)["passed"], 2)

    def test_fractional_mean(self):
        self.assertEqual(analyze_grades([1, 2, 2])["mean"], Fraction(5, 3))

    def test_empty(self):
        for v in ([], ()):
            with self.subTest(v=v), self.assertRaises(ValueError):
                analyze_grades(v)

    def test_bad_scores(self):
        for v in (-1, 21, True, False, "10", 10.0, None):
            with self.subTest(v=v), self.assertRaisesRegex(ValueError, "index 1"):
                analyze_grades([10, v])

    def test_bad_container(self):
        for v in ("10", {10}, None, 10):
            with self.subTest(v=v), self.assertRaises(ValueError):
                analyze_grades(v)

    def test_bad_threshold(self):
        for v in (-1, 21, True, "10", 10.0):
            with self.subTest(v=v), self.assertRaises(ValueError):
                analyze_grades([10], v)

    def test_non_mutation_and_permutation(self):
        scores = [9, 10, 20]
        r = analyze_grades(scores)
        self.assertEqual(scores, [9, 10, 20])
        for p in itertools.permutations(scores):
            self.assertEqual(analyze_grades(p), r)

    def test_exhaustive_singletons(self):
        for v in range(21):
            with self.subTest(v=v):
                self.assertTrue(valid_score(v))
                self.assertEqual(analyze_grades([v])["passed"], int(v >= 10))

    def test_properties_small_domain(self):
        for length in range(1, 4):
            for scores in itertools.product([0, 9, 10, 20], repeat=length):
                r = analyze_grades(scores)
                self.assertEqual(r["count"], r["passed"] + r["failed"])
                self.assertEqual(r["total"], sum(scores))
                self.assertLessEqual(r["minimum"], r["mean"])
                self.assertLessEqual(r["mean"], r["maximum"])
                self.assertEqual(r["minimum"], min(scores))
                self.assertEqual(r["maximum"], max(scores))
                self.assertEqual(r["passed"], sum(s >= 10 for s in scores))

    def test_report(self):
        self.assertIn("Mean (exact): 5/3", format_report(analyze_grades([1, 2, 2])))
        self.assertIn("Mean (approx): 1.67", format_report(analyze_grades([1, 2, 2])))

    def test_cli_success(self):
        p = subprocess.run([sys.executable, str(Path(__file__).with_name("grade_lab.py")),
                            "9", "10", "20"], capture_output=True, text=True, timeout=10)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("Passed: 2", p.stdout)

    def test_cli_invalid(self):
        for args in (["21"], ["abc"], []):
            p = subprocess.run([sys.executable, str(Path(__file__).with_name("grade_lab.py")),
                                *args], capture_output=True, text=True, timeout=10)
            self.assertEqual(p.returncode, 2)
            self.assertIn("error:", p.stderr)


if __name__ == "__main__":
    unittest.main()
