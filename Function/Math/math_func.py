from pygments.styles import default

print (abs(-98)) #always return positive value
print (abs(3+4j)) # give modules value

print (pow(2,3)) # 8
print(pow(10,-2)) # 0.01
print(pow(3,2,5)) # 4 calculation after power result (3**2=9%5=4)

print(round(10.2563)) # 10
print(round(4.5)) #4
print(round(5.5)) # 5 called banker's rounding
print(round(5.78965,2)) # upto decimal point (5.79)

print(divmod(10,2)) # (10%2=5,10/2=0)
print(divmod(10,3)) # (3,1)

num_list=[12.36,458,-45,20,1.36,-0.05]
print(max(num_list))
print(min(num_list)) # -45
print(min(num_list,key=abs)) # -0.05
print(min([],default='empty list')) # empty list

print(sum(num_list))

print(eval("34*67-23+83/4*526")) # 13169.5

globals_dict={"x":10,"y":20}
local_dict={"z":30}
print(eval("x+y+z",globals_dict,local_dict)) #60



