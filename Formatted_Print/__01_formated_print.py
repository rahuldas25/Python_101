# print(obj,sep='',end='\n',file=sys.stdout,flush=False)

print("Hello World")
print("Hello World",1,0.25,sep='--')
print("Hello World",1,0.75,end='\t')
print("Hello")

# C style formated
item='memory'
size=32
price=25.3
print('Cost of %dGB %s is $%f'%(size,item,price)) #Cost of 32GB memory is $25.300000

# python style formated
name='rahul'
age=21.5
roll=2
print('{0}-----{1}-----{2}'.format(name,age,roll)) # rahul-----21.5-----2
print('Cost of {}GB {} is ${}'.format(size,item,price)) # Cost of 32GB memory is $25.3

# flag, width
data=100
print('start {0:15} end'.format(data)) #start             100 end
print('start {0:<15} end'.format(data)) # start 100             end
print('start {0:^15} end'.format(data)) #start       100       end
print('start {0:>15o} end'.format(data)) #start             144 end


