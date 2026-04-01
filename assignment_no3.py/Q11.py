age1 = int(input("enter age of person 1:"))
ticket1 = float(input("enter ticket amount:"))

if age1 < 12:
    amt1 = ticket1 - (ticket1 * 0.30)
elif age1 > 59:
    amt1 = ticket1 - (ticket1 * 0.50)
else:
    amt1 = ticket1

age2 = int(input("enter age of person 2:"))
ticket2 = float(input("enter ticket amount:"))

if age2 < 12: 
    amt2 = ticket2 - (ticket2 * 0.30)
elif age2 > 59:
    amt2 = ticket1 - (ticket2 * 0.50)
else:
    amt2 = ticket2

age3 = int(input("enter age of person 3:"))
ticket3 = float(input("enter ticket amount:"))

if age3 < 12:
    amt3 = ticket3 - (ticket3 * 0.30)
elif age3 > 59:
    amt3 = ticket1 - (ticket3 * 0.50)
else:
    amt3 = ticket3

age4 = int(input("enter age of person 4:"))
ticket4 = float(input("enter ticket amount:"))

if age4 < 12:
    amt4 = ticket4 - (ticket4 * 0.30)
elif age4 > 59:
    amt4 = ticket1 - (ticket4 * 0.50)
else:
    amt4 = ticket4

age5 = int(input("enter age of person 5:"))
ticket5 = float(input("enter ticket amount:"))

if age5 < 12:
    amt5 = ticket5 - (ticket5 * 0.30)
elif age5 > 59:
    amt5 = ticket1 - (ticket5 * 0.50 )
else:
    amt5 = ticket5

total = amt1 + amt2 + amt3 + amt4 + amt5
print("total ticket amount:",total)          