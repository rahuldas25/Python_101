# local variable : Declare inside the function
# Global variable : Declare outside all a function
# can be read inside all function
# cannot be modified unless Global g is declares
# must be declared before function call

g=105.2
print('outside 1:', g)
def fun():
    global g
    a=10
    g=2.05
    print('local:',a)
    print('global: ',g) # 105.2

fun() # 10,2.05
print('outside 2:',g) # 2.05


x,y,z=1,20.5,'Hii'
def f():
    a,b,c=1,2,3
    print(locals()) # {'a': 1, 'b': 2, 'c': 3}
    print(globals()) # 'x': 1, 'y': 20.5, 'z': 'Hii', 'f': <function f at 0x000002407B901440>}
f()