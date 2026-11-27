n = 0x12345678
big = n.to_bytes(4, 'big')
little = n.to_bytes(4, 'little')
print(big.hex(), little.hex())
print(int.from_bytes(little, 'little'))
print(int.from_bytes(little, 'big'))
