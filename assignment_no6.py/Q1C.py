n = 4

for i in range(1,n+1):
    print(1, end= " ")
    for j in range(2,i):
        print(j, end= " ")
    if i > 1:
        print(1, end= " ")
    print()