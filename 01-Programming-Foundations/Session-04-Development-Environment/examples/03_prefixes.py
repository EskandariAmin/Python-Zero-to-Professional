import sys

print("Prefix:", sys.prefix)
print("Base prefix:", sys.base_prefix)
print("Inside venv:", sys.prefix != sys.base_prefix)
