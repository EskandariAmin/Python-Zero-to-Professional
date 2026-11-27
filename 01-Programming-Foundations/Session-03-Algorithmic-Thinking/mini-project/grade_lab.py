"""Grade Analysis Lab: one-pass statistics for integer grades (0–20)."""
import argparse
from fractions import Fraction


def valid_score(value):
    """Return True only for built-in integer scores in the allowed range."""
    return type(value) is int and 0 <= value <= 20


def analyze_grades(scores, threshold=10):
    """Return exact statistics; reject empty/invalid inputs, never mutate them.

    Input: list or tuple of built-in ints; threshold: built-in int in 0..20.
    Output: dict with counts, extrema, total and exact Fraction mean.
    """
    if not valid_score(threshold):
        raise ValueError("threshold must be an integer from 0 to 20")
    if not isinstance(scores, (list, tuple)) or not scores:
        raise ValueError("scores must be a non-empty list or tuple")

    count = total = passed = 0
    minimum = maximum = None
    for index, score in enumerate(scores):
        if not valid_score(score):
            raise ValueError(f"invalid score at index {index}: {score!r}")
        count += 1
        total += score
        if score >= threshold:
            passed += 1
        if minimum is None or score < minimum:
            minimum = score
        if maximum is None or score > maximum:
            maximum = score

    return {
        "count": count,
        "total": total,
        "passed": passed,
        "failed": count - passed,
        "minimum": minimum,
        "maximum": maximum,
        "mean": Fraction(total, count),
    }


def format_report(stats):
    """Format exact mean as well as an approximate decimal for humans."""
    return "\n".join([
        f"Count: {stats['count']}",
        f"Total: {stats['total']}",
        f"Passed: {stats['passed']}",
        f"Failed: {stats['failed']}",
        f"Min: {stats['minimum']}",
        f"Max: {stats['maximum']}",
        f"Mean (exact): {stats['mean']}",
        f"Mean (approx): {float(stats['mean']):.2f}",
    ])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scores", nargs="+", type=int, help="integer grades 0–20")
    parser.add_argument("--threshold", type=int, default=10)
    args = parser.parse_args(argv)
    try:
        stats = analyze_grades(args.scores, args.threshold)
    except ValueError as error:
        parser.error(str(error))
    print(format_report(stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
