def bad(value, items=[]):
    items.append(value)
    return items

def good(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items

print(bad(1))
print(bad(2))
print(good(1), good(2))
