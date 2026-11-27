import math
from decimal import Decimal
from fractions import Fraction
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(Decimal('0.1') + Decimal('0.2'))
print(Fraction(1, 10) + Fraction(2, 10))
print(float(2**53) == float(2**53 + 1))
