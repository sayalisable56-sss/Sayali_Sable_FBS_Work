n = int(input("enter value of n:"))

print("number is not divisible by 2 and 3:")

for i in range(1,n+1):
    if i%2 != 0 and i%3 != 0:
        print(i, end= " ")