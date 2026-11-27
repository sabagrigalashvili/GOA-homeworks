users = [
    {"name": "Giorgi", "age": 17},
    {"name": "Saba", "age": 15},
    {"name": "Nika", "age": 20},
    {"name": "Luka", "age": 18}
]

adults = list(filter(lambda user: user["age"] >= 18, users))

print(adults)