x=[10,3,45,-9,25,0]
print(sorted(x)) # [-9, 0, 3, 10, 25, 45]
print(sorted(x,reverse=True))  # [45, 25, 10, 3, 0, -9]
print(sorted(x,key=abs)) # [0, 3, -9, 10, 25, 45]

list1=[25,34.2,125,36,.36]
#print(reversed(list1))  # <list_reverseiterator object at 0x0000023F29365B40>
rev=reversed(list1)
print(list(rev)) # [0.36, 36, 125, 34.2, 25]

#slice
list2=[10,20,30,40,50,60,70,80,90]
s=slice(5)
print(list2[s]) # [10, 20, 30, 40, 50]
