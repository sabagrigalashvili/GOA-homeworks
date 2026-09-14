file = open("students.txt", "a")

students = int(input("შეიყვანე მოსწავლეების რაოდენობა: "))

for i in range(students):
    name = input("შეიყვანე მოსწავლის სახელი: ")
    hasHomework = input("აქვს თუ არა დავალება? ")

    file.write(f"{name} | {hasHomework}\n")

file.close()

print("ყველა მოსწავლე შენახულია!")