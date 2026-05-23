
numbers = []

count = int(input("რამდენი რიცხვის დამატება გსურთ? "))

for i in range(count):
    num = int(input("შეიყვანეთ რიცხვი: "))
    numbers.append(num)

for num in numbers:
    print(num)

print("ლისტის სიგრძე:", len(numbers))