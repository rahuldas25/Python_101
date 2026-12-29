r=range(4)
print(r)  # range(0, 4)


def f(n):
    i = 0
    while i < 5:
        yield i
        i=i+1
values=f(5)
print(next(values))
print(next(values))
print(next(values))
print(next(values))
print(next(values))
# StopIteration
# print(next(values))

def days():
    d=["sunday","monday","tuesday","wednesday","thursday","friday","saturday"]
    i=0
    while True:
        yield d[i]
        i=(i+1)%7
values=days()
print(next(values))
print(next(values))
print(next(values))
print(next(values))
print(next(values))
print(next(values))
print(next(values))
print(next(values))
print(next(values))
print(next(values))