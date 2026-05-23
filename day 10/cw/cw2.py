correct_password = "passwordd"

lifes = 2

user_password = input("enter your password: ")

while user_password != correct_password and lifes !=0:
    user_password = input("Wrong password! Try again: ")

    lifes -=1

if user_password == correct_password and lifes != -1:
    print("correct! acsses granted!")

else:
    print("ran out of tries")