
user_name = ""
email = ""
password = ""

running = True

while running:

    print("1. Registration")
    print("2. Login")
    print("3. Stop Programm")

    choice = input("Choose option: ")

    if choice == "1":

        user_name = input("Enter user name: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        print("Registration successfully!")

    elif choice == "2":

        login_email = input("Enter email: ")
        login_password = input("Enter password: ")

        if login_email == email and login_password == password:

            print("Login successfully!")

            running = False

        else:
            print("Incorrect email or password!")

    elif choice == "3":

        print("Program stopped!")

        running = False

    else:
        print("Invalid choice!")