SP = int(input('enter the selling price:'))
CP = int(input('enter the cost price:'))

if SP > CP:
    profit = SP - CP
    print("profit =",profit)

elif CP > SP:
    loss = CP - SP
    print("loss =",loss)

else:
    print("no profit no loss")    