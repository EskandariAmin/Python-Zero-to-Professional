"""Small guided calculator and unit converter using integer quantities."""
import argparse


def convert_length(value: int, unit: str) -> int:
    """Return centimetres for a nonnegative integer length in m or cm."""
    if type(value) is not int:
        raise TypeError("integer required")
    if value < 0:
        raise ValueError("length must be nonnegative")
    if unit == "m":
        return value * 100
    if unit == "cm":
        return value
    raise ValueError("unit must be m or cm")


def calculate(left: int, right: int, operation: str) -> int:
    if type(left) is not int or type(right) is not int:
        raise TypeError("integers required")
    if operation == "add":
        return left + right
    if operation == "subtract":
        return left - right
    if operation == "multiply":
        return left * right
    raise ValueError("unsupported operation")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    length = sub.add_parser("length")
    length.add_argument("value", type=int)
    length.add_argument("unit", choices=["m", "cm"])
    calc = sub.add_parser("calc")
    calc.add_argument("left", type=int)
    calc.add_argument("right", type=int)
    calc.add_argument("operation", choices=["add", "subtract", "multiply"])
    args = parser.parse_args(argv)
    try:
        if args.command == "length":
            print(f"{convert_length(args.value, args.unit)} cm")
        else:
            print(calculate(args.left, args.right, args.operation))
    except (ValueError, TypeError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
