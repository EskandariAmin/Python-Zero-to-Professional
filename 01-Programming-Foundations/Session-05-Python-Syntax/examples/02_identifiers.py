import keyword

for name in ("total", "2total", "class", "match", "type", "نمره", "price-total"):
    print(name, name.isidentifier(), keyword.iskeyword(name), keyword.issoftkeyword(name))
