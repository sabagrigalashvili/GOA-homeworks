def manage_names(*args):
    action = input("Enter action: ")

    match action:
        case "show":
            print(args)

        case "count":
            print(len(args))

        case "first":
            print(args[0])

        case "last":
            print(args[-1])

        case _:
            print("Invalid choice")


manage_names("Saba", "Luka", "Nika", "Giorgi")