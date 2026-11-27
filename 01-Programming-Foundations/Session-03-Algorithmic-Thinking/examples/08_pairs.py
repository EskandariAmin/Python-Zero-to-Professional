"""حلقه تو در تو — Session 03."""
n = 4
count = 0
for i in range(n):
    for j in range(i + 1, n):
        print(i, j)
        count += 1
print("pairs:", count)
