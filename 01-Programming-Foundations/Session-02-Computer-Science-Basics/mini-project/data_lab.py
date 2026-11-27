"""Small, dependency-free data representation lab."""
import argparse
import json


def integer_report(number, width=8, signed=False):
    if type(number) is not int or type(width) is not int:
        raise ValueError('integer number and width required')
    if width not in (8, 16, 32, 64):
        raise ValueError('width must be 8, 16, 32 or 64')
    if type(signed) is not bool:
        raise ValueError('signed must be boolean')
    low = -(1 << (width - 1)) if signed else 0
    high = (1 << (width - int(signed))) - 1
    if not low <= number <= high:
        raise ValueError(f'number outside [{low}, {high}]')
    big = number.to_bytes(width // 8, 'big', signed=signed)
    little = number.to_bytes(width // 8, 'little', signed=signed)
    raw = int.from_bytes(big, 'big')
    return {
        'decimal': number, 'width': width, 'signed': signed,
        'binary': format(raw, f'0{width}b'),
        'octal': format(raw, 'o'), 'hex': big.hex(),
        'big_endian': big.hex(), 'little_endian': little.hex(),
        'unsigned_value': raw,
        'signed_value': int.from_bytes(big, 'big', signed=True),
    }


def text_report(text):
    if not isinstance(text, str):
        raise ValueError('text must be str')
    if len(text) > 4096:
        raise ValueError('text exceeds 4096 code points')
    data = text.encode('utf-8')
    return {
        'code_points': len(text), 'utf8_bytes': len(data),
        'utf8_hex': data.hex(),
        'characters': [f'U+{ord(ch):04X}' for ch in text],
        'round_trip': data.decode('utf-8') == text,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    integer = commands.add_parser('integer')
    integer.add_argument('number', type=int)
    integer.add_argument('--width', type=int, default=8, choices=(8, 16, 32, 64))
    integer.add_argument('--signed', action='store_true')
    text = commands.add_parser('text')
    text.add_argument('value')
    args = parser.parse_args(argv)
    try:
        if args.command == 'integer':
            report = integer_report(args.number, args.width, args.signed)
        else:
            report = text_report(args.value)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
