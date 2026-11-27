values = [42, 0b101010, 0x2A, 1_000, 1e-3, 2j, "42", b"42", True, None, (5,), {}, {1, 2}]
for value in values:
    print(repr(value), type(value).__name__)
