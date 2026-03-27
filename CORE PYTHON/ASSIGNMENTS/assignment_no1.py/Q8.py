days = int(input("enter no of days:"))

years = days // 365
weaks = (days % 365) // 7
remaining_days = (days % 365 ) % 7

print("years = ", years)
print("weaks = ",weaks)
print("days = ",remaining_days)