import dis

def add(a, b):
    return a + b

print(add(2, 3))
dis.dis(add)
