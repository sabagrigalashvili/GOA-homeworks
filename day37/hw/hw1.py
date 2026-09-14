# 1. ლექსიკონიდან ელემენტის წაკითხვა

student = {
    "name": "Saba",
    "age": 15
}

print(student["name"])
print(student.get("name"))

# თუ key არ არსებობს:
# dict[key] გამოიწვევს KeyError-ს
# .get(key) დააბრუნებს None-ს