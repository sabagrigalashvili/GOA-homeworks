# დავალება 1 - კვადრატების სია
print("\n--- დავალება 1 ---")
squares = [x ** 2 for x in range(1, 21)]
print(squares)


# დავალება 2 - ლუწი რიცხვები
print("\n--- დავალება 2 ---")
numbers = [x for x in range(1, 51) if x % 2 == 0]
print(numbers)


# დავალება 3 - კენტი რიცხვების კვადრატები
print("\n--- დავალება 3 ---")
odd_squares = [x ** 2 for x in range(1, 31) if x % 2 != 0]
print(odd_squares)


# დავალება 4 - რიცხვების გაორმაგება
print("\n--- დავალება 4 ---")
doubled = [x * 2 for x in range(1, 16)]
print(doubled)


# დავალება 5 - 3-ზე გაყოფადი რიცხვები
print("\n--- დავალება 5 ---")
divisible = [x for x in range(1, 101) if x % 3 == 0]
print(divisible)


# დავალება 6 - შემთხვევითი რიცხვები
print("\n--- დავალება 6 ---")
import random
random_numbers = [random.randint(1, 100) for x in range(10)]
print(random_numbers)


# დავალება 7 - შემთხვევითი ლუწი რიცხვები
print("\n--- დავალება 7 ---")
even_random = [random.randint(1, 50) for x in range(15) if random.randint(1, 50) % 2 == 0]
print(even_random)


# დავალება 8 - რიცხვების შემთხვევითი არჩევა
print("\n--- დავალება 8 ---")
numbers = list(range(1, 21))
choice = random.choice(numbers)
print(choice)


# დავალება 9 - კოდის მუშაობის დრო
print("\n--- დავალება 9 ---")
import time
start = time.time()

squares = [x ** 2 for x in range(1, 100001)]

end = time.time()
print("დრო:", end - start, "წამი")


# დავალება 10 - გამოიცანი რიცხვი
print("\n--- დავალება 10 ---")
number = random.randint(1, 10)
guess = int(input("გამოიცანი რიცხვი 1-დან 10-მდე: "))

if guess == number:
    print("გილოცავ! შენ გამოიცანი რიცხვი!")
else:
    print("სამწუხაროდ, ვერ გამოიცანი!")

print("სწორი რიცხვი იყო:", number)