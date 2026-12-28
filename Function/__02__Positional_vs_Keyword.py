# positional argument
# pass in same order
def calculate_volume(length,breadth,height):
    print('length:',length,'breadth:',breadth,'height:',height)
    return length*breadth*height
print(calculate_volume(3,4,5)) #60

# keyword argument
# pass in any order
def calculate_area(length,breadth,height):
    print('length:',length,'breadth:',breadth,'height:',height)
    return length*breadth*height
print(calculate_volume(length=3,breadth=4,height=5)) #60

# mixed arguments
# Either positional or Keyword, but not both
# positional on left , keyword on right

# print(calculate_area(3,length=4,height=5)) #TypeError: calculate_area() got multiple values for argument 'length'


# SyntaxError: positional argument follows keyword argument
# print(calculate_area(10,breadth=4,5))
# print(calculate_area(length=3,4,height=5)) #SyntaxError: positional argument follows keyword argument


print(calculate_area(10,4,height=5)) #200
def print_seq(a,b,/,c,d,*,e,f):
    print(f"positional args: {a},{b}")
    print(f"positional or keywords args: {c},{d}")
    print(f"keyword args: {e},{f}")

print_seq(1,2,3,d=3,e=99,f=100)