a=(5, 10, 15)

b=10

print(type(b))

print(a)

print(type(a))  # type of the tuple

print(type(a[0])) # type of the first element

print(id(a))   # address of the tuple

print(id(a[0])) # address of the first element

import sys 

print(sys.getsizeof(a), "bytes")


print(sys.getsizeof(b), "bytes")
