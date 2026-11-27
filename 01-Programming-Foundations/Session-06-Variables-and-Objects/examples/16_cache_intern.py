import sys
for text in ("42", "1000"):
    a, b = int(text), int(text)
    print(text, a == b, a is b)
x = sys.intern("".join(["data", "_model"]))
y = sys.intern("".join(["data_", "model"]))
print(x == y, x is y)
