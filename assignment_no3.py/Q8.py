import random

correct_userid = "admin"
correct_password = "1234"

userid = input("enter user ID:")
password = input("enter password:")

if userid == correct_userid and password == correct_password:
    captcha = random.randint(1000,9999)
    print("enter the following number:",captcha)
    
    user_captcha = int(input("enter the number:"))

    if user_captcha == captcha:
        print("login successful")
    else:
        print("captcha failed")
else:
    print("invalid userid or password")             



