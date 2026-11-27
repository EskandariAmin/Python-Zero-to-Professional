"""بررسی ناوردا در زمان توسعه — Session 03."""
values = [4, 7, 2]
i = 0
total = 0
while i < len(values):
    assert total == sum(values[:i])
    total += values[i]
    i += 1
assert total == sum(values)
print(total)
