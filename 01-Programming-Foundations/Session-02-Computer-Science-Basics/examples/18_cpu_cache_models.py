instructions = 600_000_000
cpi = 1.5
frequency = 3_000_000_000
print('CPU seconds:', instructions * cpi / frequency)
for miss_rate in (0.05, 0.10):
    print('AMAT ns:', 2 + miss_rate * 80)
