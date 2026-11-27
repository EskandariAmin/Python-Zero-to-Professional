t = ([1],)
try:
    t[0] += [2]
except TypeError:
    print("assignment failed")
print(t)
try:
    hash(t)
except TypeError:
    print("not hashable")
