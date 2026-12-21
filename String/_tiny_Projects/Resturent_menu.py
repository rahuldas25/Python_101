item=str(input("Enter menu:"))
price=str(input("Enter price:"))
n=int(input("Enter length:"))
dash=n-len(item)-len(price)
print(item+'-'*dash+'$'+price) # fish--------------$50