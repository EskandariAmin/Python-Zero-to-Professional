import sys
source = "def f(value: Later) -> Later:\n    return value\n"
namespace = {}
try:
    exec(compile(source, "<trusted demo>", "exec"), namespace)
except NameError:
    print("eager evaluation at definition")
else:
    print("definition succeeded")
    namespace["Later"] = int
    print(namespace["f"].__annotations__)
print("Python:", sys.version_info[:2])
