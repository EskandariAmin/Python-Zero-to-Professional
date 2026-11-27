"""مثال مخالف روش حریصانه — Session 03."""
remaining = 6
chosen = []
for coin in [4, 3, 1]:
    while remaining >= coin:
        chosen.append(coin)
        remaining -= coin
print("greedy:", chosen, len(chosen))
print("better:", [3, 3], 2)
