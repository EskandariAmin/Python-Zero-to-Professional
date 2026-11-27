for number in (-128, -5, -1, 0, 127):
    data = number.to_bytes(1, 'big', signed=True)
    raw = int.from_bytes(data, 'big')
    signed = int.from_bytes(data, 'big', signed=True)
    print(f'{raw:08b}', raw, signed)
print(bin(-5))
