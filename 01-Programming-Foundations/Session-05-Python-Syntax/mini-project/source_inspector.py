"""Inspect trusted, local Python source without importing or executing it."""
import argparse
import ast
from collections import Counter
import io
import json
from pathlib import Path
import sys
import tokenize
import warnings

MAX_BYTES = 128 * 1024


def failure(stage, exc):
    """Return a serializable diagnostic, preserving available source location."""
    return {
        "valid": False,
        "stage": stage,
        "error": type(exc).__name__,
        "message": getattr(exc, "msg", str(exc)),
        "line": getattr(exc, "lineno", None),
        "column": getattr(exc, "offset", None),
    }


def inspect_source(source, filename="<source>"):
    """Check syntax and summarize source; never execute the resulting code object."""
    try:
        if len(source.encode("utf-8")) > MAX_BYTES:
            raise ValueError("Source exceeds 128 KiB UTF-8 limit")
    except (UnicodeError, ValueError) as exc:
        return failure("input", exc)
    source = source.replace("\r\n", "\n").replace("\r", "\n")
    stage = "compile"
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always", SyntaxWarning)
            # dont_inherit prevents caller's future flags affecting target grammar.
            compile(source, filename, "exec", dont_inherit=True)
            stage = "ast"
            tree = ast.parse(source, filename=filename)
            stage = "tokenize"
            tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
        counts = Counter(tokenize.tok_name[t.type] for t in tokens)
        nodes = Counter(type(node).__name__ for node in ast.walk(tree))
    except (SyntaxError, tokenize.TokenError, ValueError, RecursionError, UnicodeError) as exc:
        return failure(stage, exc)
    return {
        "valid": True,
        "stage": "complete",
        "physical_lines": source.count("\n") + int(bool(source) and not source.endswith("\n")),
        "token_counts": dict(sorted(counts.items())),
        "node_counts": dict(sorted(nodes.items())),
        "top_level_statements": len(tree.body),
        "module_docstring": ast.get_docstring(tree),
        "warnings": sorted({f"{w.category.__name__}: {w.message}" for w in caught}),
    }


def inspect_file(path):
    """Read bounded bytes and respect Python's declared source encoding."""
    try:
        with Path(path).open("rb") as stream:
            data = stream.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("File exceeds 128 KiB limit")
        encoding, _ = tokenize.detect_encoding(io.BytesIO(data).readline)
        source = data.decode(encoding)
        # Normalize universal newlines as for a source text file.
        source = source.replace("\r\n", "\n").replace("\r", "\n")
    except (OSError, ValueError, SyntaxError, UnicodeError, LookupError) as exc:
        return failure("input", exc)
    return inspect_source(source, str(path))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Local Python source file")
    parser.add_argument("--json", action="store_true", help="JSON report")
    args = parser.parse_args(argv)
    report = inspect_file(args.path)
    if args.json:
        # ASCII escapes keep output portable even in legacy terminals.
        print(json.dumps(report, indent=2, ensure_ascii=True))
    elif report["valid"]:
        print("Syntax and compile checks: PASS")
        print("Top-level statements:", report["top_level_statements"])
        print("Token counts:", report["token_counts"])
        print("AST node counts:", report["node_counts"])
        for warning in report["warnings"]:
            print("Warning:", warning)
    else:
        print(f"{report['stage']}: {report['error']}: {report['message']}")
        if report["line"] is not None:
            print(f"Line {report['line']}, column {report['column']}")
    if report["valid"]:
        return 0
    return 2 if report["stage"] == "input" else 1


if __name__ == "__main__":
    sys.exit(main())
