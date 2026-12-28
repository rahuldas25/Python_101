# built-in function

num=list(range(1,11))
print(num) #[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for num in num:
    print(num) # 1-10 new line

print(type(num)) #<class 'int'>
# print(num.index(1,0,7))

def calculate_vol(length,breadth,width):
    return length*breadth + width*breadth

print(calculate_vol(3,4,5))

def calculate_area(length=12,breadth=10,width=2):
    return length*breadth*width
print(calculate_area()) # 240

def calculate_sum(num1,num2=5):
    return num1+num2
print(calculate_sum(3)) # 8

# def calculate_sum(num1=1,num2):  # Error
#     return num1+num2

# default argument are pass from right hand side
# its take any type of arguments
# Pass any type of argument

def volume(l=0,b=3,h=3):
    return l*b*h
print(volume(3,4,5)) #60
print(volume(3,4)) # h is default #36
print(volume(3)) # l and b is default #27
print(volume()) # 0

# using string as a parameter
def fun(a=1,b=2,c='hello'): # 1 2 hello
    print(a,b,c)
fun()

#list

def fun(a=1,b=2,c=[1,2,3]): # 1 2 hello
    print(a,b,c) #1 2 [1, 2, 3]
fun()

def fun(a=1,b=2,c=[1,2,3]):
    print(a,b,c)
fun(5,10,c=[1,3]) #5 10 [1, 3]

def fun(c=[1,2,3]):
    c.append(len(c))
    print(c) # [1, 2, 3, 3]
fun()
fun() # [1, 2, 3, 3, 4]
fun(c=[4,5,6]) # [4, 5, 6, 3]


