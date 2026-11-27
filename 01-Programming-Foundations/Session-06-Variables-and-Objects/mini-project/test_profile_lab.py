import io
import json
import unittest
from contextlib import redirect_stdout, redirect_stderr
from profile_lab import add_grade, demonstrate, main, make_profile, relationships, snapshot


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.profile = make_profile("Ali", [15, 17], "Tehran")

    def test_valid(self):
        self.assertEqual(self.profile, {"name": "Ali", "grades": [15, 17], "contact": {"city": "Tehran"}})

    def test_trim(self):
        self.assertEqual(make_profile("  Ali ", [], " Tehran ")["contact"]["city"], "Tehran")

    def test_empty_grades(self):
        self.assertEqual(make_profile("Ali", [])["grades"], [])

    def test_owned_input(self):
        grades = [1]
        profile = make_profile("Ali", grades)
        grades.append(2)
        self.assertEqual(profile["grades"], [1])
        self.assertIsNot(profile["grades"], grades)

    def test_type_errors(self):
        for args in [(1, []), ("Ali", (1,)), ("Ali", [True]), ("Ali", [1.5]), ("Ali", [], 1)]:
            with self.subTest(args=args), self.assertRaises(TypeError):
                make_profile(*args)

    def test_value_errors(self):
        for args in [(" ", []), ("Ali", [-1]), ("Ali", [21]), ("Ali", [], " ")]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                make_profile(*args)

    def test_boundaries(self):
        self.assertEqual(make_profile("Ali", [0, 20])["grades"], [0, 20])

    def test_alias(self):
        saved = snapshot(self.profile, "alias")
        self.assertIs(saved, self.profile)
        add_grade(self.profile, 20)
        self.assertEqual(saved["grades"], [15, 17, 20])

    def test_shallow(self):
        saved = snapshot(self.profile, "shallow")
        self.assertIsNot(saved, self.profile)
        self.assertIs(saved["grades"], self.profile["grades"])
        add_grade(self.profile, 20)
        self.assertEqual(saved["grades"], [15, 17, 20])

    def test_shallow_rebinding(self):
        saved = snapshot(self.profile, "shallow")
        self.profile["grades"] = [0]
        self.assertEqual(saved["grades"], [15, 17])

    def test_deep(self):
        saved = snapshot(self.profile)
        self.assertEqual(saved, self.profile)
        self.assertIsNot(saved["grades"], self.profile["grades"])
        self.assertIsNot(saved["contact"], self.profile["contact"])
        add_grade(self.profile, 20)
        self.profile["contact"]["city"] = "Shiraz"
        self.assertEqual(saved["grades"], [15, 17])
        self.assertEqual(saved["contact"]["city"], "Tehran")

    def test_reverse_independence(self):
        saved = snapshot(self.profile)
        saved["grades"].clear()
        self.assertEqual(self.profile["grades"], [15, 17])

    def test_invalid_mode(self):
        with self.assertRaises(ValueError):
            snapshot(self.profile, "unknown")

    def test_invalid_add_atomic(self):
        for value in (True, "2", -1, 21):
            with self.subTest(value=value), self.assertRaises((ValueError, TypeError)):
                add_grade(self.profile, value)
        self.assertEqual(self.profile["grades"], [15, 17])

    def test_relationships(self):
        for mode, expected in [("alias", (True, True, True)), ("shallow", (False, True, True)), ("deep", (False, False, False))]:
            with self.subTest(mode=mode):
                actual = relationships(self.profile, snapshot(self.profile, mode))
                self.assertEqual(tuple(actual.values()), expected)

    def test_all_small_grade_lists(self):
        from itertools import product
        for n in range(4):
            for values in product((0, 10, 20), repeat=n):
                with self.subTest(values=values):
                    source = list(values)
                    report = demonstrate("Ali", source, 10, "deep")
                    self.assertEqual(report["snapshot"]["grades"], source)
                    self.assertEqual(report["original"]["grades"], source + [10])
                    self.assertEqual(source, list(values))

    def test_cli_json(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(main(["--mode", "deep", "--grades", "1", "2"]), 0)
        self.assertEqual(json.loads(output.getvalue())["snapshot"]["grades"], [1, 2])

    def test_cli_invalid(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as cm:
            main(["--add", "21"])
        self.assertEqual(cm.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
