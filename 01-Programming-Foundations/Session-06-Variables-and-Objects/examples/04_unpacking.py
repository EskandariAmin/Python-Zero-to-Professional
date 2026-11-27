x, y = 3, 8
x, y = y, x
print(x, y)
first, *middle, last = [1, 2, 3, 4]
print(first, middle, last)
try:
    a, b = [1]
except ValueError:
    print("wrong length")
