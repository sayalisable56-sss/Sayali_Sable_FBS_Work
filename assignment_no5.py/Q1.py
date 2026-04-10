correct_id = "admin"
correct_password = "1234"

user_id = input("enter the userid:")
password = input("enter the password:")

if user_id == correct_id and password == correct_password:
    print("login successful")
else:
    print("invalid id or password") 