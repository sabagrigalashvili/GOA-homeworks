person = {
    "name": "person1",
    "age": 29
}

key = input("შეიყვანე გასაღები: ")

try:
    print(person[key])

except KeyError:
    print("ასეთი გასაღები არ არსებობს!")