"""بیشینه با مقداردهی درست — Session 03."""
def maximum(values):
    if not values:
        raise ValueError("empty list")
    best = values[0]
    for i in range(1, len(values)):
        if values[i] > best:
            best = values[i]
    return best

print(maximum([-8, -3, -9, -4]))
