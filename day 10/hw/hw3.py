
user_number = int(input("Enter number: "))

number = 1

while number <= user_number:

    if number % 2 == 0:
        print(number, "this number is even.")

    else:
        print(number, "this number is odd.")

    number += 1