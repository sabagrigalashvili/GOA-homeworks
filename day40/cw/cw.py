# დავალება 1
numbers = [1, 2, 3, 3, 4, 4, 5]

numbers = set(numbers)

print("1)", numbers)


# დავალება 2
passwords = {"secretPass", "password", "pass123"}

password = input("შეიყვანე პაროლი: ")

if password not in passwords:
    passwords.add(password)
    print("დაემატა:", passwords)
else:
    passwords.remove(password)
    print("წაიშალა:", passwords)


# დავალება 3
set1 = {1, 2, 3, 4, 5, 6, 7}
set2 = {5, 2, 7, 9, 1}

common = set1.intersection(set2)

print("3) საერთო მონაცემები:", common)


# დავალება 4
different = set1.symmetric_difference(set2)

print("4) განსხვავებული მონაცემები:", different)


# დავალება 5
student1 = {1, 2, 3}
student2 = {3, 4, 5}

students = student1.union(student2)

print("5) გაერთიანებული:", students)