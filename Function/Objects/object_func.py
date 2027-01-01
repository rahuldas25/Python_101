import math

s='rahul das'
print(type(s))
print(type(23))
print(type(23.58))
print(type([1,2,3,4])) # list
print(type({1,2,3,4})) # set
print(type({"hii":25,"python":79})) # dict
print(type(None)) # None Type

print(isinstance("hii",str))
print(isinstance(52,int))
print(isinstance("hii",float)) #False

# hasattr - checking if a string has a specified method
text="Hello"
print(hasattr(text,"upper"))
print(hasattr(text,"lower"))
print(hasattr(text,"search")) #False

#getattr
print(getattr(math,'pi')) # 3.141592653589793
print(getattr(math,'sqrt')(25)) # 5.0

#id(Object)
l1=[1,2,3]
print(id([1,2,3]))
print(id(l1))
#2103810434432
#2103810285760

# repr Actual representation
text='Hello Python'
print(repr(text)) #'Hello Python'