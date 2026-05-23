
numbers = [5, -3, 10, -7, 8, -1, 4]

positive = 0
negative = 0

for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1

print("დადებითი რიცხვები:", positive)
print("უარყოფითი რიცხვები:", negative)