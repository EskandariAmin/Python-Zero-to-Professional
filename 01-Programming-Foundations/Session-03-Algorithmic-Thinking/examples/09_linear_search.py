"""جست‌وجوی خطی — Session 03."""
def linear_search(values, target):
    for i in range(len(values)):
        if values[i] == target:
            return i
    return -1

print(linear_search([8, 3, 5, 3], 3))
print(linear_search([8, 3, 5, 3], 7))
print(linear_search([], 3))
