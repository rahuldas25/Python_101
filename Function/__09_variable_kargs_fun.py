# Prints as dictionary
# **kwargs is used for variable length keyword arguments
def fun(**kwargs):
    print(kwargs)
fun(a=5) # {'a': 5}

def fun(**kwargs):
    for items in kwargs.items():
        if items[0]=='a':
            print(items[0]) # a

fun(a=5,b=2)

# arguments are not allowed after **kwargs
def fun(a,b,**kwargs): # 5 2 {'c': 10}
    print(a,b,kwargs)
fun(a=5,b=2,c=10) #arguments cannot follow var-keyword argument


#special cases: order-> *args,**kwargs
def mixed_args_func_special(*args,x,y,**kwargs):
    print(args,x,y,kwargs)

mixed_args_func_special(1,2,3,5,6,x=10,y=90,z=92) #(1, 2, 3, 5, 6) 10 90 {'z': 92}
