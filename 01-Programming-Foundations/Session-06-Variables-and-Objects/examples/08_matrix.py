bad = [[0] * 3] * 2
bad[0][0] = 7
print(bad, bad[0] is bad[1])
good = [[0] * 3 for _ in range(2)]
good[0][0] = 7
print(good, good[0] is good[1])
