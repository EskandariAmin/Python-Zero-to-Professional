import os
import platform
import struct

print("OS:", platform.system())
print("Machine:", platform.machine())
print("Pointer bits:", struct.calcsize("P") * 8)
print("PATH separator:", repr(os.pathsep))
