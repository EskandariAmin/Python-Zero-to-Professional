import unicodedata
first = 'e\u0301'
second = 'é'
print(len(first), len(second), first == second)
print(unicodedata.normalize('NFC', first) == second)
try:
    bytes([255]).decode('utf-8')
except UnicodeDecodeError:
    print('Invalid UTF-8')
print(repr(bytes([255]).decode('utf-8', errors='replace')))
