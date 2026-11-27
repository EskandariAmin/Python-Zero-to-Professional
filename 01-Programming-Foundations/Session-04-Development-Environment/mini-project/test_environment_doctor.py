import contextlib
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import environment_doctor as doctor


def facts(version=(3, 14, 2), venv=True):
    return {
        "version": list(version),
        "implementation": "cpython",
        "executable": "/demo/.venv/bin/python",
        "cwd": "/demo",
        "platform": "ExampleOS",
        "machine": "example64",
        "venv": venv,
        "packages": {name: "1.0" for name in doctor.OPTIONAL_PACKAGES},
        "commands": dict.fromkeys(doctor.OPTIONAL_COMMANDS, True),
    }


class EnvironmentDoctorTests(unittest.TestCase):
    def test_matching_version(self):
        self.assertTrue(doctor.evaluate(facts())["ok"])

    def test_patch_version_ignored(self):
        self.assertTrue(doctor.evaluate(facts((3, 14, 99)))["ok"])

    def test_wrong_minor(self):
        self.assertFalse(doctor.evaluate(facts((3, 13, 5)))["ok"])

    def test_wrong_major(self):
        self.assertFalse(doctor.evaluate(facts((4, 14, 0)))["ok"])

    def test_override_version(self):
        self.assertTrue(doctor.evaluate(facts((3, 13, 5)), (3, 13))["ok"])

    def test_optional_venv(self):
        self.assertTrue(doctor.evaluate(facts(venv=False))["ok"])

    def test_required_venv(self):
        self.assertFalse(doctor.evaluate(facts(venv=False), require_venv=True)["ok"])

    def test_two_errors(self):
        result = doctor.evaluate(facts((3, 13, 5), False), require_venv=True)
        self.assertEqual(len(result["issues"]), 2)

    def test_missing_package_is_warning(self):
        data = facts()
        data["packages"]["ruff"] = None
        result = doctor.evaluate(data)
        self.assertTrue(result["ok"])
        self.assertIn("Optional package not installed: ruff", result["warnings"])

    def test_missing_command_is_warning(self):
        data = facts()
        data["commands"]["uv"] = False
        result = doctor.evaluate(data)
        self.assertTrue(result["ok"])
        self.assertIn("Optional command not found on PATH: uv", result["warnings"])

    def test_text_report(self):
        self.assertIn("Status: PASS", doctor.format_report(doctor.evaluate(facts())))

    def test_json_report_and_exit(self):
        output = io.StringIO()
        with patch.object(doctor, "snapshot", return_value=facts()):
            with contextlib.redirect_stdout(output):
                code = doctor.main(["--json", "--require-venv"])
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(output.getvalue())["ok"])

    def test_failure_exit(self):
        with patch.object(doctor, "snapshot", return_value=facts(venv=False)):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(doctor.main(["--require-venv"]), 1)

    def test_invalid_expected(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as error:
                doctor.main(["--expected", "three"])
        self.assertEqual(error.exception.code, 2)

    def test_snapshot_minimal_fields(self):
        data = doctor.snapshot()
        self.assertEqual(data["version"], list(sys.version_info[:3]))
        self.assertEqual(data["venv"], sys.prefix != sys.base_prefix)
        self.assertNotIn("PATH", data)
        self.assertNotIn("environ", data)

    def test_real_subprocess(self):
        path = Path(doctor.__file__)
        expected = f"{sys.version_info.major}.{sys.version_info.minor}"
        result = subprocess.run(
            [sys.executable, str(path), "--expected", expected, "--json"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertTrue(json.loads(result.stdout)["ok"])


if __name__ == "__main__":
    unittest.main()
