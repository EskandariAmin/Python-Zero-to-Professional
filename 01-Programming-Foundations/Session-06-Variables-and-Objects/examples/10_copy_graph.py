from copy import deepcopy
shared = []
source = [shared, shared]
clone = deepcopy(source)
print(clone[0] is clone[1], clone[0] is shared)
cycle = []
cycle.append(cycle)
new = deepcopy(cycle)
print(new[0] is new, new is cycle)
