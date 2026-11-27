def to_base(number, base):
    if number < 0 or not 2 <= base <= 16:
        raise ValueError('nonnegative number, base 2..16 required')
    digits = '0123456789ABCDEF'
    result = ''
    while number:
        number, remainder = divmod(number, base)
        result = digits[remainder] + result
    return result or '0'

for base in (2, 8, 10, 16):
    print(base, to_base(214, base))
print(to_base(0, 2))
