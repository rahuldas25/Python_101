# Operations in string:

# Concatenation : +
# Repetition : *
# Membership: in, not in
# String comparison : <,>,<=,>=,==,!=

s1="Happy"
s2=" Coding"
print(s1,end=""+" "+s2)
print(("\n"+s1+" "+s2)*10)
print('a'in s1)
print('H'in s1)
print(''in s2)

# lexical order(1,2,3....<< A,B,C.....<< a,b,c...)
print("apple">"ball") #False
print("ball"<"bat") #True
print("cat"<"catch")
