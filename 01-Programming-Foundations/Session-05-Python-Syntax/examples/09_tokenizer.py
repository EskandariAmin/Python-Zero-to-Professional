import io
import tokenize

source = "total = price * 3  # invoice\n"
for item in tokenize.generate_tokens(io.StringIO(source).readline):
    print(tokenize.tok_name[item.type], repr(item.string), item.start, item.end)
