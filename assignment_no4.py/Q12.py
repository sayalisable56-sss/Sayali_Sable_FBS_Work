num = int(input("Enter number: "))

sum = 0
temp = num

while temp > 0:
    digit = temp % 10
    sum = sum + digit * digit * digit   # cube of digit
    temp = temp // 10

if sum == num:
    print("Armstrong")
else:
    print("Not Armstrong")