"""الگوریتم اقلیدس — Session 03."""
def gcd(a, b):
    while b != 0:
        r = a % b
        print(a, b, r)
        a = b
        b = r
    return a

print("gcd:", gcd(48, 18))
