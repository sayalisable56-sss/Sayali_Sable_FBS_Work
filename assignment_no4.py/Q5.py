n = int(input('enter the number'))

a,b =0,1
print("fibonacci series.")
for i in range(n):
    print(a+b, end=" ")
    c = a + b
    a = b
    b = c

