start = int(input("enter start of range:"))
end = int(input("enter end of range :"))
d = int(input("enter the divisor:"))

print("Numbers divisible by",d, "are:")

for i in range (start,end + 1):
    if i % d == 0:
        print(i, end=" ")