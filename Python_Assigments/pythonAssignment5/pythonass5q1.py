b = bytes([65, 66, 67])
print(b)


b = b"Hello"
b[0] = 65  # TypeError: 'bytes' object does not support item assignment