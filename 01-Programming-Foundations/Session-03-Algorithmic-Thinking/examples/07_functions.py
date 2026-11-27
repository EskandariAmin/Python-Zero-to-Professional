"""تجزیه و تفکیک مسئولیت — Session 03."""
def line_total(price, quantity):
    return price * quantity


def invoice_total(first, second):
    return first + second

subtotal = line_total(120, 3)
other = line_total(50, 2)
print(invoice_total(subtotal, other))
