import io
import tokenize

source = "total = (\n    120 * 2\n    + 50 * 3\n)\n"
for item in tokenize.generate_tokens(io.StringIO(source).readline):
    if item.type in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT):
        print(tokenize.tok_name[item.type], item.start)
total = (
    120 * 2
    + 50 * 3
)
print(total)
