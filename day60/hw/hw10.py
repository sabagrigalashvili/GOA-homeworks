def manage_numbers(*args):
    action = input("Enter command: ")

    match action:
        case "sum":
            print(sum(args))

        case "max":
            print(max(args))

        case "min":
            print(min(args))

        case "even":
            print(list(filter(lambda x: x % 2 == 0, args)))

        case "odd":
            print(list(filter(lambda x: x % 2 != 0, args)))

        case "average":
            print(sum(args) / len(args))

        case "reverse":
            print(args[::-1])

        case _:
            print("Invalid command")


manage_numbers(10, 15, 20, 25, 30, 35, 40)