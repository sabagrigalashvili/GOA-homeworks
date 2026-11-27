def calculator():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    operation = input("Enter operation (+, -, *, /): ")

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


calculator()