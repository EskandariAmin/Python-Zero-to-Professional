import sys
shared = list(range(100))
outer = [shared, shared]
print("outer bytes:", sys.getsizeof(outer))
print("inner bytes:", sys.getsizeof(shared))
print("shared:", outer[0] is outer[1])
