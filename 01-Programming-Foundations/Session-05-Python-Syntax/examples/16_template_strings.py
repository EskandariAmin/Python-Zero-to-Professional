import ast
import sys

source = 't"Hello, {name}!"'
if sys.version_info >= (3, 14):
    print(ast.dump(ast.parse(source, mode="eval"), indent=2))
else:
    print("t-strings require Python 3.14 or newer")
