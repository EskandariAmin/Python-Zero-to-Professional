import unittest
from assessment import analyze, update_snapshot


class AssessmentTests(unittest.TestCase):
    def test_analysis(self):
        data = [9, 10, 20]
        self.assertEqual(analyze(data), (3, 39, 2))
        self.assertEqual(data, [9, 10, 20])

    def test_boundary(self):
        self.assertEqual(analyze([0, 20]), (2, 20, 1))

    def test_invalid(self):
        for grades in ([], [True], [21], [-1], ["5"]):
            with self.subTest(grades=grades), self.assertRaises((TypeError, ValueError)):
                analyze(grades)

    def setUp(self):
        self.profile = {"name": "Ali", "grades": [10], "contact": {"city": "Tehran"}}

    def test_unchanged_fields(self):
        result = update_snapshot(self.profile, 20)
        self.assertEqual(result["name"], self.profile["name"])
        self.assertEqual(result["contact"], self.profile["contact"])

    def test_grade_independence(self):
        result = update_snapshot(self.profile, 20)
        self.assertEqual(result["grades"], [10, 20])
        self.assertEqual(self.profile["grades"], [10])
        self.assertIsNot(result["grades"], self.profile["grades"])

    def test_contact_independence(self):
        result = update_snapshot(self.profile, 20)
        result["contact"]["city"] = "Shiraz"
        self.assertEqual(self.profile["contact"]["city"], "Tehran")

    def test_invalid_update(self):
        for grade in (True, 21, -1, "5"):
            with self.subTest(grade=grade), self.assertRaises((TypeError, ValueError)):
                update_snapshot(self.profile, grade)
        self.assertEqual(self.profile, {"name": "Ali", "grades": [10], "contact": {"city": "Tehran"}})
