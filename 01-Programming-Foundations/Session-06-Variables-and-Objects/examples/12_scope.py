label = "global"
def outer():
    label = "enclosing"
    def inner():
        nonlocal label
        label = "changed"
    inner()
    return label

print(outer(), label)
def broken():
    print(label)
    label = "local"

try:
    broken()
except UnboundLocalError:
    print("local before binding")
