import dis
import platform


def add(a, b):
    return a + b


if platform.python_implementation() == "CPython":
    print("Before:")
    dis.dis(add, adaptive=True)
    for _ in range(10_000):
        add(2, 3)
    print("After:")
    dis.dis(add, adaptive=True)
else:
    print("CPython-specific demonstration skipped")
