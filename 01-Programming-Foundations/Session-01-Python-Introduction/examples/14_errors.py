try:
    print("2" + 3)
except TypeError as error:
    print(type(error).__name__)

print(int("2") + 3)
