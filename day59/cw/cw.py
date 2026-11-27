# 1. კვირის დღეები

day = int(input("Enter a number (1-10): "))

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")


# 2. თეორიული კითხვები

# case _ მუშაობს მაშინ, როდესაც არცერთი სხვა case არ ემთხვევა.
# match-ში იწერება ცვლადი ან მნიშვნელობა, რომლის შემოწმებაც გვინდა.
# case ამოწმებს, ემთხვევა თუ არა მნიშვნელობა კონკრეტულ პირობას.
# ბევრი კონკრეტული მნიშვნელობის შესამოწმებლად match case უფრო მოსახერხებელია,
# რადგან კოდი უფრო მარტივი და მოწესრიგებულია.


# 3. კალკულატორი

num1 = int(input("Enter first Number: "))
num2 = int(input("Enter Second Number: "))
operation = input("Enter operation: ")

match operation:
    case "+":
        print("Result:", num1 + num2)
    case "-":
        print("Result:", num1 - num2)
    case "*":
        print("Result:", num1 * num2)
    case "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero")
    case _:
        print("Invalid operation")


# 4. ხილის სია

fruits = ["Apple", "Banana", "Orange"]

choice = input("Enter show, add or exit: ")

match choice:
    case "show":
        print(fruits)
    case "add":
        new_fruit = input("Enter new fruit: ")
        fruits.append(new_fruit)
        print(fruits)
    case "exit":
        print("Goodbye :(")
    case _:
        print("Invalid choice")


# 5. Number Operation

def number_opertion():
    numbers = [10, 20, 30, 40]

    choice = input("Enter sum, max or min: ")

    match choice:
        case "sum":
            print(sum(numbers))
        case "max":
            print(max(numbers))
        case "min":
            print(min(numbers))
        case _:
            print("Invalid Choise")


number_opertion()
