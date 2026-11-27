import ast
import io
import tokenize

source = "نمره = 15\n"
number = next(t for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type == tokenize.NUMBER)
constant = ast.parse(source).body[0].value
print("Token character column:", number.start[1])
print("AST UTF-8 byte offset:", constant.col_offset)
