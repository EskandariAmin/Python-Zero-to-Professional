quantity: int = 3
quantity = "three"
print(type(quantity).__name__)
def validate(value: int) -> int:
    if type(value) is not int:
        raise TypeError("expected int")
    return value

for item in (5, True, "5"):
    try:
        print(validate(item))
    except TypeError:
        print("invalid type")
