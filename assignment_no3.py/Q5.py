a = int(input('enter the first side:'))
b = int(input('enter the second side:'))
c = int(input('enter the third side:'))

if a == b == c:
    print("it is an equilateral triangle")

elif a == b or b == c or a == c:
    print("it is an isoscales triangle")
else:
    print("it is a scalen triangle")
