import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from source_inspector import MAX_BYTES, inspect_file, inspect_source


class InspectorTests(unittest.TestCase):
    def test_empty(self):
        report = inspect_source("")
        self.assertTrue(report["valid"])
        self.assertEqual(report["top_level_statements"], 0)
        self.assertEqual(report["physical_lines"], 0)

    def test_assignment(self):
        report = inspect_source("total = price * 3\n")
        self.assertEqual(report["node_counts"]["Assign"], 1)
        self.assertEqual(report["node_counts"]["BinOp"], 1)
        self.assertEqual(report["token_counts"]["NAME"], 2)

    def test_comments(self):
        report = inspect_source("# note\nx = 1\n")
        self.assertEqual(report["token_counts"]["COMMENT"], 1)
        self.assertNotIn("Comment", report["node_counts"])

    def test_docstring(self):
        self.assertEqual(inspect_source('"""Example."""\n')["module_docstring"], "Example.")

    def test_unicode(self):
        self.assertTrue(inspect_source('نمره = "سلام"\n')["valid"])

    def test_bad_syntax(self):
        report = inspect_source("if True\n    pass\n")
        self.assertFalse(report["valid"])
        self.assertEqual(report["stage"], "compile")
        self.assertEqual(report["line"], 1)

    def test_indent(self):
        self.assertEqual(inspect_source("if True:\npass\n")["error"], "IndentationError")

    def test_return_outside_function(self):
        self.assertFalse(inspect_source("return 1")["valid"])

    def test_runtime_failure_not_executed(self):
        self.assertTrue(inspect_source("raise RuntimeError('not executed')")["valid"])
        self.assertTrue(inspect_source("1 / 0")["valid"])

    def test_no_side_effect(self):
        with tempfile.TemporaryDirectory() as directory:
            marker = Path(directory) / "marker"
            source = f"from pathlib import Path\nPath({str(marker)!r}).touch()"
            self.assertTrue(inspect_source(source)["valid"])
            self.assertFalse(marker.exists())

    def test_multiline(self):
        report = inspect_source("x = (\n  1 + 2\n)\n")
        self.assertEqual(report["physical_lines"], 3)
        self.assertEqual(report["token_counts"]["NEWLINE"], 1)
        self.assertNotIn("INDENT", report["token_counts"])

    def test_line_endings(self):
        self.assertEqual(inspect_source("x=1\ry=2\r\n")["physical_lines"], 2)

    def test_source_limit(self):
        self.assertEqual(inspect_source("#" * (MAX_BYTES + 1))["stage"], "input")

    def test_file_encoding(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "latin.py"
            path.write_bytes(b'# coding: latin-1\nname = "caf\xe9"\n')
            self.assertTrue(inspect_file(path)["valid"])

    def test_bad_encoding(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.py"
            path.write_bytes(b'x = "\xff"\n')
            self.assertEqual(inspect_file(path)["stage"], "input")

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(inspect_file(Path(directory) / "absent.py")["stage"], "input")

    def test_file_limit(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "large.py"
            path.write_bytes(b"#" * (MAX_BYTES + 1))
            self.assertEqual(inspect_file(path)["stage"], "input")

    def test_cli_codes_and_json(self):
        script = Path(__file__).with_name("source_inspector.py")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "target.py"
            for text, expected in (("x=1", 0), ("return 1", 1)):
                path.write_text(text, encoding="utf-8")
                result = subprocess.run([sys.executable, str(script), str(path), "--json"], capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, expected)
                self.assertEqual(json.loads(result.stdout)["valid"], expected == 0)
            path.unlink()
            result = subprocess.run([sys.executable, str(script), str(path), "--json"], capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(json.loads(result.stdout)["valid"])


if __name__ == "__main__":
    unittest.main()
