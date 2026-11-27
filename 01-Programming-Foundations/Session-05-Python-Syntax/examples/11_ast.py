import ast

print(ast.dump(ast.parse("total = price * 3"), indent=2))
print(ast.dump(ast.parse("2 + 3 * 4", mode="eval"), indent=2))
print(ast.dump(ast.parse("return 1")))
try:
    compile("return 1", "<lesson>", "exec")
except SyntaxError as exc:
    print(type(exc).__name__, exc.msg)
