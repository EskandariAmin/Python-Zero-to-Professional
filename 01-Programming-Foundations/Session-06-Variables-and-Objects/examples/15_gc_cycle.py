import gc
import weakref

class Node:
    pass

node = Node()
node.link = node
observer = weakref.ref(node)
del node
gc.collect()
print("collected:", observer() is None)
