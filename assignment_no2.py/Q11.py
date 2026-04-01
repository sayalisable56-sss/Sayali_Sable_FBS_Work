amt = int(input("enter the integer amount:"))

n500 = amt // 500
amt %= 500

n100 = amt // 100
amt %= 100

n50 = amt // 50
amt %= 50

n10 = amt // 10

print("500 notes :", n500)
print("100 notes :",n100)
print("50 notes:",n50)
print("10 notes:",n10)