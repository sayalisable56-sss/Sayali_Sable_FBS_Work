m1 = float(input("enter marks of subject 1:"))
m2 = float(input("enter marks of subject 2:"))
m3 = float(input("enter marks of subject 3:"))
m4 = float(input("enter marks of subject 4:"))
m5 = float(input("enter marks of subject 5:"))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

print("percentage =",percentage)

if percentage >= 60:
    print("first class")
elif percentage >= 50:
    print("second class")
elif percentage >= 40:
    print("pass class")
else:
    print("fail")        
