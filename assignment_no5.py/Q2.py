n = int(input("enter the number of student :"))

total_percentage = 0

for i in range(1,n + 1):
    print("\nstudent",i)

    m1 = float(input("enter marks of subject 1:"))
    m2 = float(input("enter marks of subject 2:"))
    m3 = float(input("enter marks of subject 3:"))

    percentage = (m1+m2+m3)/3

    print("percentage of students",i,"=",percentage)

    total_percentage += percentage

average = total_percentage/n

print("\naverage percentage of all students =",average)

