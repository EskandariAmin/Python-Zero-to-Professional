import sys
for n in (0, 1, 255, 256, 2**100):
    print(n, n.bit_length(), sys.getsizeof(n))
