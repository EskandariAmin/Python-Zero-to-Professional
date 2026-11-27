import sys
if sys.implementation.name == "cpython":
    obj = []
    print(sys.getrefcount(obj))
    alias = obj
    print(sys.getrefcount(obj))
    del alias
    print(sys.getrefcount(obj))
else:
    print("CPython-only observation")
