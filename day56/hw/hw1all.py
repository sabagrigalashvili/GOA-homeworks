# 1. ფასების განახლება

prices = [120, 250, 80, 450, 600, 35, 900]

new_prices = list(map(lambda price: round(price * 1.18, 2), prices))

print(new_prices)
print("========== დავალება 1 ==========")

# 2. სტუდენტების ქულები

grades = [45, 67, 89, 32, 100, 76, 54]

new_grades = list(map(lambda grade: min(grade + 7, 100), grades))

print(new_grades)
print("========== დავალება 2 ==========")

# 3. ტექსტის გარდაქმნა

words = ["python", "javascript", "html", "css", "react"]

new_words = list(map(lambda word: f"{word.upper()} - {len(word)} letters", words))

print(new_words)
print("========== დავალება 3 ==========")

# 4. რიცხვების გარდაქმნა

numbers = [12, 25, 34, 47, 56, 63, 78]

new_numbers = list(map(lambda num: (num * 3 + 10) / 2, numbers))

print(new_numbers)
print("========== დავალება 4 ==========")

# 5. მომხმარებლების ინფორმაცია

users = [
    {"name": "Luka", "age": 16},
    {"name": "Giorgi", "age": 21},
    {"name": "Nika", "age": 19},
    {"name": "Saba", "age": 25}
]

new_users = list(map(lambda user: f"{user['name']} is {user['age']} years old.", users))

print(new_users)

print("========== დავალება 5 ==========")
# 6. ტემპერატურის კონვერტაცია

temperatures = [0, 10, 20, 30, 40, 100]

fahrenheit = list(map(lambda c: c * 9 / 5 + 32, temperatures))

print(fahrenheit)

print("========== დავალება 6 ==========")
# 7. სიტყვების სიგრძე

words = ["computer", "mouse", "keyboard", "monitor", "python"]

lengths = list(map(lambda word: len(word) * 2, words))

print(lengths)

print("========== დავალება 7 ==========")
# 8. პროდუქტების ობიექტები

products = [
    {"name": "Phone", "price": 1000},
    {"name": "Laptop", "price": 2500},
    {"name": "Mouse", "price": 50}
]

new_products = list(map(lambda product: {
    "name": product["name"],
    "price": product["price"] * 1.15
}, products))

print(new_products)

print("========== დავალება 8 ==========")
# 9. რთული რიცხვების ფილტრაცია

numbers = [12, 15, 22, 31, 40, 45, 50, 63, 70, 81]

filtered_numbers = list(filter(lambda num: num > 20 and num % 5 == 0, numbers))

print(filtered_numbers)

print("========== დავალება 9 ==========")
# 10. სტუდენტების ფილტრაცია

students = [
    {"name": "Luka", "grade": 85},
    {"name": "Nika", "grade": 45},
    {"name": "Giorgi", "grade": 92},
    {"name": "Saba", "grade": 60},
    {"name": "Ana", "grade": 38}
]

filtered_students = list(filter(lambda student: student["grade"] > 70, students))

print(filtered_students)
print("========== დავალება 10 ==========")