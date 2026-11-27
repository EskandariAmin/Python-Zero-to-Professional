def invoice_total(items):
    total = 0
    for price, quantity in items:
        total += price * quantity
    return total


cart = [(120, 2), (50, 3)]
print("Total:", invoice_total(cart))
