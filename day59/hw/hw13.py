numbers = [x for x in range(1, 16)]

result = ["Even" if x % 2 == 0 else "Odd" for x in numbers]
print(result)