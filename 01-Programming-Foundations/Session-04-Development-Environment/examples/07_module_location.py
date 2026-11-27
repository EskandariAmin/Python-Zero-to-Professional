import json
import sys

print("json module:", json.__file__)
print("First import path:", sys.path[0])
print(json.dumps({"course": "Python"}))
