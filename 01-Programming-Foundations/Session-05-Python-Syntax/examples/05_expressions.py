import ast

x = 2 + 3
result = print(x)
print(result)
for source in ("x = 5", "x + 1", "(n := 5)", "if x: pass"):
    node = ast.parse(source).body[0]
    print(source, type(node).__name__)
