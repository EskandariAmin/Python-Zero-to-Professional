# All amounts are integer units; no taxes or discounts in this exercise.
def calculate_total(unit_price: int, quantity: int) -> int:
    if type(unit_price) is not int or type(quantity) is not int:
        raise TypeError("Price and quantity must be integers")
    if unit_price < 0 or quantity < 0:
        raise ValueError("Price and quantity must be non-negative")
    return unit_price * quantity


def main():
    product_name = "Notebook"
    unit_price = 120
    quantity = 3
    total = calculate_total(unit_price, quantity)
    print(f"Product: {product_name}")
    print(f"Unit price: {unit_price}")
    print(f"Quantity: {quantity}")
    print(f"Total: {total}")


if __name__ == "__main__":
    main()
