# 3) ახალი ელემენტის უსაფრთხოდ ჩამატება (.setdefault())

user_profile = {
    "name": "Luka",
    "age": 20
}

user_profile.setdefault("country", "Georgia")
user_profile.setdefault("age", 25)

print(user_profile)