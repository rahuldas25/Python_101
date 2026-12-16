a=1.76
b=34
c=7+9j

if (a > float(b) and a < float(b)):
    print("a is greater than b")
elif a!=c:
    print("a is not equal to c")
else:
    print("a is not greater than b")

#leap year or not

year=int(input("Enter the year:\n"))
if year%4==0 and year%100!=0 or year%400==0:
    print("Leap year")
else:
    print("Not leap year")
