# დავალება 1
student = {
    "name": "Saba",
    "age": 15,
    "subject": "Python"
}

print(student["name"])
print(student["subject"])


# დავალება 2
product = {
    "apple": 2,
    "banana": 3
}

product["banana"] = 4
product["orange"] = 5

del product["apple"]

print(product)


# დავალება 3
ids = [101, 102, 103]

students = dict.fromkeys(ids, "absent")

print(students)