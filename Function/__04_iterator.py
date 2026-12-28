L1=[12,34,45,56,78,45,100]

# iterators at a time
# for i in L1:
#     print(i)

# built-in function using iter
iterator=iter(L1)
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))

r=range(3,10)
iterator=iter(r)
print(next(iterator))





