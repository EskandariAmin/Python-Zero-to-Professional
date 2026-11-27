a = [10, 20]
b = a
b.append(30)
print(a, b, a is b)
b = [99]
print(a, b, a is b)
