import dis


def add(a, b):
    return a + b


def constant():
    return 2 + 3


print(add(2, 3), constant())
print(add.__code__.co_varnames)
print(add.__code__.co_consts)
dis.dis(add)
dis.dis(constant)
