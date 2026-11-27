import struct
value = 6.5
data = struct.pack('>d', value)
bits = format(int.from_bytes(data, 'big'), '064b')
print(data.hex())
print(bits[0], bits[1:12], bits[12:])
print(int(bits[1:12], 2) - 1023)
