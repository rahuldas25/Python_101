# string is immutable, once created cannot be modified.
# modification will create new string

s1="rahul"
s2=str(123)
print(f"Example of string: {s1} {s2}")

name="rahul"
mail="gmail.com"
print(f"{name}@{mail}")

# traversal/ access string

print(s1[0])  # r
print(s1[-1]) #last index
print(s1[0:2:3],end="") # skip


# multiline

multi_line="""
i
am
software
developer
!
"""
print(multi_line)

# incorporated single quote
s4="rahul's phone"
# s5='rahul's iphone' wrong syntax
s5='rahul"s Iphone'

print(s4)
print(s4[2])  # h
print(s5)
