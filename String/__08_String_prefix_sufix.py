# starts with
from unittest import result

s1="python is very easy"
result=s1.startswith('python')
result2=s1.startswith('y',8)
print(f'before center striping of s1:{result}') #true
print(f'before center striping of s1:{result2}') #false

# ends with
s1="rahul@gmail.com"
result=s1.endswith('@gmail.com')
result2=s1.endswith('com',12)
print(f'after center striping of s1:{result}') #true
print(f'after center striping of s1:{result2}') #true

#remove prefix

s1="python is very easy"
result=s1.removeprefix('py')
print(f'remove prefix:{result}')

# remove suffix
result2=s1.removesuffix('python')
print(f'remove suffix:{result2}') # print same string python is very easy

#partition
result3=s1.partition('is very')
print(f'partition:{result3}') #('python ', 'is very', ' easy') tupple (collection of string)


#rpartition
result4=s1.rpartition('s')
print(f'rpartition:{result4}') # ('python is very ea', 's', 'y')

