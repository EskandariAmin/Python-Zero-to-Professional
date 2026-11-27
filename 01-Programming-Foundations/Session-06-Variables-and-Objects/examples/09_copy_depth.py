from copy import copy, deepcopy
original = [[1, 2], [3]]
shallow = copy(original)
deep = deepcopy(original)
original[0].append(9)
print(original, shallow, deep)
print(original is shallow, original[0] is shallow[0])
