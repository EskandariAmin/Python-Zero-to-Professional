def change(items):
    items.append(5)
    items = [99]
    return items

source = [1]
result = change(source)
print(source, result)
