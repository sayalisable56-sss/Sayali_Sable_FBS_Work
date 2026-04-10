num = int(input("enter the number :"))
temp = num 
sum_fact = 0

while temp > 0:
    digit = temp % 10
    fact = 1

    for i in range(1, digit + 1):
        fact *= i

    sum_fact += fact
    temp//= 10    

if sum_fact == num:
    print("strong number ")
else:
    print("not strong number ")    