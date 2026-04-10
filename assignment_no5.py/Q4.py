start = int(input("enter the start number:"))
end = int(input("enter the end number:"))

print("armstrong number in given range are:")

for num in range(start,end+1):
    temp = num
    sum = 0
    digits = len(str(num))

    while temp > 0:
        digit = temp % 10
        sum += digit ** digit  
        temp //= 10

    if sum == num:
        print(num)


