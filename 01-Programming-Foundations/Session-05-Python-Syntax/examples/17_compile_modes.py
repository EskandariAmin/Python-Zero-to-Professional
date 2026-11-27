import ast

for mode, source in (("exec", "x = 5"), ("eval", "2 + 3"), ("single", "2 + 3")):
    tree = ast.parse(source, mode=mode)
    code = compile(source, "<lesson>", mode)
    print(mode, type(tree).__name__, type(code).__name__)
for level in (0, 1, 2):
    code = compile('"""doc"""\nassert False\n', "<lesson>", "exec", optimize=level)
    print(level, code.co_consts)
