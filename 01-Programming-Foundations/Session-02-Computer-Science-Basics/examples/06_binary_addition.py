print(127 + 1, 255 + 1)
print(format((127 + 1) & 0xff, '08b'))
print((255 + 1) & 0xff)
try:
    print((256).to_bytes(1, 'big'))
except OverflowError:
    print('Does not fit in one byte')
