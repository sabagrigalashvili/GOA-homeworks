def number_operations(*args):
    choice = input("Enter sum, max or min: ").lower()

    match choice:
        case "sum":
            print(sum(args))

        case "max":
            print(max(args))

        case "min":
            print(min(args))

        case _:
            print("Invalid choice")


number_operations(10, 20, 30, 40)