"""Smoke test for the introductory example."""
import subprocess
import sys
import unittest
from pathlib import Path


class HelloTest(unittest.TestCase):
    def test_hello_output(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, str(root / "examples" / "hello.py")],
            check=True, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.stdout, "Hello, Python!\n")
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
