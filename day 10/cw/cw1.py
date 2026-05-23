correct_password = "passwrd"

while True:
    user_password = input("input password :")
    if user_password == correct_password:
        print("Access Granted")
        break
    else:
        print("wrong password! try again")