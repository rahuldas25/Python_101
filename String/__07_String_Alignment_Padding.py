s1="hello"

# ljust returns a new string left-justified in a field of specified width.
x=s1.ljust(len(s1)+10,'*')
#print(len(x))
print(f'left justified : {x}') # hello**********

# rjust returns a new string right-justified in a field of specified width.
x=s1.rjust(len(s1)+10,'*')
#print(len(x))
print(f'right justified : {x}') # **********hello

#center returns a new string center-justified in a field of specified width.
x=s1.center(len(s1)+10,'*')
#print(len(x))
print(f'center justified : {x}') # *****hello*****

# Zfill is leading 0 on a new string with - fields
x=s1.zfill(len(s1)+10)
#print(len(x))
print(f'center justified : {x}') # 0000000000hello

# strip: by default it removes white space
s2="$$hello"
result=s2.lstrip('$')
print(f'after left striping of s2:{result}') #'hello'

# right strip remove white space on right side
s2=" hello!!"
result=s2.rstrip('!')
print(f'after right striping of s2:{result}') #'hello'

# remove white space and character from both side
s2="% #$ hello ^ %"
result=s2.strip('%#$^ ')
print(f'after center striping of s2:{result}') #'hello'

