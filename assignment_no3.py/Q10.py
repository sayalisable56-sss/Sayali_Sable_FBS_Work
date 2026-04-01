gender = input('enter gender(M//F):')
age = int(input('enter age:'))

if gender == 'M' and age >=21:
        print('eligible for marriage.')
        
elif gender == 'F' and age >=18:
        print('eligible for marriage')

else:
    print("not eligible for marriage")   