a=1.76
b=34
c=7+9j

# if (a > float(b) and a < float(b)):
#     print("a is greater than b")
# elif a!=c:
#     print("a is not equal to c")
# else:
#     print("a is not greater than b")
#
# #leap year or not
#
# year=int(input("Enter the year:\n"))
# if year%4==0 and year%100!=0 or year%400==0:
#     print("Leap year")
# else:
#     print("Not leap year")



# short circuit

# for AND operator when it's found False, it's not check the second condition
# for OR conditions when it's found True, it's not check the second condition.

print(5 and 10) #-----> 10

print (0 and -1) #-------->0

print (2 or 0) #---------->2
print (0 or 10) #---------->10


# chaining comparison

x=10
y=40
z=40
if (z>y>x or z==y):
    print(z)
elif z>y:
    print(y)
else:
    print(x)


a1=20
b1=5
if(a1 is b1):
    print(a1)
else:
    print(b1)
