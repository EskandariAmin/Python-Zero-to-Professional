import os
import platform
import sys
import struct
print('Implementation:', platform.python_implementation())
print('Architecture:', platform.machine())
print('Pointer bits:', struct.calcsize('P') * 8)
print('Logical CPUs:', os.cpu_count())
print('Byte order:', sys.byteorder)
print('PID:', os.getpid())
