# while
from pip._internal.models import index

# n=25879
# while n>0:
#     r=n % 10
#     print(r,end="") # for same line
#     n=n//10

# Reverse and Palindrome
# n=int(input())
# rev=0
# m=n
# while(n > 0):
#     r=n%10
#     rev=rev*10+r
#     n=n//10
#     print(r,end="")
# if rev==m:
#     print("\nPalindrome")
# else:
#     print("\nNot Palindrome")


# For

# use range (start, stop, step)

for i in range(1,5):
    print(i,end="") #------>1,2,3,4
for i in range(3):
    print(i,end="") #---------->0,1,2
for i in range(1,5,3):
    print(i,end="") #---------> 1,4

print("\n")
# for string
x = "Python"
for index, i in enumerate(x):
    print(f"{i}--->{index}")


# 1.Fibonacci Series:
n=int(input("Enter a number:"))
a=0
b=1
for i in range(0,n):
    c=a+b # 0 + 1=1+1=2+1=3..........=55
    a=b
    b=c
print(a) # 55

# 2. Prime Number










