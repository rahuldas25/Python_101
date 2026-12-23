# find method is used for searching
# not find any substring find -1

#find (sub, start, end) -->searching from left to right (start to end)

s1="Hello how are you?"

result=s1.find("a",0,len(s1))
print(f'find a index:{result}') # 10
result=s1.rfind("k",0,len(s1))
print(f'find a index:{result}') # -1

# search from right to left use rfind (sub, start, end)
result=s1.rfind("e",0,len(s1))
res1=s1.rfind("e",13,len(s1))
print(f'find a reverse index:{result}') # 12
print(f'find a index:{res1}') # -1

# index is same as find but the difference is if not find any substring give an ERROR
#left to right
s1="Find Index"
# result=s1.index("k")
result1=s1.index("e")
print(f'find index:{result1}') # 8
# print(f'find index:{result}') # ValueError: substring not found

# right to left rindex
result=s1.rindex("n",0,len(s1))
print(f'find reverse index:{result}') # 6

# count
result=s1.count("n")
print(f'Count:{result}') # 2
result1=s1.count("L")
print(f'Count:{result1}') # 0

