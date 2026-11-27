"""Read-only environment diagnostics for the Python course."""

import argparse
import json
import platform
import re
import shutil
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

OPTIONAL_PACKAGES = ("pip", "ruff", "ipykernel")
OPTIONAL_COMMANDS = ("git", "uv", "code")


def parse_expected(value):
    """Parse an ASCII major.minor version for argparse."""
    if not re.fullmatch(r"[0-9]{1,3}\.[0-9]{1,3}", value):
        raise argparse.ArgumentTypeError("expected version must be major.minor")
    return tuple(map(int, value.split(".")))


def package_version(name):
    try:
        return version(name)
    except PackageNotFoundError:
        return None


def snapshot():
    """Collect only selected facts; do not dump PATH or secrets."""
    return {
        "version": list(sys.version_info[:3]),
        "implementation": sys.implementation.name,
        "executable": sys.executable,
        "cwd": str(Path.cwd()),
        "platform": platform.system(),
        "machine": platform.machine(),
        "venv": sys.prefix != sys.base_prefix,
        "packages": {name: package_version(name) for name in OPTIONAL_PACKAGES},
        "commands": {
            name: shutil.which(name) is not None for name in OPTIONAL_COMMANDS
        },
    }


def evaluate(facts, expected=(3, 14), require_venv=False):
    """Pure function: required mismatches fail; optional tools only warn."""
    issues = []
    warnings = []
    if tuple(facts["version"][:2]) != tuple(expected):
        issues.append("Python version does not match the requested major.minor")
    if require_venv and not facts["venv"]:
        issues.append("A standard virtual environment is required")
    for name in OPTIONAL_PACKAGES:
        if facts["packages"].get(name) is None:
            warnings.append(f"Optional package not installed: {name}")
    for name in OPTIONAL_COMMANDS:
        if not facts["commands"].get(name, False):
            warnings.append(f"Optional command not found on PATH: {name}")
    return {
        "ok": not issues,
        "expected": ".".join(map(str, expected)),
        "require_venv": require_venv,
        "issues": issues,
        "warnings": warnings,
        "environment": facts,
    }


def format_report(report):
    facts = report["environment"]
    current = ".".join(map(str, facts["version"]))
    lines = [
        f"Status: {'PASS' if report['ok'] else 'FAIL'}",
        f"Python: {current} (expected {report['expected']}.x)",
        f"Implementation: {facts['implementation']}",
        f"Executable: {facts['executable']}",
        f"Working directory: {facts['cwd']}",
        f"Platform: {facts['platform']} / {facts['machine']}",
        f"Inside venv: {facts['venv']}",
    ]
    lines.extend(f"ERROR: {issue}" for issue in report["issues"])
    lines.extend(f"WARN: {warning}" for warning in report["warnings"])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expected", type=parse_expected, default=(3, 14))
    parser.add_argument("--require-venv", action="store_true")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = parser.parse_args(argv)
    report = evaluate(snapshot(), args.expected, args.require_venv)
    if args.json:
        print(json.dumps(report, ensure_ascii=True, indent=2))
    else:
        print(format_report(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
