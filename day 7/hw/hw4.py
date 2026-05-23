mixed_list = [10.5, "Hello", True, 42, "World", False]
print(mixed_list)

user_choice = input("Enter a number to remove: ")

if user_choice == "true":
    mixed_list.remove(True)
elif user_choice == "false":
    mixed_list.remove(False)
elif user_choice == "hello":
    mixed_list.remove("Hello")  
elif user_choice == "world":
    mixed_list.remove("World")
elif user_choice == "10.5":
    mixed_list.remove(10.5) 
elif user_choice == "42":
    mixed_list.remove(42)
else:
    print("Number not found")

print(mixed_list)