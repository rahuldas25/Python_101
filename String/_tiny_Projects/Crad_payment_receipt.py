# example : i/p: 1475 2365 5698 3696
#           o/p: XXXX XXXX XXXX 3696


cardNo=str(input("Enter card number:"))
last_digit=cardNo[15:]
four_X='X' * 4 + ''
DisPlay_no = four_X * 3 +last_digit
print(DisPlay_no)

