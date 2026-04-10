n = int(input("enter the number of passanger:"))
cost = float(input("enter  cost per tickets:"))

total_amount = 0

for i in range(1,n+1):
    age  = int(input(f"enter age of passenger{i}:"))

    if age < 12:
        final_cost = cost - (0.30 * cost)
    elif age > 59:
        final_cost = cost - (0.50 * cost)
    else:
        final_cost = cost

    print(f"ticket cost for passenger {i} = {final_cost}")

    total_amount += final_cost

print("\ntotal amount to pay =",total_amount)
