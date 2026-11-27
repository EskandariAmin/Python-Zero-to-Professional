"""جست‌وجوی دودویی با ردگیری — Session 03."""
def binary_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        mid = low + (high - low) // 2
        print(low, high, mid, values[mid])
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

values = [2, 5, 8, 12, 16, 23, 38]
print("found:", binary_search(values, 23))
print("missing:", binary_search(values, 6))
