cases = ["if True\n    pass", "if True:\npass", "return 1", "1 / 0", "missing_name", "'2' + 3", "int('abc')"]
for source in cases:
    try:
        code = compile(source, "<lesson>", "exec")
    except SyntaxError as exc:
        print("compile:", type(exc).__name__, repr(source))
        continue
    try:
        # Only fixed, instructor-authored examples; never user input.
        exec(code, {})
    except (NameError, TypeError, ValueError, ZeroDivisionError) as exc:
        print("runtime:", type(exc).__name__, repr(source))
