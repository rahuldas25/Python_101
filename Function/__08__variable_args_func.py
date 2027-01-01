# prints args as tuple, variable args are positional

def var_argument_func(*args):
    print(args)

var_argument_func(1,2,3,) # (1, 2, 3)
var_argument_func(1,2,3,5) # (1, 2, 3, 5)
var_argument_func(1.5,20,'hello python','c') # (1.5, 20, 'hello python', 'c')

# loop
def var_argument_func(*args):
    for arg in args:
        print(arg)
# var_argument_func(1,2,3,4,5,6)

# mixed parameter
def mixed_param(a,b,*args):
    print(a,b,args)

mixed_param(True,7.903,6,'y',9.99) # True 7.903 (6, 'y', 9.99)

def mixed_param(a=5,b=9,*args):
    print(a,b,args)
mixed_param() # 5 9 ()

# keyword after args
def mixed_param(*args,a,b):
    print(a,b,args)
mixed_param(10,20,a=52,b=85) # 52 85 (10, 20)
#mixed_param() #Type_error mixed_param() missing 2 required keyword-only arguments: 'a' and 'b'

def fun(*args):
    print(args,len(args))

L1=[10,20,30]
fun(*L1) #(10, 20, 30) 3
