"""
Write A program to display
datatype
Memory Address
Size in bytes of A variable enterd by the user

"""

No1=int(input("Enter the First No Number:"))
No2=(input("Enter the Second Number:"))

print(type(No1))
print(type(No2))


print(id(No1))
print(id(No2))

from sys import getsizeof


print(getsizeof(No1))

print(getsizeof(No2))