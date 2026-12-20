# if <Statement>
#    Condition 1
# else
#   Condition 2

# check the number is ODD or EVEN
#string as an input and on condition its look like an integer.

a=str(input("Enter a number:\n"))
if int(a) % 2 == 0:
    print("even")
else:
    print("Odd")

print(type(a))  #<class 'str'>



