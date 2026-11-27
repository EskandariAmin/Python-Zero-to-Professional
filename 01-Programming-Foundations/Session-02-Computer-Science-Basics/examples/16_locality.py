from statistics import median
from time import perf_counter

size = 2**20
stride = 64
data = bytearray([1]) * size

def sequential():
    total = 0
    for index in range(size):
        total += data[index]
    return total

def strided():
    total = 0
    for offset in range(stride):
        for index in range(offset, size, stride):
            total += data[index]
    return total

results = {'sequential': [], 'strided': []}
for trial in range(5):
    order = [('sequential', sequential), ('strided', strided)]
    if trial % 2:
        order.reverse()
    for name, function in order:
        start = perf_counter()
        total = function()
        elapsed = perf_counter() - start
        assert total == size
        results[name].append(elapsed)
for name, samples in results.items():
    print(f'{name}: median {median(samples):.6f} s')
