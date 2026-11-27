for char in ('A', 'س', '€', '😀'):
    data = char.encode('utf-8')
    print(f'U+{ord(char):04X}', data.hex(), len(data))
text = 'سلام'
encoded = text.encode('utf-8')
print(len(text), len(encoded), encoded.hex())
print(encoded.decode('utf-8'))
