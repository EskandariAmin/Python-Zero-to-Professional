"""مشاهده اجرای حلقه در CPython — Session 03."""
import dis


def total_of(values):
    total = 0
    for value in values:
        total += value
    return total

print("result:", total_of([1, 2, 3]))
dis.dis(total_of)
