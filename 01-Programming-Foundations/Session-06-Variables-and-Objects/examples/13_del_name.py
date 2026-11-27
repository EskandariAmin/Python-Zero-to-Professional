a = [1, 2]
b = a
del a
print(b)
try:
    print(a)
except NameError:
    print("name removed")
del b[0]
print(b)
