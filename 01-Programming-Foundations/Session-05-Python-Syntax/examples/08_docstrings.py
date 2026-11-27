"""Module documentation."""


def total(price, quantity):
    """Return the invoice total."""
    # Multiply unit price by quantity.
    return price * quantity


print(__doc__)
print(total.__doc__)
print(total(120, 3))
