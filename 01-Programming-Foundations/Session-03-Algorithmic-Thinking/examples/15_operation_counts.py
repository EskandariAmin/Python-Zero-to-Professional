"""شمارش عملیات و رشد — Session 03."""
def binary_probes(n):
    low, high = 0, n - 1
    probes = 0
    # Sorted virtual list: values[i] == i; target == n.
    while low <= high:
        mid = (low + high) // 2
        probes += 1
        low = mid + 1
    return probes

print("n linear binary pairs")
for n in [0, 8, 16, 1024]:
    print(n, n, binary_probes(n), n * (n - 1) // 2)
