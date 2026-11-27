fruits = ["Apple", "Banana", "Orange"]

choice = input("Enter show, add or exit: ").lower()

match choice:
    case "show":
        print(fruits)

    case "add":
        new_fruit = input("Enter new fruit: ")
        fruits.append(new_fruit)
        print(fruits)

    case "exit":
        print("Goodbye!")

    case _:
        print("Invalid choice")