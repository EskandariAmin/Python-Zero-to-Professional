value = 42
print(type(value).__name__)
value = "42"
print(type(value).__name__)
print(isinstance(True, int), type(True) is int)
try:
    print(value + 1)
except TypeError as exc:
    print(type(exc).__name__)
