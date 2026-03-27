import math


a = float(input("enter a:"))
b = float(input("enter b:"))
c = float(input("enter c:"))

d = b*b - 4*a*c 

x1 = (-b + math.sqrt (d)) / (2*a)
x2 = (-b - math.sqrt (d)) / (2*a)

print("root1 = ",x1)
print("root2 = ",x2)